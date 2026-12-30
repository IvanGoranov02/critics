# Changelog

## Unreleased

- Universal users, not only customers. Phase 0 profiling recons code, screens
  and documents and writes a Product & People Brief (actors, critical flows,
  verdict per actor, source tags, confidence) before casting.
- Experts as a separate class — designer, anti-boredom, layout/IA,
  accessibility, motion, content, domain, data and trust — picked from the
  brief, escalating fact, safety, law and accessibility concerns for verification, not an unrestricted veto. Anti-boredom and
  Designer moved from the cast into `references/experts.md`.
- Democratic decisions: trade-offs settled by weighted vote of the user
  critics, dissent recorded in a decision log; facts are not voted on.
- Casting matrix (role × frequency × stakes × expertise × exit); the twelve
  characters are seeds. Verdicts fit the product: buy, book, keep using,
  approve, escalate, go back to the spreadsheet.
- References load only when their phase needs them; one shared evidence pack.
- Internal-system eval fixture (employee leave and approvals, 14 planted
  permission, arithmetic and workflow faults) with a three-arm protocol.
- Add a four-screen rental benchmark, pre-review browser checks, device coverage, safe fixtures and feedback calibration.
- One method for Claude Code, Codex/GPT and browser assistants.
- Project findings carry stable IDs, evidence and decisions between sessions.
- All modes require a budget preflight. Limits are enforced where the host can
  meter and counted elsewhere: every reviewer gets a share
  (`references/shares.json`), counts its steps and captures, and the report
  says that the limits were not enforced. Unmetered hosts no longer stop at
  planning.
- Quick covers one feature of up to two flows: 35 steps and 6 captures
  per reviewer, 45 steps for the coordinator, ceiling 750,000 tokens.
  Raised after two runs on a multi-screen internal system; not yet
  validated. Waiting for a page is not a step; a failed call is. A critic
  writes down its verdict so far when its main task is done, at three
  quarters of its steps at the latest.
- The coordinator repeats the serious findings from the steps each reviewer
  writes; reviewers are no longer asked to repeat. In two trial runs a rule
  in the brief did not make them. Every finding now carries its
  steps to repeat.
- Safety mode 2: no Enter or Space in a form or dialog that holds a
  forbidden control; elsewhere Enter only in fields the coordinator named. A worker that touched a forbidden control stops and reports; the
  coordinator checks the data first; if something was written the run stops
  and the owner is told.
- Where the host keeps a record of calls, steps are counted from it, not
  from the reviewers' own counts, and the report names who went over.
- The inspector goes through its flow once within the first third of its
  steps (from one run where it did not).
- A list that cannot be opened by clicking is chosen with the host's tool at
  once; that does not lower a finding's level.
- Vote weights are given only where two or more critics judge the same
  flow.
  The preflight estimate fits the ceiling in every mode (test added).
- One flow per reviewer in quick, a reviewer × flow table in the preflight
  and the path to each screen in every brief.
- Safety mode 2 for a shared, signed-in test environment: own tab, allowed
  and forbidden controls by label, no storage reads, stop at sign-in.
- Report: built-in Bulgarian words (`lang: "bg"`), "walked away" only when
  patience reached zero, the worst moment of a critic who stayed, a level on
  every finding and what each worker used. The bundled example renders the
  same. Changed on purpose: a critic with `leftAt` and patience left now
  shows as stayed, and one with `left: 0` and no `leftAt` shows as walked
  away.
- "Reproduced" means done a second time, typing as a person does, or seen
  by two workers independently. New level "traced": seen once on a screen with the cause
  found in the code. A serious finding against a recorded decision gets its own group at
  the top of the report. New verdict `unfinished` for a critic stopped by
  its limit before it reached the decision.
- In safety mode 2 the deterministic pass is skipped and listed as
  unchecked; the coordinator writes the lists of controls before dispatch;
  reports are read only after the worker returns; an expert reads code only
  for the cause of what it saw.
- Six questions for every control that changes money or rights, for the Data
  and trust expert and the inspector.
- Briefs state the role of the session; roles nobody can sign in as are
  listed as unchecked.
- One folder per run with the briefs as sent, so a run can be compared with
  the next.
- Findings carry a level: reproduced, seen once, read in the code or
  intended. Reviewers type as a person does. New verifier brief. Recorded
  project decisions are searched before the report. Fixes are marked small
  or structural.
- Verdicts compare price and switching effort against an alternative. Existing report JSON remains readable.

## 1.0.0

- Twelve characters, six thinking dials, four forces, patience logs and a separate inspector.
- Quick, normal and full reviews, a single-file HTML report and a 14-fault evaluation.
