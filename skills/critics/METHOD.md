# Critics

A checklist tells you what is broken. It does not tell you at which moment a
person gives up, what tipped it, or whether the product bores exactly the
person who pays — or exhausts the employee who must use it all day. That is
what the critics are for. Three things make them work:

- they **want opposite things**, so they cannot all be pleased by the same compromise;
- they **use** the product instead of looking at pictures of it;
- they **may leave**. Simulated users are known for being too patient and too
  kind, so each critic has a budget of patience and must say at which moment
  it ran out. Where leaving is impossible (internal systems), the verdict is
  escalate, work around, or go back to the spreadsheet.

Beside the user critics stand **experts** (`references/experts.md`), who judge
the craft — design, layout, accessibility, motion, content, web copy value, domain, data —
without playing a customer and without a buy verdict, and one **inspector**, a
plain reviewer without a character, who hunts for faults. In a test on a small
page with 14 planted faults (`evals/` in the repository) plain reviewers found
as many as the characters did. So do not use characters as bug hunters: one
inspector covers that for less, and the critics can stay short and tell the
story of a user.

The critics are invented people played by a model. They find faults and
irritations. They do not prove that anyone will pay or stay, so never present
a verdict as user research.

## Size

| Asked for | Who goes | Rounds | Good for |
|---|---|---|---|
| `quick` | 2 critics, 1 expert, inspector | 1, report only | one page, a deck, an offer |
| normal | 3 or 4 critics, 1–2 experts, inspector | up to 3, with fixes | a product with several roles |
| `full` | 5 to 8 critics, 2–3 experts, inspector | up to 3, with fixes | before a launch |

Respect requested names, counts and stricter limits. Only judge means no fixes.
Default to normal. Quick is always report only.

## Preflight and hard stop

Before starting, show the mode, reviewers including experts and inspector,
rounds, estimate and ceilings from `references/limits.json`. Estimate tokens
as reviewers × rounds × 110,000 for one small page or 160,000–240,000 for many
screens, plus planned coordination, research, fixes and report overhead.
Count planned browser/tool steps and captures separately. If over, reduce
scope with the user or stop.

Use one host gate across all workers and rounds, including retries, research,
fixes and reporting. Before dispatch reserve the maximum input and output
tokens (including images, tools and reasoning), one action per individual tool
or browser step even inside batches, and one screenshot per capture (also an
action). Bound generation at the provider. Reserve final reporting capacity up
front. Never refund reservations or reset on resume. On any exhausted counter
or denied reservation stop new work immediately, even after a critic leaves.
Return the last checkpoint with usage, stop reason and unchecked scope. Never
auto-upgrade.

Python hosts can wrap every call through one shared `scripts/budget.py` Budget
instance, e.g. `gate = Budget('quick')`, `gate.dispatch(capture, actions=1, screenshots=1)`.
Other hosts must enforce equivalent limits. Instructions alone cannot meter a
provider. If any upper bound or shared enforcement is unavailable, give only
the preflight and identify the missing capability. Do not start the review.

Load references only when their phase needs them: `profiling.md` for phase 0,
`cast.md` and `minds.md` for casting, the chosen experts' section of
`experts.md`, `brief.md` for dispatch. Do not preload the whole folder.

## 0. Profile the product and its people

Follow `references/profiling.md`. Recon the documents, screens, code (roles,
permissions, data model) and copy, then write the Product & People Brief: kind
of product, actors (payer, daily user, rare user, approver, auditor, support,
outsider), critical flows with the cost of failure, and the verdict each actor
gives. At most 30 sentences, each claim tagged `[code]`, `[screen]`, `[doc]`
or `[assumption]`, with a confidence line.

This brief decides everything after it: who the critics are, which experts are
called, what "leaving" means, and whose vote weighs more. If the brief is
mostly assumptions, mark the cast as hypotheses in the report.

## 1. Agree what is judged

Load `references/ledger.md` and follow it throughout, including partial runs.
Keep the ledger separate from product edits.

From the brief and the conversation, and asking only what is still missing:

- the address or how to start it, and which screens and flows matter;
- the decision each critic makes at the end, from the brief's verdict types:
  "would you buy it" for software, "would you write to them" for a studio,
  "would you book here", "would you keep using it without a workaround",
  "would you approve this", "would you escalate";
- what is known and being handled, so nobody reports it again.

Apply `references/safety.md` before navigation and throughout the run.
Use a disposable local or isolated preview. Block mutations by default.

### Deterministic pass before reviewers

Inject `scripts/checks.js` before navigation as an initialization script.
On each settled screen traverse one full Tab cycle, then evaluate
`await window.criticsChecks({required:["price","phone","hours"], tabCycle:true, links:["/terms.html"]})`.
Select only applicable fields and explicitly safe same-origin static paths.
Each path costs one action. Allow HEAD only on the isolated local fixture,
otherwise pass no paths and mark links unchecked. Set tabCycle false if
incomplete. Store the returned strings with screen labels in report `checks`.
Reproduce candidates before counting them, especially hash routes and custom
controls. These heuristics miss complex backgrounds, localized formats and
browser-native console messages. Mark unavailable checks unchecked, never
infer a pass.

Share one evidence pack with every reviewer, so nobody re-discovers the map —
but keep it raw: screens, checks, the brief with its source tags. One
critic's interpretation never enters the pack as fact; agreement inherited
from the pack is not independent confirmation. Record which references were
loaded and which were skipped. Critics still do their own tasks in the browser.

## 2. Learn about those people

For `quick`, go on from the brief and mark the critics as assumptions.
Otherwise learn about the brief's actors from outside with
`references/research.md`: what they complain about in reviews of similar
products, how they buy or work, published statistics. If the project already
holds a profile for this kind of product, use it and refresh only what is
older than a year.

The profile keeps the critics from being the model's stereotypes. It does not
turn them into real users.

## 3. Cast the critics, pick the experts

Read `references/minds.md` (how a user thinks, in six dials and four forces)
and `references/cast.md` (seeds and the casting matrix). Then:

1. Start with two actors from the brief who pull in opposite directions
   **for this product** — customer against approver, daily user against rare
   user, payer against the person left with it.
2. Add one for every actor group whose needs those two do not cover.
3. Check the spread: on each dial that matters here somebody stands at each
   end. Several people who all read carefully and forgive everything are one
   critic.
4. Name a finding that only this critic could make, as a test hypothesis
   ("a rare user may confuse saved, submitted and approved"). If there is
   none, or the critic would behave like one already cast, leave them out.
   Casting is coverage-driven, not quantity-driven.
5. Give each critic a vote weight from the brief: share of the actor group
   and stakes of their flows. Weights are declared before the run, not after
   seeing who agrees with whom.

Change work, tasks and irritations to fit the product. "Close the garden
because it rains and move the guests" finds more than "look at the floor plan".
For internal systems, tasks come from the critical flows, including the
unhappy paths: empty, error, interruption, permission denied, exit.

Pick experts from `references/experts.md` by the brief's kind. Experts get the
evidence pack and the screens, not a character.

Assign every critical flow across the panel before starting. Default matrix
in CSS pixels: small phone 320×568, large phone 430×932, desktop 1440×900,
desktop keyboard only (Tab, Shift+Tab, Enter, Escape, visible focus, no trap),
and desktop at 200% text size (clipping, wrapping, controls). Distinguish
emulation from real devices. In report `coverage` use keys small, large,
desktop, keyboard, text200. For each give tested flows, evidence and gaps,
including skipped cells and stop reasons. Report partial coverage explicitly.

## 4. Send them in

Start each critic, expert and the inspector as their own agents, all at once,
with `references/brief.md` filled in. Critics who read each other start to
agree. Do not tell them what you are proud of or worried about.

If agents are not available, play them one after another, each with a filled-in
brief, its own tasks in the browser and a report saved before the next one
starts. Say in the result that it was done this way, because it is less
independent.

## 5. Sort, then decide democratically

Critics are sometimes wrong. Before fixing:

- Confirm each serious finding yourself, in the product or in the code.
  Deduplicate by screen + element + problem before counting agreement.
- Join the lists: the inspector's says what is broken, the experts' say what
  is below standard, the critics' logs say what it costs.
- Put first what made somebody leave or escalate, then what several named.
- Drop a finding with a reason, never in silence.

When they contradict each other, decide by kind, and record it:

- **Hard constraints** — security, authorisation, data integrity, explicit
  business rules, accessibility requirements, audit — are not voted on. But
  an expert's say-so does not establish one: the constraint must be verified
  against the cited standard, a deterministic check, or reproduction in the
  product. Unverified, it is escalated as a concern, not treated as fact.
- **Taste and trade-offs** are voted on by the user critics with their
  declared weights. Experts advise; their dissent is recorded. A rare user
  who cannot complete the task at all vetoes "good enough" for that flow,
  whatever the weights say.
- **A tie** is not averaged into something neither side likes. Make it a
  choice (a theme, a setting) if the product serves both, prototype both
  variants if it is cheap, otherwise the owner decides and the dissent stays
  in the log.

Keep a **decision log** in the ledger: question, options, votes with weights,
who was against and why, what would change the decision. The next round reads
it before re-arguing.

Order: untrue or harmful to a user, then blocks the decision, then should fix,
then polish. What needs a decision about price, scope, law or another
platform's rules goes to the person, not into the code. Say whether the rule
itself was checked.

## 6. Fix, then bring the same critics back

Fix the serious ones, check that nothing else broke, and continue **the same
agents** where possible, so they remember. If they are gone, give the new ones
their old list and the decision log. Bring back those who said no and those
whose findings were fixed. Experts re-check only their fixed findings. The
inspector goes over what was changed.

A returning critic first goes through the old list (fixed, partly, not fixed,
with proof) and only then looks for new faults, at most 12. Without this order
each round is a fresh pile of remarks and nobody knows whether things improve.

Stop when every critic says yes and nothing is worse than polish, or when the
rounds run out. They can always find one more thing, so "nothing left to say"
is not a goal. If the third round still says no, look at the reasons together:
the same complaint coming back means that the idea is wrong, not its details.
Tell the person instead of starting a fourth round.

## 7. Report

Write in the person's language, at most 12 findings however many came in,
without names of files:

- the Product & People Brief, with its source tags and confidence;
- who the critics stand for and which sources that rests on, with links;
- each verdict in the brief's terms, with price or switching cost and named
  alternative where they apply, the moment that critic would have left or
  escalated, and what would change their mind;
- expert findings with the standard behind each;
- decisions taken by vote, with weights and recorded dissent;
- what several of them named, what was fixed, how many old findings are closed;
- what is left and why, including what you rejected;
- what nobody checked: real phones, real users, sizes and flows not visited.

If scripts are unavailable, return the text report and disclose the missing
HTML. Otherwise, for anything to be shown to others, also make the page. Fill
in a JSON file as described at the top of `scripts/report.mjs` and run
`node scripts/report.mjs result.json report.html`. It gives one self-contained
file. Leave out screenshots with real people's data.

For real feedback follow `references/calibration.md` and refresh the private
profile.
