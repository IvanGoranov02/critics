# Critics

A checklist tells you what is broken. It does not tell you at which moment a customer gives up, what tipped it, or whether the page bores exactly the person who pays. That is what the critics are for. Three things make them work:

- they **want opposite things**, so they cannot all be pleased by the same compromise;
- they **use** the product instead of looking at pictures of it;
- they **may leave**. Simulated customers are known for being too patient and too kind, so each critic has a budget of patience and must say at which moment it ran out.

Beside them goes one **inspector**, a plain reviewer without a character, who hunts for faults. In a test on a small page with 14 planted faults (`evals/` in the repository) plain reviewers found as many as the characters did. So do not use characters as bug hunters: one inspector covers that for less, and the critics can stay short and tell the story of a customer.

The critics are invented people played by a model. They find faults and irritations. They do not prove that anyone will pay, so never present a verdict as customer research.

## Size

| Asked for | Who goes | Rounds | Good for |
|---|---|---|---|
| `quick` | 2 critics, inspector | 1, report only | one page, a deck, an offer |
| normal | 3 or 4, inspector | up to 3, with fixes | a product with several roles |
| `full` | 5 to 8, inspector | up to 3, with fixes | before a launch |

Respect requested names, counts and stricter limits. Only judge means no fixes.
Default to normal. Quick is always report only.

## Preflight and hard stop

Before starting, show the mode, reviewers including inspector, rounds, estimate
and ceilings from `references/limits.json`. Estimate tokens as reviewers × rounds
× 110,000 for one small page or 160,000–240,000 for many screens, plus planned
coordination, research, fixes and report overhead. Count planned browser/tool
steps and captures separately. If over, reduce scope with the user or stop.

Use one host gate across all workers and rounds, including retries, research,
fixes and reporting. Before dispatch reserve the maximum input and output tokens
(including images, tools and reasoning), one action per individual tool or browser
step even inside batches, and one screenshot per capture (also an action).
Bound generation at the provider. Reserve final reporting capacity up front.
Never refund reservations or reset on resume. On any exhausted counter or denied
reservation stop new work immediately, even after a critic leaves. Return the
last checkpoint with usage, stop reason and unchecked scope. Never auto-upgrade.

Python hosts can wrap every call through one shared `scripts/budget.py` Budget
instance, e.g. `gate = Budget('quick')`, `gate.dispatch(capture, actions=1, screenshots=1)`.
Other hosts must enforce equivalent limits. Instructions alone cannot meter a
provider. If any upper bound or shared enforcement is unavailable, give only
the preflight and identify the missing capability. Do not start the review.

## 1. Agree what is judged

Load `references/ledger.md` and follow it throughout, including partial runs. Keep the ledger separate from product edits.

Find out from the conversation and the project, and ask only what is still missing. If nobody can answer, assume, and state the assumption in the report:

- the address or how to start it, and which screens and flows matter;
- who really buys it and who uses it every day;
- the decision that the critic makes at the end: "would you buy it" fits software, "would you write to them" a studio's site, "would you book here" a booking page;
- what is known and being handled, so nobody reports it again.

Apply `references/safety.md` before navigation and throughout the run.
Use a disposable local or isolated preview. Block mutations by default.

### Deterministic pass before reviewers

Inject `scripts/checks.js` before navigation as an initialization script.
On each settled screen traverse one full Tab cycle, then evaluate
`await window.criticsChecks({required:["price","phone","hours"], tabCycle:true, links:["/terms.html"]})`.
Select only applicable fields and explicitly safe same-origin static paths.
Each path costs one action. Allow HEAD only on the isolated local fixture,
otherwise pass no paths and mark links unchecked. Set tabCycle false if incomplete.
Store the returned strings with screen labels in report `checks`. Reproduce
candidates before counting them, especially hash routes and custom controls.
These heuristics miss complex backgrounds, localized formats and browser-native
console messages. Mark unavailable checks unchecked, never infer a pass.

### Optional static design preflight

At milestones, if the user opts in and authorizes local source reads, the
coordinator may use the existing offline Impeccable detector before dispatching
reviewers. See `references/impeccable.md`. This is a bounded deterministic
candidate pass, not an additional critic, model review, grade or proof of a
usable product. Use the existing gate, reproduce candidates, and keep the
customer cast browser-only. Missing tooling or isolation means skip this pass.

## 2. Find out who the customers are

Look at the product first: what it is for, who opens it first, who pays, who is left with it every day. Write that down in three sentences.

For `quick`, go on from there and mark the critics as assumptions. Otherwise learn about those people from outside with `references/research.md`: what they complain about in reviews of similar products, how they buy, published statistics. If the project already holds a profile for this kind of product, use it and refresh only what is older than a year.

The profile keeps the critics from being the model's stereotypes. It does not turn them into real customers.

## 3. Cast the critics

Read `references/minds.md` (how a customer thinks, in six dials and four forces) and `references/cast.md` (twelve ready characters). Then:

1. Start with two who pull in opposite directions **for this product**.
2. Add one for every group in the profile whose needs those two do not cover.
3. Check the spread: on each dial that matters here somebody stands at each end. Several people who all read carefully and forgive everything are one critic.
4. Name a finding that only this critic could make. If there is none, leave them out.

Change work, tasks and irritations to fit the product. "Close the garden because it rains and move the guests" finds more than "look at the floor plan".

Assign every critical flow across the panel before starting. Default matrix
in CSS pixels: small phone 320×568, large phone 430×932, desktop 1440×900,
desktop keyboard only (Tab, Shift+Tab, Enter, Escape, visible focus, no trap),
and desktop at 200% text size (clipping, wrapping, controls). Distinguish
emulation from real devices. In report `coverage` use keys small, large,
desktop, keyboard, text200. For each give tested flows, evidence and gaps,
including skipped cells and stop reasons. Report partial coverage explicitly.

## 4. Send them in

Start each critic and the inspector as their own agents, all at once, with `references/brief.md` filled in. Critics who read each other start to agree. Do not tell them what you are proud of or worried about.

If agents are not available, play them one after another, each with a filled-in brief, its own tasks in the browser and a report saved before the next one starts. Say in the result that it was done this way, because it is less independent.

## 5. Sort what comes back

Critics are sometimes wrong. Before fixing:

- Confirm each serious finding yourself, in the product or in the code.
- Join the lists: the inspector's says what is broken, the critics' logs say what it costs.
- Put first what made somebody leave, then what several of them named.
- When they contradict each other, do not average them into something neither likes. Make it a choice (a theme, a setting) if the product serves both, otherwise side with the real buyer and say so.
- Drop a finding with a reason, never in silence.

Order: untrue or harmful to a customer, then blocks the decision, then should fix, then polish. What needs a decision about price, scope, law or another platform's rules goes to the person, not into the code. Say whether the rule itself was checked.

## 6. Fix, then bring the same critics back

Fix the serious ones, check that nothing else broke, and continue **the same agents** where possible, so they remember. If they are gone, give the new ones their old list. Bring back those who said no and those whose findings were fixed. The inspector goes over what was changed.

A returning critic first goes through the old list (fixed, partly, not fixed, with proof) and only then looks for new faults, at most 12. Without this order each round is a fresh pile of remarks and nobody knows whether things improve.

Stop when every critic says yes and nothing is worse than polish, or when the rounds run out. They can always find one more thing, so "nothing left to say" is not a goal. If the third round still says no, look at the reasons together: the same complaint coming back means that the idea is wrong, not its details. Tell the person instead of starting a fourth round.

## 7. Report

Write in the person's language, at most 12 findings however many came in, without names of files:

- who the critics stand for and which sources that rests on, with links;
- each verdict with price, switching cost and named alternative, the moment that critic would have left, and what would change their mind;
- what several of them named, what was fixed, how many old findings are closed;
- what is left and why, including what you rejected;
- what nobody checked: real phones, real customers, sizes and flows not visited.

If scripts are unavailable, return the text report and disclose the missing HTML. Otherwise, for anything to be shown to others, also make the page. Fill in a JSON file as described at the top of `scripts/report.mjs` and run `node scripts/report.mjs result.json report.html`. It gives one self-contained file. Leave out screenshots with real people's data.

For real feedback follow `references/calibration.md` and refresh the private profile.
