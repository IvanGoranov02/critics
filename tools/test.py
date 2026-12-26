import json
from pathlib import Path
import tempfile
import subprocess
import unittest
import sys
import os
import shutil
from unittest.mock import patch

root = Path(__file__).resolve().parents[1]
skill = root / 'skills/critics'


sys.path.insert(0, str(skill / 'scripts'))
from budget import Budget, LIMITS
from codegraph_assist import inspect


class Contracts(unittest.TestCase):
    def test_budget(self):
        for mode, caps in LIMITS.items():
            for key, cap in caps.items():
                for delta in (0, 1):
                    gate = Budget(mode)
                    costs = {key: cap + delta}
                    if key == 'screenshots':
                        costs['actions'] = cap + delta
                    if delta:
                        with self.assertRaises(RuntimeError):
                            gate.dispatch(self.fail, **costs)
                    else:
                        self.assertTrue(gate.dispatch(lambda: True, **costs))
                    with self.assertRaises(RuntimeError):
                        gate.dispatch(self.fail, actions=1)
        self.assertEqual(Budget('quick', tokens=1).remaining['tokens'], 1)
        with self.assertRaises(ValueError):
            Budget('quick').dispatch(self.fail, actions=-1)

    def test_codegraph_optional_and_metered(self):
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory).resolve()
            (project / '.codegraph').mkdir()
            status = dict(initialized=True, projectPath=str(project),
                          worktreeMismatch=None, rebuildInProgress=False,
                          pendingChanges={'modified': 0}, unparsedLanguages=[],
                          index=dict(state='complete', reindexRecommended=False,
                                     pendingRefs=0, filesNeedingReindex=0,
                                     filesWithParseErrors=0, filesOverSizeLimit=0))
            result = dict(targets=[{}], callers=[
                dict(name='booking', filePath='main.py', startLine=4)] * 14)
            with patch('codegraph_assist.shutil.which', return_value='/trusted/codegraph'), \
                    patch('codegraph_assist._json_command', side_effect=[status, result]) as command:
                gate = Budget('quick')
                self.assertEqual(inspect(gate, project, 'total'), {'fallback': 'not enabled'})
                command.assert_not_called()
                hints = inspect(gate, project, 'total', enabled=True)
                self.assertEqual(len(hints['locations']), 12)
                self.assertTrue(hints['partial'])
                self.assertEqual(command.call_count, 2)
                self.assertEqual(gate.remaining['actions'], LIMITS['quick']['actions'] - 2)
            for changed in (dict(pendingChanges={'modified': 1}),
                            dict(worktreeMismatch={'indexRoot': '/another'})):
                with patch('codegraph_assist.shutil.which', return_value='/trusted/codegraph'), \
                        patch('codegraph_assist._json_command', return_value={**status, **changed}) as command:
                    self.assertIn('fallback', inspect(Budget('quick'), project, 'total', enabled=True))
                    self.assertEqual(command.call_count, 1)
            with patch('codegraph_assist.shutil.which', return_value='/trusted/codegraph'), \
                    patch('codegraph_assist._json_command', return_value=status) as command:
                with self.assertRaises(RuntimeError):
                    inspect(Budget('quick', actions=1), project, 'total', enabled=True)
                self.assertEqual(command.call_count, 1)
            with patch('codegraph_assist.shutil.which', return_value=None):
                self.assertIn('fallback', inspect(Budget('quick'), project, 'total', enabled=True))

    @unittest.skipUnless(os.environ.get('CRITICS_CODEGRAPH_SMOKE') == '1', 'optional installed CLI')
    def test_codegraph_real_cli(self):
        cli = shutil.which('codegraph')
        self.assertIsNotNone(cli)
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory).resolve()
            subprocess.run(['git', 'init', '-q'], cwd=project, check=True)
            source = project / 'main.py'
            source.write_text('def total(a, b):\n    return a * b\n\ndef booking():\n    return total(10, 2)\n')
            env = {**os.environ, 'CODEGRAPH_TELEMETRY': '0', 'DO_NOT_TRACK': '1'}
            subprocess.run([cli, 'init', '--local-only'], cwd=project, env=env,
                           stdout=subprocess.DEVNULL, check=True, timeout=60)
            gate = Budget('quick')
            hints = inspect(gate, project, 'total', enabled=True)
            self.assertEqual(hints['locations'], [{'name': 'booking', 'filePath': 'main.py', 'startLine': 4}])
            self.assertFalse(hints['partial'])
            self.assertIn('booking', [row['name'] for row in
                          inspect(gate, project, 'total', enabled=True, operation='impact')['locations']])
            source.write_text(source.read_text() + '\ndef extra():\n    return total(1, 2)\n')
            self.assertIn('fallback', inspect(gate, project, 'total', enabled=True))
            subprocess.run([cli, 'sync', str(project)], cwd=project, env=env,
                           stdout=subprocess.DEVNULL, check=True, timeout=60)
            hints = inspect(gate, project, 'total', enabled=True)
            self.assertEqual({row['name'] for row in hints['locations']}, {'booking', 'extra'})

    def test_handoff(self):
        sample = (skill / 'references/ledger.md').read_text().split('```json')[1].split('```')[0]
        with tempfile.TemporaryDirectory() as project:
            path = Path(project) / '.critics/findings.json'
            tool = [sys.executable, skill / 'scripts/ledger.py']
            def save(item):
                return subprocess.check_output(tool + ['save'], cwd=project,
                    input=json.dumps(item), text=True).strip()
            first = json.loads(sample)['findings'][0]
            del first['id']
            self.assertEqual(save(first), 'C-0001')
            second = dict(first, issue='Other issue')
            self.assertEqual(save(second), 'C-0002')
            save(dict(id='C-0001', evidence=['Retested at 375px'],
                      status='verified', decision='Confirmed fix'))
            restored = json.loads(subprocess.check_output(tool + ['show'], cwd=project))
            self.assertEqual(restored, json.loads(path.read_text()))
            self.assertEqual(len(restored['findings']), 2)
            self.assertEqual(restored['findings'][0]['status'], 'verified')
            self.assertEqual(len(restored['findings'][0]['evidence']), 2)
            record = restored['findings'][0]
            self.assertEqual(set(record), set('id issue severity confidence status evidence decision'.split()))
            self.assertTrue(all(record.values()))


if __name__ == '__main__':
    unittest.main()
