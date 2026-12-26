# Project ledger

The coordinator alone maintains `.critics/findings.json` in the reviewed project.
Keep it private and out of version control. Never store credentials, personal data
or raw page contents. Use redacted steps and project-relative evidence paths.
Before planning, load the previous file and check its version, required fields
and unique IDs. Start with {"version":1,"findings":[]} only on a confirmed first
run. If malformed or unavailable, request the last valid copy before updates.
Without file access ask for the file inline and return its complete replacement
for saving at the same path. State that persistence requires this handoff.

Example after one observation:

```json
{
  "version": 1,
  "findings": [{
    "id": "C-0001",
    "issue": "Booking / confirmation hidden at 375px",
    "severity": "blocker",
    "confidence": "high",
    "status": "open",
    "evidence": ["375x812, pick a slot, next button covers confirmation"],
    "decision": "Pending owner review"
  }]
}
```

All fields required. Match by flow and failure, even across translated reports.
Reuse the ID, append evidence, retain unrelated entries and prior decisions
(append dated changes to decision). Allocate the next integer above the largest
existing ID, padded to at least four digits. Never recycle or delete.
Severity in descending order is harmful, blocker, should-fix, polish.
Confidence is high for reproduced, medium for one direct observation, low for
inference. Status is open, in-progress, fixed, verified, deferred or rejected.
Record the reason for deferral or rejection. Require retest evidence for verified.
Reopen regressions on the old ID. Carry open work into the next brief by ID.

Checkpoint after each result and retest, including findings beyond the report
limit. Validate the full JSON, check the original has not changed, then replace
via a temporary sibling file and rename. On conflict stop and reconcile by ID.
Include IDs in the report. Never include the whole ledger in shared HTML.

With filesystem and Python access, run from the project root using the installed
script path. Use `python3 scripts/ledger.py show` to read, or pipe one finding
object into `python3 scripts/ledger.py save`. Omit id on creation. For updates
send id, new evidence and dated decision plus changed fields. Use a single
writer. The helper appends evidence and decisions. Without it follow the same
file contract manually.
