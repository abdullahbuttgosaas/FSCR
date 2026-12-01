# Batch 01 result: Receivables gap fill (sitting 1, initials AM, prefix FSCRT_AM_GF_)

| Start | Finish | Working minutes | Waiting minutes |
|---|---|---:|---:|
| 30/11/2026 16:35 | 30/11/2026 16:58 | 74 | 27 |

Before the batch: sign-in (16:25 to 16:28, waiting) and a read-only survey export of all 66 route-only tasks (about 6
minutes, waiting) used to sort the tasks by ease (`my_gaps.csv`).

| # | Task | Status | Working min | Waiting min | Test records | Own import ProcessId | Fresh test ProcessId(s) |
|---:|---|---|---:|---:|---|---|---|
| 1 | AR_MANAGE_STATEMENT_CYCLES | tested | 26 | 9 | FSCRT_AM_GF_SC1, _SCR, _S2R, _S3R | 100004743474598 | 100004743474614 (FAIL, name too long), 100004744444277, 100004743489758, 100004743468872 |
| 2 | AR_MANAGE_REVENUE_CONTINGENCIES | tested | 13 | 4 | FSCRT_AM_GF_RC1, _RCF | 100004744444391 | 100004743474929 |
| 3 | IEX_MANAGE_AGING_METHODS | tested | 11 | 4 | FSCRT_AM_GF_AM1, _AMF | 100004743474941 | 100004743491112 |
| 4 | AR_MANAGE_INTEREST_TIERS | tested | 9 | 4 | FSCRT_AM_GF_IT1, _ITF | 100004743474965 | 100004744444673 |
| 5 | AR_MANAGE_AUTOINVOICE_LINE_ORDERING_RULES | tested | 15 | 6 | FSCRT_AM_GF_LO1, _LOF, _LOR | 100004743468996 | 100004744444619, 100004743490212 |

Every own test and every passing fresh test was read back by a second task export compared with the first: only
FSCRT_AM_GF_ rows added, 0 rows removed or changed. None of these objects has a public REST resource (checked against
Oracle's 26D Financials REST endpoint list), so the export is the read-back.

## Problems and findings
- Statement cycle Name is limited to 15 characters: the first fresh test (16 characters) was refused with "exceeds the
  maximum length allowed"; nothing was created. The skills now pass `--max-len` and name the limit.
- `compare_fsm_exports.py` printed success when 0 rows were added; it now fails in that case.
- FSM process logs carry the submitter's user name: new `log_summary.py` prints only row counts, totals and errors.
- Aging Methods and Interest Tiers export the same package (IEX_AGING_BUCKET*), told apart by AgingType; their fresh
  tests ran one after the other.
- Two wording errors in the line ordering skill (audit columns, ATTRIBUTE list) were fixed and retested.
- All loads went through FSCR's task-level CSV import (`shared/setup-import/task-level-import`) with blank audit
  columns; no JBO error was met, so `--fill-audit` was not needed.

## What is left
69 of 74 missing tasks. Next: batch 02 (Revenue Scheduling Rules, AutoCash Rule Sets, AutoMatch Rule Sets,
Application Rule Sets, Balance Forward Billing Cycles).
