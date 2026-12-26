# Optional CodeGraph source navigation

Off by default. This is for the coordinator or source-authorized inspector after
a browser finding, or during an authorized fix/impact check. Do not install or
initialize/rebuild an index during a Critics run. It is not a requirement, not a second
inspector, and not a new task for customer personas. Never pass source, graph
results, private paths or raw evidence to browser-only critics or a public report.

## Set up once, outside the review

If the user opts in, follow the [official CLI documentation](https://colbymchenry.github.io/codegraph/reference/cli/)
for their approved checkout. The MIT [local CodeGraph](https://github.com/colbymchenry/codegraph)
is distinct from hosted SpannerCG. No cloud graph, API key, agent configuration
change or paid dependency is needed. Use a trusted, explicitly installed CLI on
PATH (tested version: 1.6.7). Disable telemetry for every CLI call with
`CODEGRAPH_TELEMETRY=0`. A CLI-only install avoids wiring agent MCP configuration;
for example install the pinned npm package into an isolated prefix with
`npm install --prefix /path/to/isolated-tools --ignore-scripts @colbymchenry/codegraph@1.6.7`
and add its `node_modules/.bin` to PATH. Keep index and source local, inspect project exclusion
rules first, exclude secrets, private data, generated files and unrelated
repositories. Do not index the whole home directory, live customer data or
another checkout. Run `codegraph init --local-only` only from the approved
project root and verify its generated index is excluded from Git. Never commit
or share the index. Consult the official [installation options](https://colbymchenry.github.io/codegraph/getting-started/installation/).

## In a review

Use the graph only if the existing shared host gate can reserve every CLI call
and ensuing model input/output. Before a source query, sync the approved index
(`codegraph sync <project>`) if needed and check
`codegraph status <project> --strict --json`, with telemetry off. Recheck after
edits or checkout changes; reject an index from another worktree, partial/stale
index, pending references, parse/size gaps or recommended rebuild. Do not
silently rebuild or retry. A newer CLI or incompatible result is not proof
of freshness.

For a concrete symbol use `codegraph callers <symbol> --path <project> --limit 12 --json`
or `codegraph impact <symbol> --path <project> --depth 2 --json`. Use a targeted
callee query when appropriate. Prefer at most one graph query for a finding;
do not dump a whole graph or widen the scope automatically. In a Python host,
the included helper routes its two CLI calls through the same gate:

```python
from codegraph_assist import inspect
# gate is the existing shared Budget, NOT a new one.
hints = inspect(gate, approved_project, "confirmed_symbol",
                enabled=True, operation="impact")
```

The helper requires an existing up-to-date index, limits returned locations to
12, and returns a fallback reason for missing CLI/index/symbol, stale or partial
results, ambiguity, timeout or incompatible output. It does not initialize or
sync the index. The host still reserves provider tokens before passing any
result to a model. A denied budget reservation must stop the run, not trigger
more calls.

For unavailable or partial hints use targeted `rg`/file reads under the same
gate. Open the suggested files and reproduce the visible problem; dynamic
calls, unsupported languages and runtime state can be absent from the graph.
Retest the real affected flows. Do not claim a bug or a clean product from graph
results alone. A quick/report-only run need not use the graph at all.

## Measure before recommending

Only test the optimization at a milestone: use the same pinned checkout,
browser findings, model/version, tasks and existing ceilings for paired runs
with and without graph assistance. Randomize run order, use fresh contexts,
record graph setup/sync/query actions and time separately and in totals,
provider-reported input/output/cache tokens and total actions/wall time
including fallback, and independently compare reproduced findings, false
claims, verified fixes and regressions. Retain cap stops and missing usage.
Keep the graph optional unless quality holds and measured costs improve.
No percentage savings is asserted by Critics; other projects' results are not
our benchmark.

Maintainers can run `python3 tools/test.py` from the Critics repository.
With the optional CLI on PATH, `CRITICS_CODEGRAPH_SMOKE=1 python3 tools/test.py`
also checks a synthetic caller/impact, stale-index rejection and sync recovery.
