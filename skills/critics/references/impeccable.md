# Optional Impeccable design preflight

Default: off. At milestones, after preflight and before paying for the customer
panel (or as a separately authorized static-only check), the coordinator may run
the open-source [Impeccable detector](https://github.com/pbakaus/impeccable).
It catches deterministic style/accessibility candidates; it does not simulate
customers, judge conversion, prove a product usable, or measure AI authorship.
Intentional brand choices can trigger heuristics. Never use a detector result
as an automatic fix or a numerical UX grade. Existing browser checks and real
reviewers remain authoritative.

## Local setup, outside a review

Use only the official CLI, installed by the user or approved for an isolated
tools directory. For example, tested npm package `impeccable@4.13.21` (engine
0.1.56, Apache-2.0) can be installed with
`npm install --prefix /path/to/isolated-tools --ignore-scripts --no-audit --no-fund impeccable@4.13.21`.
Use the already installed executable on PATH. Do not invoke the skill installer,
agent hooks, auto-download a missing engine, install globally, or use model-based
`audit`/`critique` commands. [Official detector documentation](https://github.com/pbakaus/impeccable/blob/main/README.npm.md)
describes the output modes and exit statuses.

## Run once with local sources

The owner must authorize the source access. The host must enforce network-denied
execution and scope filesystem reads to the approved, non-sensitive checkout
and trusted CLI/runtime; no production/customer records. HTML scans can read
linked local CSS. Select no more than 25 relevant local UI files including markup
(HTML, JSX, TSX, Vue or Svelte). Never scan URLs, CDP browsers, directories,
unrelated projects, secrets, or live sessions. If this isolation is unavailable,
skip the detector, not the existing browser checks.

One invocation is one metered CLI action within the same shared gate. Reserve
provider tokens before giving its output to any model. For other capable hosts,
run from the approved checkout:

```sh
impeccable detect --no-config --json src/Page.tsx
```

No project detector config, inline waivers or DESIGN.md are loaded; discuss any
intentional styling before treating it as a finding. Do not run `--fix`,
`--write`, `--before`, `--kept`, live-server or other commands that change state.
Exit 0 means no **primary** static findings (advisories may remain), 2 means
primary candidates found, and 1 means at least one requested target failed.
A failed or partial scan is not a pass. Limit output to 12 location hints,
prioritizing errors/warnings; keep total and advisory counts and note truncation.
Do not pass raw snippets, private paths or source to customer personas/public
reports. Verify each relevant candidate in the browser or authorized source.
Never infer accessibility or aesthetics from a zero result.

Python hosts can use the installed helper with the existing gate:

```python
from impeccable_scan import scan
# offline=True asserts actual host isolation; it does not create a sandbox.
# gate is the existing shared Budget, NOT a new one.
hints = scan(gate, approved_project, ["src/Page.tsx"], enabled=True, offline=True)
```

The helper does not install or start anything beyond the single scan. It returns
a fallback reason for missing CLI, missing isolation, invalid paths, timeout
or failed/incompatible output. A denied budget reservation must stop the run.

## Evidence and economics

In the public Spoke rental fixture, this detector returned zero static candidates
despite 13 planted behavioral failures. A synthetic styled fixture triggered
gradient text, accent-border and font warnings. This proves neither customer
quality nor token savings. At milestones, compare with/without this preflight on
the same pinned checkout, model and budget; record total provider tokens,
actions, time and independently verified findings/false positives, including
the scan and retest. Don't pay for a separate panel just to validate the detector.

Maintainers: `python3 tools/test_impeccable.py`. With the pinned local CLI and
an isolated synthetic fixture, opt in to the real smoke with
`CRITICS_IMPECCABLE_SMOKE=1 python3 tools/test_impeccable.py`.
