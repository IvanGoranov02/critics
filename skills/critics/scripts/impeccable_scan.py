"""Optional, static-only Impeccable preflight; never a model-based UX score."""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile


def scan(gate, project, files, *, enabled=False, offline=False):
    """The host must enforce offline execution and checkout-scoped reads."""
    def fallback(reason):
        return {'fallback': reason}

    if not enabled:
        return fallback('not enabled')
    if not offline:
        return fallback('offline host isolation unavailable')
    project = Path(project).resolve()
    executable = shutil.which('impeccable')
    if not executable:
        return fallback('local Impeccable CLI unavailable')
    targets = sorted({(project / path).resolve() for path in files})
    markup = {'.html', '.htm', '.jsx', '.tsx', '.vue', '.svelte'}
    if (not 0 < len(targets) <= 25
            or not any(path.suffix.lower() in markup for path in targets)
            or any(not path.is_relative_to(project) or not path.is_file()
                   or path.suffix.lower() not in markup | {'.css'} for path in targets)):
        return fallback('select 1–25 local UI files inside the approved checkout')

    def detect():
        with tempfile.TemporaryFile() as output:
            result = subprocess.run(
                [executable, 'detect', '--no-config', '--json', *map(str, targets)],
                cwd=project, stdout=output, stderr=subprocess.DEVNULL, timeout=30,
            )
            if result.returncode not in (0, 2):
                raise ValueError('incomplete scan')
            output.seek(0)
            data = output.read(128 * 1024 + 1)
            if len(data) > 128 * 1024:
                raise ValueError('oversized scan')
            return result.returncode, json.loads(data)

    try:
        # Exactly one host-metered CLI action. Provider input/output still uses
        # the same gate; no permission to dispatch additional agents.
        code, rows = gate.dispatch(detect, actions=1)
        if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
            raise ValueError('incompatible scan')
        candidates = []
        for row in rows:
            path = (project / row['file']).resolve()
            if not path.is_relative_to(project):
                return fallback('scan reported a location outside the approved checkout')
            candidates.append({'rule': row['antipattern'], 'severity': row['severity'],
                               'file': str(path.relative_to(project)), 'line': row['line']})
        primary = sum(item['severity'] != 'advisory' for item in candidates)
        if (code == 2) != bool(primary):
            raise ValueError('inconsistent scan')
        candidates.sort(key=lambda item: {'error': 0, 'warning': 1, 'advisory': 2}.get(item['severity'], 3))
        return {'scanned': len(targets), 'primary': primary, 'advisory': len(candidates) - primary,
                'candidates': candidates[:12], 'partial': len(candidates) > 12}
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError):
        return fallback('detector failed or gave incompatible output; use existing browser checks')
    # Budget exhaustion (RuntimeError) propagates; no further work on denial.
