import json
from pathlib import Path
import tempfile
import subprocess
import unittest
import shutil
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

    def test_shares(self):
        shares = json.loads((skill / 'references/shares.json').read_text())
        self.assertEqual(set(shares), set(LIMITS))
        for mode, plan in shares.items():
            runs = plan['reviewers'] * plan['rounds']
            for key, cap in LIMITS[mode].items():
                planned = runs * plan['each'][key] + plan['coordinator'][key]
                self.assertLessEqual(planned, cap, (mode, key))
                self.assertGreater(plan['coordinator'][key], 0, (mode, key))
            gate = Budget(mode, **plan['each'])
            self.assertEqual(gate.remaining, plan['each'])
            self.assertTrue(gate.dispatch(lambda: True, actions=plan['each']['actions']))
            with self.assertRaises(RuntimeError):
                gate.dispatch(self.fail, actions=1)

    @unittest.skipUnless(shutil.which('node'), 'node is not installed')
    def test_report(self):
        english = ['Keyboard', '200% text', 'Walked away', 'Stayed', 'Findings', 'Coverage',
                   'Unchecked', 'Nobody checked', 'Worst moment', 'seen once', 'What it cost',
                   'did not finish', 'Against a recorded']
        base = dict(lang='bg', product='Demo', critics=[
            dict(name='A', verdict='no', patience=10, left=6, leftAt='The dialog says nothing'),
            dict(name='B', verdict='no', patience=6, left=0, leftAt='The last step'),
            dict(name='C', verdict='unfinished', patience=10, left=7)],
            findings=[dict(title='T', weight='fix', level='once'),
                      dict(title='Traced', weight='fix', level='traced'),
                      dict(title='Small against', weight='polish', level='intended'),
                      dict(title='Serious against', weight='harm', level='intended', decision='D-1')],
            unchecked=['x'], usage=[dict(name='A', actions=28, screenshots=4, tokens=120000)])
        tool = ['node', str(skill / 'scripts/report.mjs')]
        with tempfile.TemporaryDirectory() as folder:
            source, page = Path(folder) / 'result.json', Path(folder) / 'report.html'
            source.write_text(json.dumps(base, ensure_ascii=False))
            subprocess.check_call(tool + [str(source), str(page)], stdout=subprocess.DEVNULL)
            html = page.read_text()
            for word in english:
                self.assertNotIn(word, html)
            first, second = html.split('<article class="critic">')[1:3]
            self.assertIn('Остана', first)
            self.assertIn('Най-лошият момент', first)
            self.assertNotIn('Напусна', first)
            self.assertIn('Напусна', second)
            self.assertIn('видяна веднъж · отворено', html)
            self.assertIn('видяна веднъж, причина в кода · отворено', html)
            self.assertIn('<strong class="unfinished">не стигна</strong>', html)
            self.assertEqual(html.count('Срещу записано решение'), 2)
            self.assertLess(html.index('Serious against'), html.index('>T<'))
            self.assertLess(html.index('>T<'), html.index('Small against'))
            self.assertIn('Вредно · отворено', html)
            self.assertIn('28 действия', html)
            base['findings'][0]['level'] = 'sure'
            source.write_text(json.dumps(base))
            self.assertNotEqual(subprocess.call(tool + [str(source), str(page)], stderr=subprocess.DEVNULL), 0)
            example = root / 'examples/yoga'
            subprocess.check_call(tool + [str(example / 'result.json'), str(page)], stdout=subprocess.DEVNULL)
            self.assertEqual(page.read_bytes(), (example / 'report.html').read_bytes())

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
