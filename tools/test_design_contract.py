import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

root = Path(__file__).resolve().parents[1]
report = root / 'skills/critics/scripts/report.mjs'


@unittest.skipUnless(shutil.which('node'), 'requires Node to generate HTML')
class DesignContract(unittest.TestCase):
    def test_optional_report_and_escaping(self):
        with tempfile.TemporaryDirectory() as directory:
            input_path = Path(directory) / 'result.json'
            output_path = Path(directory) / 'report.html'
            data = {'product': 'Synthetic', 'critics': [{'name': 'Mila', 'verdict': 'yes'}],
                    'findings': []}
            def render():
                input_path.write_text(json.dumps(data))
                return subprocess.run(['node', report, input_path, output_path],
                                      capture_output=True, text=True)
            self.assertEqual(render().returncode, 0)
            self.assertNotIn('Design contract observations', output_path.read_text())
            data['design'] = [
                {'criterion': 'Action visible', 'status': 'met', 'evidence': '430×932'},
                {'criterion': 'Motion', 'status': 'deviation', 'evidence': '<script>alert(1)</script>'},
                {'criterion': 'Desktop', 'status': 'unchecked', 'evidence': 'Out of scope'},
            ]
            self.assertEqual(render().returncode, 0)
            html = output_path.read_text()
            self.assertIn('Design contract observations', html)
            self.assertIn('<b>Action visible</b> · Met', html)
            self.assertIn('<b>Motion</b> · Deviation', html)
            self.assertIn('&lt;script&gt;alert(1)&lt;/script&gt;', html)
            self.assertNotIn('<script>alert(1)</script>', html)
            self.assertIn('<b>Desktop</b> · Unchecked', html)
            data['design'][0]['status'] = 'excellent'
            self.assertNotEqual(render().returncode, 0)
            data['design'][0]['status'] = 'met'
            data['design'] *= 3
            self.assertNotEqual(render().returncode, 0)


if __name__ == '__main__':
    unittest.main()
