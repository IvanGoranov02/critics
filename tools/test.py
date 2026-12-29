import json
from pathlib import Path
import tempfile
import subprocess
import unittest
import sys

root = Path(__file__).resolve().parents[1]
skill = root / 'skills/critics'


sys.path.insert(0, str(skill / 'scripts'))
from budget import Budget, LIMITS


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

    def test_web_copy_value_contract(self):
        roster = (skill / 'references/experts.md').read_text()
        brief = (skill / 'references/brief.md').read_text()
        prompt = (root / 'adapters/prompt.md').read_text()
        self.assertIn('Web copy value (ruthless editor)', roster)
        self.assertIn('Web copy value / Domain', brief)
        self.assertIn('make Web copy value the priority', roster)
        self.assertIn('add a reviewer, round or budget automatically', roster)
        self.assertIn('Remove\n  it entirely, not a shorter version', roster)
        examples = roster.split('Regression examples')[1].split('## Choosing')[0]
        decisions = {line.split('|')[1].strip(): line.split('|')[3].strip()
                     for line in examples.splitlines() if line.startswith('| “')}
        self.assertEqual(decisions, {
            '“Your success is our passion.”': 'DELETE',
            '“Built using our innovative architecture.”': 'DELETE',
            '“All numbers in this chart are demo data.”': 'MERGE',
            '“Demo data — these are not actual results.”': 'KEEP',
            '“€49/month, cancel anytime.”': 'KEEP',
            '“Enter a valid email address.”': 'KEEP',
        })
        self.assertIn(roster, prompt)
        self.assertIn(brief, prompt)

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
