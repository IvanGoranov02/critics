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
- **Domain expert.** Only when the product carries professional or regulated
  weight (insurance, finance, health, logistics): correct terms, required
  disclosures, audit trail, who may see what, what must never be editable
  after the fact. States the rule it relies on; if the rule was not checked,
  says so.
- **Data and trust.** Numbers that add up, history that can be traced,
  exports that match the screen, rounding and dates, permissions that match
  the brief's actors, destructive actions that ask and can be undone.
  Wherever a control changes money or rights, the screen must answer six
  questions before the user confirms: what changes, for whom, what stays the same, whether it can be undone, where it is recorded (who, when, from what to what, why) and who may see it.
  Each missing answer is a finding.

## Choosing

| Brief says | Experts |
|---|---|
| Public site, landing, studio | Designer, Anti-boredom |
| Shop, booking | Designer, Content |
| Internal system, CRM, admin | Layout/IA, Data and trust |
| Finance, insurance, health | Domain, Data and trust |
| Public service | Accessibility, Content |
| Anything with heavy animation | Motion, Designer |
| Redesign of something in use | Designer, Layout/IA |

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
