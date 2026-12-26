# Compare predictions with consenting customer feedback

Before collecting feedback freeze the dated prediction IDs and flow in the
private project profile. With permission, append one redacted JSON object per
distinct observation to `.critics/calibration.jsonl`. Never store identifiers,
direct quotes or contact details. Use a random session code unrelated to the
customer. Omit even paraphrases that could identify someone.

```json
{"session":"s8","date":"2026-12-20","flow":"booking","prediction":"C-0001","outcome":"predicted","observation":"Abandoned at the fee"}
{"session":"s8","date":"2026-12-20","flow":"booking","prediction":null,"outcome":"missed","observation":"Needed an invoice"}
{"session":"s8","date":"2026-12-20","flow":"booking","prediction":"C-0003","outcome":"invented","observation":"Explicitly preferred the long form"}
```

Predicted means observed as forecast. Missed means observed without a matching
prediction. Invented requires direct contradictory evidence for this session.
Silence is unknown and excluded. Record conflicting experiences separately.
After each session refresh a dated section in the project profile with counts
per flow, distinct sessions, repeated misses, contradictions and proposed dial
changes. Use `python3 scripts/calibrate.py .critics/calibration.jsonl` or group
by hand. Never turn these observations into population estimates.
