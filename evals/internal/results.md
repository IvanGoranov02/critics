# Internal-system eval — pilot results, 28 December 2026

Four arms, one run each, same model, blind to `key.md`. Reviewers read the
fixture file and simulated the tasks; this was **not** a live-browser run, and
scoring was done by the fixture's author against the key. Treat it as a pilot
that checks the protocol, not as proof.

| Arm | Setup | Planted faults found (of 14) | False claims | Extra verified findings |
|---|---|---|---|---|
| A | Plain reviewer | 14 | 0 | submitted request never appears; export is a stub; search matches salary/dates; low-contrast text |
| B | Profiling only | 14 | 0 | Approve-all also approves search-hidden rows; no edit/withdraw; nothing persists on reload; export stub |
| C | Experts only (v1 customer cast) | 14 | 0 | submitted request never appears; sick leave routed like annual leave |
| D | Full v2 (profiling + experts) | 14 | 0 | export stub; search scope unclear |

**What this shows.** The fixture is too easy: every arm found everything,
including the plain reviewer. Like the first booking-page test, it cannot
separate strong from weak, and it does **not** show that profiling or experts
improve fault detection.

**What differed anyway.** Arms B and D named the actors correctly (rare
employee vs approving manager), used escalate/work-around verdicts, and gave
the moment each actor gives up. Arm C's customer cast still reached the right
faults but framed them as a purchase decision, which is the wrong story for an
internal system. Arm D added a weighted-vote decision on bulk approval with
recorded dissent. That is better diagnosis, not better detection — the same
honest split as v1.

**What a real test needs.** A harder, multi-screen fixture where faults
require role switching and comparing screens; clean flows and benign choices
to measure false positives; live-browser runs at equal token budget; several
runs per arm; scoring by someone who did not write the fixture, blind to arm.
Until then, v2's profiling and experts are a better-aimed panel, unproven as
a better fault finder.
