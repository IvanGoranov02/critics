# Contributing to Critics

Start with a small, reproducible example on a local demo. Keep real customer
data, credentials, private URLs, ledgers and unredacted screenshots out of issues,
commits and reports. Report sensitive problems privately to the maintainer.

Edit the method in `skills/critics/METHOD.md` and its references. Adapters only
locate or bundle that material. Regenerate the prompt with
`python3 tools/adapters.py`. Use a separate branch and include evidence from
the applicable checks in your pull request.

```sh
python3 tools/adapters.py --check
python3 tools/test.py
bash tools/install-test.sh
```

The last check requires Git, Node.js, Claude Code and Codex CLI. It uses
temporary homes and a local marketplace. To evaluate behavior, follow
[the evaluation](evals/README.md) with a fresh reviewer who has not seen the key.
Report misses and false positives alongside successes. Keep English and Bulgarian
installation instructions aligned and preserve MIT attribution to iGoranov.
