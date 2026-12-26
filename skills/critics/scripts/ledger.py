"""Read the project ledger or apply one JSON finding from stdin."""
import json
import re
import sys
import tempfile
from pathlib import Path

path = Path('.critics/findings.json')
enums = {
    'severity': {'harmful', 'blocker', 'should-fix', 'polish'},
    'confidence': {'high', 'medium', 'low'},
    'status': {'open', 'in-progress', 'fixed', 'verified', 'deferred', 'rejected'},
}


def validate(record):
    for field in ('id', 'issue', 'decision', *enums):
        if not isinstance(record[field], str) or not record[field].strip():
            raise ValueError(field)
    if not re.fullmatch(r'C-[0-9]{4,}', record['id']):
        raise ValueError('id')
    for key, values in enums.items():
        if record[key] not in values:
            raise ValueError(key)
    evidence = record['evidence']
    if not isinstance(evidence, list) or not evidence or not all(
            isinstance(e, str) and e.strip() for e in evidence):
        raise ValueError('evidence')


def apply():
    before = path.read_bytes() if path.exists() else None
    data = json.loads(before) if before is not None else {'version': 1, 'findings': []}
    records = data['findings']
    if data['version'] != 1 or not isinstance(records, list):
        raise ValueError('Invalid ledger')
    for record in records:
        validate(record)
    by_id = {r['id']: r for r in records}
    if len(by_id) != len(records):
        raise ValueError('Duplicate ID')
    if sys.argv[1:] == ['show']:
        print(json.dumps(data, ensure_ascii=False))
        return
    if sys.argv[1:] != ['save']:
        sys.exit('Use show or save')
    item = json.load(sys.stdin)
    if 'id' in item:
        old = by_id[item['id']]
        if old['status'] != 'verified' and item.get('status') == 'verified':
            if not set(item.get('evidence', [])) - set(old['evidence']):
                raise ValueError('Missing retest evidence')
        item['evidence'] = list(dict.fromkeys(old['evidence'] + item['evidence']))
        item['decision'] = old['decision'] + '\n' + item['decision']
        old.update(item)
        item = old
    else:
        n = max((int(i[2:]) for i in by_id), default=0) + 1
        item['id'] = f'C-{n:04d}'
        if item['status'] == 'verified':
            raise ValueError('Retest existing finding first')
        records.append(item)
    validate(item)
    path.parent.mkdir(mode=0o700, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        tmp.write(json.dumps(data, ensure_ascii=False, indent=2).encode())
    staged = Path(tmp.name)
    try:
        if before != (path.read_bytes() if path.exists() else None):
            sys.exit('Ledger changed, reconcile first')
        staged.replace(path)
    finally:
        staged.unlink(missing_ok=True)
    print(item['id'])


if __name__ == '__main__':
    apply()
