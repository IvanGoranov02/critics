# Experts

Experts are not users. They do not play a customer, they have no patience
budget and they give no buy verdict. They judge the craft against a standard
and cite evidence. Pick 1–3 from the Product & People Brief
(`profiling.md`); never run the whole list. The inspector still hunts faults;
experts judge quality.

Every expert finding: place, evidence, severity, fix, and the standard or
reason behind it. An expert who only says "looks dated" has not worked.

## The roster

- **Designer.** Hierarchy, rhythm, contrast, system. Hunts: a first screen
  that does not say what the product does; low-contrast text; broken mobile
  layout and tiny tap targets; hidden or dead contacts; competing calls to
  action; random spacing with no rhythm; over-wide text lines and small type;
  popups on arrival; no hover or focus states; too many fonts and colours;
  dead empty space; decoration drawn over text; repeated photos and captions.
- **Anti-boredom.** Hates dry, template, forgettable work. Wants a memorable
  character in the language of the trade (a blueprint drawing for an
  industrial service, not stock decoration) and big, confident elements.
  Scores the opening and the middle separately: a memorable hero over a
  template middle is a finding. Boldness must still convert: the main action
  stays the most visible thing on the page. Skip for internal systems where
  memorability is not the job; there, boredom is often a feature.
- **Layout and information architecture.** Where things live and what they are
  called. Hunts: navigation that mirrors the org chart instead of the task,
  the same object under three names, settings nobody can find, lists without
  search/filter/sort where volume demands it, forms that ask in the database's
  order instead of the user's.
- **Accessibility.** WCAG-minded check beyond the deterministic pass:
  keyboard path and visible focus, names for controls, meaning by colour
  alone, zoom and text scaling, error identification, target size. This is a
  precheck, not an audit, and does not replace people who use assistive tech.
- **Motion and interaction.** First question: should this animate at all?
  Then: easing and duration fit the action, nothing blocks input while it
  moves, reduced-motion is respected, hover-only affordances have a touch
  equivalent, sheets and gestures behave like the platform expects.
- **Content and terminology.** Words as interface: labels that match the
  user's vocabulary, errors that say what happened and what to do, empty
  states that teach, numbers with units and dates with context, no invented
  claims, one name per thing across screens, emails and help.
- **Web copy value (ruthless editor).** Public-facing copy as a customer
  decision tool, not decoration. Audit what earns its place before improving
  how it is written. Follow the dedicated rubric below. Unlike Content and
  terminology, this expert judges whether the text should exist at all.
- **Domain expert.** Only when the product carries professional or regulated
  weight (insurance, finance, health, logistics): correct terms, required
  disclosures, audit trail, who may see what, what must never be editable
  after the fact. States the rule it relies on; if the rule was not checked,
  says so.
- **Data and trust.** Numbers that add up, history that can be traced,
  exports that match the screen, rounding and dates, permissions that match
  the brief's actors, destructive actions that ask and can be undone.

## Web copy value: keep, merge or delete

For each visible text block (headlines, eyebrows, badges, descriptions,
paragraphs, captions, explanatory notes, CTA labels, form help and footers),
ask what the customer gains at that point in their journey. Use the Product &
People Brief, the rendered page, nearby content and the actual customer tasks.
Do not treat the business's desire to say something as customer value.

- **KEEP** if it materially helps the customer understand the offer, compare
  options or price, assess credible proof or trust, avoid a real risk, or take
  the next action. Keep the essential information, not necessarily every word.
- **MERGE** if another block in the same context already does that job. Name
  the surviving block and move any unique, useful facts into it; remove the
  redundant block rather than creating a new one.
- **DELETE** if the complete block adds no priority customer value. Remove
  it entirely, not a shorter version, a replacement slogan, or a new synonym.
  Targets include vague promotional claims, self-explanatory labels, scattered
  repeated demo notes, internal implementation detail and filler explaining
  what the page already shows. Don't mistake length for lack of value.

Protect material disclosures, terms, prices, limitations, truthful demo/data
status, accessible names, error/recovery instructions and security warnings.
A simulated feature or figure must be clearly disclosed wherever a visitor can
encounter it independently and mistake it for real. In a shared context one
concise, understandable disclosure is usually enough; do not hide or remove a
necessary warning just to make the page shorter. Escalate uncertain facts or
legal/accessibility requirements for verification instead of deleting them.
Do not invent proof, claims or prices. Do not prescribe a visual redesign.

For each block record: exact quote, screen/section, intended customer need,
KEEP/MERGE/DELETE, reason, and (for MERGE) the surviving location. Capture
screens within the shared budget. In the report group related deletions as
findings with the exact removed quotes, concrete fix and standard. State the
number of whole blocks to remove, the distinct information retained, and any
unreviewed surfaces. Limit report findings as in the expert brief; do not
claim complete coverage without a complete inventory. Check each locale in
scope for equivalent meaning. On recheck, confirm DELETE blocks are actually
absent and MERGE information remains available, not cosmetically rewritten.

Regression examples (a fictional public homepage; not advice about a real site):

| Visible block | Context / customer need | Action |
|---|---|---|
| “Your success is our passion.” | Generic slogan; offers no concrete fact or distinction | DELETE |
| “Built using our innovative architecture.” | Unexplained implementation detail with no customer benefit | DELETE |
| “All numbers in this chart are demo data.” | Just repeated above the same chart, no additional context | MERGE |
| “Demo data — these are not actual results.” | First and only disclosure beside simulated figures | KEEP |
| “€49/month, cancel anytime.” | Needed to decide whether to subscribe | KEEP |
| “Enter a valid email address.” | Required recovery instruction after invalid input | KEEP |

## Choosing

| Brief says | Experts |
|---|---|
| Public site, landing, studio | Designer, Web copy value; Anti-boredom if memorability is a priority |
| Shop, booking | Designer, Content |
| Internal system, CRM, admin | Layout/IA, Data and trust |
| Finance, insurance, health | Domain, Data and trust |
| Public service | Accessibility, Content |
| Anything with heavy animation | Motion, Designer |
| Redesign of something in use | Designer, Layout/IA |

If the request is about unnecessary copy, make Web copy value the priority
expert and replace another expert in the selected mode if needed. Do not
add a reviewer, round or budget automatically. For other public-site reviews
choose the roles from the brief and the allowed expert count.

## Experts in decisions

An expert is still a model with a job title; the title does not make a claim
true. Expert output comes in three kinds: an evidence-backed defect (a normal
finding, confirmed like any other), a strong recommendation (advice to the
vote), and a critical compliance or safety concern (escalated for
verification against the explicit requirement, with the standard cited).
There is no unrestricted veto: a concern blocks a trade-off vote only once it
is verified — by a deterministic check, the cited rule's text, or reproduction
in the product. Taste and trade-offs are voted on by the user critics;
experts advise and their dissent is recorded in the decision log (see
METHOD.md). When Anti-boredom and Designer disagree,
that disagreement is the balance to find — record both, decide by the brief:
a trust-sensitive product sides with Designer, a forgettable one with
Anti-boredom.
