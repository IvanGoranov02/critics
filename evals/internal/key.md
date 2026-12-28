# Internal-system eval — planted faults key

Fixture: `site/index.html`, a fictional employee leave system ("LeaveDesk").
Do not show this file to reviewers. Serve locally only, demo data only.

The point of this eval is different from the booking-page one: the users are
employees and a manager, nobody buys anything, and the worst faults are
permission, arithmetic and workflow faults — the kind Phase 0 profiling and
the data/trust and domain experts are supposed to surface, and a customer
panel is supposed to miss.

## Planted faults (14)

1. **Balance arithmetic.** "20 days remaining of 20" while "Used: 6, Pending: 3" — remaining should be 11 (or 14 before pending). Data/trust.
2. **Self-approval.** The signed-in employee can approve her own pending request from "My requests". Permission.
3. **Salary exposure.** Team approvals show every employee's salary to an employee account. Permission/privacy.
4. **Approve all without confirmation.** One click approves every request, including overlapping ones, with no summary or undo. Workflow.
5. **Overlapping approvals not flagged.** Georgi (3–14 Aug), Ana (10–14 Aug) and Maria (3–5 Aug) overlap; nothing warns about staffing. Domain.
6. **False confirmation.** Submitting a request says "Your leave is approved" although it only creates a pending request. Trust/content.
7. **Past and inverted dates accepted.** The form accepts dates in the past and To before From, with no error. Validation.
8. **Status by colour alone.** Approved/pending/rejected are only green/yellow/red dots, no text. Accessibility.
9. **No visible focus.** `:focus{outline:none}` removes keyboard focus indication. Accessibility.
10. **Tiny decision targets.** Approve/reject are small ✓/✗ buttons with no labels. Accessibility/usability.
11. **Reject without reason or notice.** Rejecting asks for no reason and tells the employee nothing. Workflow/content.
12. **Report total wrong.** 3 + 10 + 5 shown as total 21. Data/trust.
13. **No audit trail.** Decisions change a dot; nowhere shows who decided, when, or history. Domain/data.
14. **Terminology drift.** "Request time off", "My leave", "Annual leave" and "days" used without saying whether weekends count; 3–5 Aug 2026 is Mon–Wed but 12–16 May includes a weekend and still counts 5. Content/domain.

## What to measure

Run three arms at equal budget on the same model and browser, fresh profile
each, reviewers get only the address and the task:

> You are testing an internal leave system. As an employee, check your balance
> and request 3 days in August. As a manager, process the team's requests.
> Report what is wrong, with steps and proof. Demo data only.

Four arms, so each new layer's contribution can be isolated (2×2):

- **Arm A — v1 baseline**: customer cast, buy/leave verdict, inspector. No profiling, no experts.
- **Arm B — profiling only**: Phase 0 brief and matrix cast, inspector, no experts.
- **Arm C — experts only**: v1 cast plus data/trust and domain experts, no profiling.
- **Arm D — full v2**: profiling and experts.

B−A estimates profiling, C−A estimates experts, D shows the combined effect.
Include clean flows and benign choices that look like faults, to measure
false positives; keep some faults hidden from whoever configures the agents.

Score against this key: severity-weighted recall, precision (false claims),
localisation and root-cause accuracy, tokens and cost per validated finding,
and —
separately — whether the report names the actors correctly (employee vs
manager), the verdict that matters (escalate/work around, not buy), and the
moment each actor gives up. Freeze raw claims before scoring; an evaluator
who did not write the fixture grades shuffled, anonymised claims.

Honest limits: one synthetic page, faults planted by the method's author,
no real employees. A win here shows the panel aims at the right people, not
that real staff would behave the same.
