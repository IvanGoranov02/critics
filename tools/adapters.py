"""Bundle the same instructions that the two file-based adapters read."""
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
skill = root / 'skills/critics'
files = [skill / 'METHOD.md', skill / 'scripts/checks.js', *sorted((skill / 'references').glob('*.*'))]
prompt = 'Follow the Critics method below for my task. References are included inline.\n'
for path in files:
    prompt += f'\n## {path.relative_to(skill)}\n\n{path.read_text()}'
out = root / 'adapters/prompt.md'
if '--check' in sys.argv:
    if out.read_text() != prompt:
        sys.exit('Run python3 tools/adapters.py')
else:
    out.write_text(prompt)
