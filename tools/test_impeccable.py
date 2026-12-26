import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / 'skills/critics/scripts'))
from budget import Budget, LIMITS
from impeccable_scan import scan


class Detector(unittest.TestCase):
    def test_optional_paths_and_budget(self):
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory).resolve()
            (project / 'index.html').write_text('<p>Fixture</p>')
            gate = Budget('quick')
            with patch('impeccable_scan.shutil.which', return_value='/trusted/impeccable'), \
                    patch('impeccable_scan.subprocess.run') as run:
                self.assertIn('fallback', scan(gate, project, ['index.html']))
                self.assertIn('fallback', scan(gate, project, ['index.html'], enabled=True))
                self.assertIn('fallback', scan(gate, project, ['https://example.test'], enabled=True, offline=True))
                self.assertIn('fallback', scan(gate, project, ['../index.html'], enabled=True, offline=True))
                run.assert_not_called()
                def result(*args, **kwargs):
                    kwargs['stdout'].write(b'[{"antipattern":"x","severity":"warning","file":"index.html","line":3}]')
                    return subprocess.CompletedProcess(args, 2)
                run.side_effect = result
                hints = scan(gate, project, ['index.html'], enabled=True, offline=True)
                self.assertEqual(hints['primary'], 1)
                self.assertEqual(hints['candidates'][0]['file'], 'index.html')
                self.assertEqual(gate.remaining['actions'], LIMITS['quick']['actions'] - 1)
                self.assertEqual(run.call_count, 1)
                with self.assertRaises(RuntimeError):
                    scan(Budget('quick', actions=0), project, ['index.html'], enabled=True, offline=True)
                self.assertEqual(run.call_count, 1)
                run.side_effect = lambda *a, **k: subprocess.CompletedProcess(a, 1)
                self.assertIn('fallback', scan(gate, project, ['index.html'], enabled=True, offline=True))

    @unittest.skipUnless(os.environ.get('CRITICS_IMPECCABLE_SMOKE') == '1', 'optional installed CLI')
    def test_real_detector(self):
        self.assertIsNotNone(shutil.which('impeccable'))
        with tempfile.TemporaryDirectory() as directory:
            project = Path(directory)
            path = project / 'index.html'
            source = ('<!doctype html><html lang="en"><head><title>Fixture</title>'
                      '<style>body{font-family:Inter,sans-serif}'
                      '.hero{background:linear-gradient(90deg,#7c3aed,#ec4899);'
                      'background-clip:text;-webkit-text-fill-color:transparent;}'
                      '.card{border-left:6px solid #7c3aed;border-radius:20px;}</style>'
                      '</head><body><h1 class="hero">Local demonstration</h1>'
                      '<p class="card">Test</p></body></html>')
            path.write_text(source)
            hints = scan(Budget('quick'), project, ['index.html'], enabled=True, offline=True)
            self.assertGreater(hints['primary'], 0)
            self.assertIn('gradient-text', {row['rule'] for row in hints['candidates']})
            self.assertEqual(path.read_text(), source)
            self.assertEqual(list(project.iterdir()), [path])


if __name__ == '__main__':
    unittest.main()
