"""Optional local CodeGraph hints for the coordinator, never the customer cast."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


def _json_command(executable, project, arguments):
    # No shell, no installation and no telemetry. Do not feed subprocess errors
    # or unbounded graph dumps into the model.
    with tempfile.TemporaryFile() as output:
        subprocess.run(
            [executable, *arguments], cwd=project, check=True, timeout=30,
            env={**os.environ, 'CODEGRAPH_TELEMETRY': '0', 'DO_NOT_TRACK': '1'},
            stdout=output, stderr=subprocess.DEVNULL,
        )
        output.seek(0)
        data = output.read(128 * 1024 + 1)
        if len(data) > 128 * 1024:
            raise ValueError('oversized graph result')
        return json.loads(data)


def inspect(gate, project, symbol, *, enabled=False, operation='callers'):
    """Return locations or a fallback reason. The shared gate meters both calls."""
    def fallback(reason):
        return {'fallback': reason}

    if not enabled:
        return fallback('not enabled')
    if operation not in ('callers', 'callees', 'impact'):
        raise ValueError('unsupported graph operation')
    if not symbol.strip() or symbol.startswith('-') or '\n' in symbol or len(symbol) > 256:
        raise ValueError('expected one symbol')
    project = Path(project).resolve()
    executable = shutil.which('codegraph')
    if not executable or not (project / '.codegraph').is_dir() or (project / '.codegraph').is_symlink():
        return fallback('local CLI or project index unavailable')
    try:
        # Never borrow an ancestor/worktree index, or silently rebuild the graph.
        status = gate.dispatch(
            lambda: _json_command(executable, project, ['status', str(project), '--strict', '--json']),
            actions=1,
        )
        index = status['index']
        if (status['initialized'] is not True or Path(status['projectPath']).resolve() != project
                or status['worktreeMismatch'] or status['rebuildInProgress']
                or any(status['pendingChanges'].values()) or status['unparsedLanguages']
                or index['state'] != 'complete' or index['reindexRecommended']
                or any(index[key] for key in ('pendingRefs', 'filesNeedingReindex',
                                              'filesWithParseErrors', 'filesOverSizeLimit'))):
            return fallback('index stale, incomplete or from another project')
        limit = ['--depth', '2'] if operation == 'impact' else ['--limit', '12']
        result = gate.dispatch(
            lambda: _json_command(executable, project, [operation, '--path', str(project),
                                                         '--json', *limit, '--', symbol]),
            actions=1,
        )
        rows = result['affected' if operation == 'impact' else operation]
        if (not result['targets'] or not rows or result.get('changedOnDisk')
                or result.get('ambiguous')):
            return fallback('symbol, relationships or freshness could not be established')
        keys = ('name', 'filePath', 'startLine')
        locations = [{key: row[key] for key in keys} for row in rows[:12]]
        for location in locations:
            path = project / location['filePath']
            if not path.resolve().is_relative_to(project):
                return fallback('graph location outside the authorized checkout')
            location['filePath'] = str(path.resolve().relative_to(project))
        # These are navigation hints, never proof of behavior or complete impact.
        return {'locations': locations, 'partial': bool(result.get('truncated') or len(rows) > 12)}
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError, AttributeError):
        return fallback('graph unavailable or incompatible; use rg and file reads')
    # Budget exhaustion (RuntimeError) deliberately propagates: no fallback call.
