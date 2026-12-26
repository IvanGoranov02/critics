# Does it work?

`planted/site/index.html` is a small booking page with 14 faults put in on purpose (`planted/key.md`). On 25 December 2026 six separate agents reviewed it, each with the same browser, screen sizes and limits. None saw the answers. They were told to work only through the browser; two reported that a script of theirs had printed the tags of some elements, without opening the code.

| Who | Planted faults found | Says where a customer leaves | Tokens |
|---|---|---|---|
| Plain reviewer 1 | 13 of 14 | no | 101,520 |
| Plain reviewer 2 | 14 of 14 | no | 108,080 |
| Plain reviewer 3 | 14 of 14 | no | 105,382 |
| Mila | 14 of 14 | yes, last step on the phone | 109,018 |
| Gustav | 14 of 14 | yes, last step on the computer | 113,015 |
| Leo | 14 of 14 | yes, last step on the phone | 114,191 |

**What this shows.** On a small page a character does not find more faults than a plain reviewer. What it adds is the moment of leaving, the reason and what would change the answer. That is why the skill now sends one plain inspector for the faults and keeps the critics to the story of the customer. That split came after this test and has not been measured yet.

**What it does not show.**
- The page was too easy: nearly everybody found everything, so it cannot tell strong from weak.
- It is one page and one run, and the counting was done by the author.
- The critics' tasks were written by somebody who knew the faults, which favours them.
- The plain reviewers were not asked where a customer would leave.
- It says nothing about whether real customers would leave at the same place.

A harder test needs a product with many screens, and best of all real people doing the same tasks. If you run one, open an issue with the result, also when it is bad.

## Second test · Spoke rental

**No independent results yet.** Four screens, 13 planted faults. Serve only
`python3 -m http.server 8765 --bind 127.0.0.1 --directory evals/rental/site`.
Use a fresh browser profile per run. Give reviewers only the address and task.

> Hire two bikes at Park. Compare the total, edit and reload, confirm and cancel.
> Check limits, unusual navigation, keyboard and both phone widths. Report one
> observable failure per claim with steps. Use demo data only.

Randomize equal-budget plain and Critics runs on the same model and browser.
Give both the same deterministic checks. Freeze all raw claims before the
12-item reporting cut, including tool findings. Record provider token totals
across workers and monotonic wall seconds from preflight through report.
Retain incomplete runs, cap stops and missing usage separately.

An evaluator independent of the task author and reviewers gets shuffled
anonymized claims, the site and rental/key.json after freeze. Reproduce each
claim and assign one key, "false" for disproven claims, "extra" for verified
unplanted defects. Resolve unclear claims with a second independent evaluator
before scoring. Keep the signed grading record privately. The script cannot
verify independence. Count repeated hits once and false claims individually.

`python3 evals/rental/score.py run.json grades.json` takes these shapes
(synthetic format examples only).

```json
{"claims":{"r1":"steps and observation"},"tokens":100,"seconds":5.2}
{"r1":"A"}
```

Limitations include one synthetic client-only app, correlated price and state
bugs, subjective matching, possible key exposure, and no real payments or
customer behavior. Report tool-only hits separately. Never infer superiority
from this fixture alone.
