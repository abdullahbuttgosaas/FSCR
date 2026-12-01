# Batch 02 result: Receivables gap fill (sitting 1, initials AM, prefix FSCRT_AM_GF_)

| Start | Finish | Working minutes | Waiting minutes |
|---|---|---:|---:|
| 30/11/2026 16:58 | 30/11/2026 17:08 | 45 | 20 |

(Own live tests ran in parallel because each task has its own FSM package; the five fresh tests also ran in parallel.)

| # | Task | Status | Working min | Waiting min | Test records | Own import ProcessId | Fresh test ProcessId |
|---:|---|---|---:|---:|---|---|---|
| 1 | AR_MANAGE_REVENUE_SCHEDULING_RULES | tested | 9 | 4 | FSCRT_AM_GF_RS1, _RSF | 100004744444688 | 100004744444881 |
| 2 | AR_MANAGE_AUTOCASH_RULE_SETS | tested | 9 | 4 | FSCRT_AM_GF_AC1, _ACF | 100004743491133 | 100004744454084 |
| 3 | AR_MANAGE_AUTOMATCH_RULE_SETS | tested | 9 | 4 | FSCRT_AM_GF_MR1, _MRF | 100004743492072 | 100004743492123 |
| 4 | AR_MANAGE_APPLICATION_RULE_SETS | tested | 9 | 4 | FSCRT_AM_GF_AR1, _ARF | 100004743490229 | 100004743492135 |
| 5 | ORA_IEX_MANAGE_COLLECTIONS_STRATEGY_TASKS | tested | 9 | 4 | FSCRT_AM_GF_ST1, _STF | 100004744444731 | 100004743491199 |

Every own test and fresh test: import log 1 row processed (top object), 0 failed; after-export compare: only
FSCRT_AM_GF_ rows added (including child rows: 2 schedule rows, 4 rules + 4 details), 0 removed or changed. None of
these objects has a public create REST resource; the export is the read-back.

## Problems and findings
- No failures. All five loaded on the first try with blank audit columns.
- Revenue scheduling rules: ModuleId, CalendarId and Frequency were left empty (internal values on seeded rows); the
  rule still loaded and read back.
- AutoMatch test records are inactive (ActiveFlag N) so no lockbox or receipt process uses them.
- Balance Forward Billing Cycles was planned for this batch but moved to a later sitting: only one seeded EVENT cycle
  exists to copy codes from, while Collections Strategy Tasks had 12 seeded rows (easier first).
- Tester suggestions (not errors) are listed in each CHANGELOG.

## What is left
64 of 74 missing tasks (all open, with a reason and next step in my_gaps.csv). Sitting limit (10 tasks) reached.
