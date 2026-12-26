# Release checks

Target date 6 January 2027. Keep the repository private pending owner approval.

## Clean installation evidence

Run `bash tools/install-test.sh` with Claude Code, Codex CLI and Node on PATH.
Each route used a different temporary home and empty Git repository.
The script compared installed files with the source and checked the embedded
PNG in each generated HTML report. Observed output excerpts follow.

```text
2.1.358 (Claude Code)
skills: critics:critics
Successfully installed plugin: critics@critics (scope: user)
Version: 1.0.0
Status: ✔ enabled
Written report.html (40 KB)
PASS plugin
✔ Validation passed
Written report.html (40 KB)
PASS copy
codex-cli 0.172.0-alpha.2
Written report.html (40 KB)
PASS codex
```

Claude warned about a missing catalog icon. Codex skipped temporary PATH
helpers and still exposed the method path in debug prompt input.
Scope covers local marketplace installation, copied skill validation and
Codex context discovery. Remote installation and live model reviews remain
untested. Run a metered review before claiming end-to-end support.
The Python gate only controls operations routed through it by the host.

## Before changing visibility

Repeat Gitleaks on all refs and the working tree. Inspect author and committer
metadata, messages, media and contact details separately. Resolve personal
metadata with the owner before release. Verify the approved GitHub About
description and topics. Obtain approval for merge and for each publication.

## Additional smoke checks

The install script also checked the complete plain prompt in an empty directory.
This verifies packaging only. No external assistant received the private prompt.

With the Spoke server from evals/README.md running, execute
`python3 tools/browser-test.py` from the repository root with Python Playwright
and /usr/bin/chromium. The browser check itself uses only browser APIs.
Chromium 156 reported a 404, a 1.61 contrast ratio, keyboard and console signals
and missing contact/price/hours signals. The hours check hid the fixture footer.
A valid application hash also triggered a candidate. Review candidates manually.

```text
PASS matrix
PASS budget stopped confirmation
PASS fresh context reset
PASS offline report
```

The test lowered the screenshot ceiling to one, captured the review page and
verified that the gate denied the next confirmation click. The offline test
loaded HTML contents into Chromium with networking disabled because the managed
browser blocked direct file navigation. It checked the embedded image and author
link. This is a smoke test, not a scored review or accessibility certification.

`python3 tools/test.py` exercised all three budget dimensions in all modes
and created, updated and reread two findings across four Python processes.
The rental scorer was exercised only with synthetic grades. Independent
results, actual provider billing and timing remain outstanding.
