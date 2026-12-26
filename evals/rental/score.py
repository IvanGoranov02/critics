"""Score a frozen run against a separate blind adjudication."""
import json
import sys
from pathlib import Path
from math import isfinite

key = json.loads(Path(__file__).with_name('key.json').read_text())
run, decisions = [json.loads(Path(p).read_text()) for p in sys.argv[1:]]
claims = run['claims']
if not isinstance(claims, dict) or set(claims) != set(decisions):
    sys.exit('Grade every claim exactly once')
if type(run['tokens']) is not int or run['tokens'] <= 0 or not (
        type(run['seconds']) in (int, float) and isfinite(run['seconds']) and run['seconds'] > 0):
    sys.exit('Require measured tokens and elapsed seconds')
grades = list(decisions.values())
if set(grades) - set(key) - {'false', 'extra'}:
    sys.exit('Unknown grade')
hits = key.keys() & set(grades)
print(json.dumps(dict(found=len(hits), planted=len(key), recall=len(hits)/len(key),
                      false_positives=grades.count('false'), extra=grades.count('extra'),
                      missed=sorted(key.keys()-hits), tokens=run['tokens'], seconds=run['seconds'])))
