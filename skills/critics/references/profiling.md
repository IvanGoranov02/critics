# Profiling: what is this product, and who is in it?

Phase 0. Run it before casting anyone. A panel of invented customers is the
wrong panel for an internal system: employees do not buy, and often cannot
leave. They escalate, work around, or make mistakes. First find out which
world the product lives in.

## Recon

Look at the product itself, cheapest evidence first. Stop when the brief below
can be written; this phase should cost a small fraction of the run.

1. **Documents**: README, product docs, help pages, pricing, terms. Who is
   addressed, in what words?
2. **Screens**: routes and navigation, empty and filled states. What are the
   main objects (orders, claims, shifts, invoices) and the main verbs
   (book, approve, assign, export)?
3. **Code**: roles and permissions, data model, who can see and change what,
   audit/history tables, notification flows. Roles in code are the strongest
   evidence of who the users are.
4. **Copy**: error messages, empty states, emails. They reveal who is blamed,
   who is waited on, and what a mistake costs.

Do not start servers, run migrations or touch real data for recon. Read only.

## Classify

- **Kind**: public site / shop / booking / customer portal / internal system /
  professional tool / developer tool / deck or offer.
- **Actors**: who pays, who uses it daily, who uses it rarely, who approves,
  who audits, who supports, who is outside (customer of the customer).
  Name every actor the evidence shows; mark the rest as assumed.
- **Critical flows**: the 3–5 flows where failure hurts, and what failure
  costs: money, law, time, trust, a missed shift, a lost claim.
- **Verdict type** per actor: buy / book / write to them / keep using without
  a workaround / approve / escalate / go back to the spreadsheet.

## Product & People Brief

Write it before casting, at most 30 sentences, aim for 8–12. Every claim
carries a source tag: `[code]`, `[screen]`, `[doc]`, `[assumption]` and, for
anything the cast depends on, its exact location (file, route, document
section). The brief is a set of hypotheses, not product truth: mark
contradictions between sources instead of resolving them silently, and write
"unknown who does this" where the evidence does not say. End with a
confidence line. If most of the brief is assumption, say so in the report and
mark the cast as hypotheses. Verify critical flows in the browser during the
run; static recon alone does not establish how the product behaves.

Template:

```
Product: [kind]. [What it does, for whom.] [source]
Actors: [payer], [daily user], [rare user], [approver/auditor/support]. [source]
Main user: [role, frequency, device, skill, what they used before]. [source]
Second user: [role and how their needs oppose the main user's]. [source]
Critical flows: [flow — cost of failure]. [source]
Verdict: [actor] decides [buy/approve/keep using/escalate]; leaving means [what].
Confidence: [high/medium/low], because [what was not seen].
```

Example, internal leave system:

```
Product: internal system for supermarket staff and shift managers [code: roles
employee/manager]. Actors: employees request leave, managers approve, HR audits
[screen]. Main user: employee, 2–3 visits a year from a phone, remembers
nothing between visits [assumption]. Second user: manager approving ~20
requests a week in bulk [screen]. Critical flows: request leave (a mistake
costs a missed holiday), approve (a mistake leaves a shift unstaffed).
Verdict: employee keeps using it or goes back to paper; manager approves or
escalates. Confidence: medium — no real usage data seen.
```

## Cache

If the project keeps a `.critics/profile.md`, reuse it and refresh only what
changed (new roles, new screens) or is older than a year. Write the brief
there after the run when the owner agrees. The profile keeps critics from
being stereotypes; it does not turn them into real users.
