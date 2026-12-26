"""Print anonymous per-flow counts for the private profile."""
import json
import sys
from collections import Counter, defaultdict
from datetime import date

counts = defaultdict(Counter)
sessions = defaultdict(set)
with open(sys.argv[1], encoding='utf8') as stream:
    for line in stream:
        item = json.loads(line)
        date.fromisoformat(item['date'])
        outcome, flow = item['outcome'], item['flow']
        if outcome not in ('predicted', 'missed', 'invented') or not item['observation']:
            sys.exit('Invalid observation')
        if bool(item['prediction']) != (outcome != 'missed'):
            sys.exit('Check prediction ID')
        counts[flow][outcome] += 1
        sessions[flow].add(item['session'])
for flow in sorted(counts):
    print(json.dumps(dict(flow=flow, sessions=len(sessions[flow]), **counts[flow])))
