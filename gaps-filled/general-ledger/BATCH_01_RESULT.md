# Batch 01 - General Ledger gap fill (FSCRT_SS_GF_)

Date 26/11/2026, tester SS, test environment. Sitting 1.

## Time log
| Time | Step |
|---|---|
| 16:46 | my_gaps.csv (155 missing tasks) and MODULE_TRACKER.csv written |
| 16:46-16:48 | Sign-in (waiting time) |
| 16:48-16:51 | Shared helper scripts written (gaps-filled/common-features/scripts) |
| 16:51 | Read-only exports of 5 tasks (parallel) |
| 16:52-16:55 | First import attempts stopped before upload by two helper bugs (preflight exit code, JSON masking); fixed, nothing uploaded |
| 16:53-16:58 | Own live loads of 4 journal tasks (UCM upload; results read back 17:03) |
| 17:05-17:10 | After-exports, compares, REST read-back; 4 SKILL.md written |
| 17:10-17:13 | 4 fresh tests (F) in parallel; Intercompany transaction type own test |
| 17:13-17:18 | Wording fixes from tester reports; re-tests (R) and IT1F |
| 17:18-17:28 | Further fixes (name-check order, 15-char limit); re-tests 2R / ITR; STATUS, CHANGELOG, evidence |

## Tasks
| Task | Status | Working min | Waiting min | Test records (FSM ProcessId) |
|---|---|---:|---:|---|
| GL_MANAGE_JOURNAL_CATEGORIES | tested | 18 | 12 | FSCRT_SS_GF_JC1 (4489746), JC1F (4489802), JC1R (4489831) |
| GL_MANAGE_JOURNAL_SOURCES | tested | 18 | 12 | FSCRT_SS_GF_JS1 (4489745), JS1F (4489798), JS1R (4489838) |
| GL_MANAGE_AUTOMATIC_POSTING_CRITERIA_SETS | tested | 20 | 16 | FSCRT_SS_GF_AP1 (4489748), AP1F (4489795), AP1R (4489830), AP2R (4489863) |
| GL_MANAGE_JOURNAL_REVERSAL_CRITERIA_SETS | tested | 22 | 16 | FSCRT_SS_GF_RV1 (4489747), RV1F (4489799), RV1R (4489833), RV2R (4489862) |
| FUN_MANAGE_INTERCOMPANY_TRANSACTION_TYPES | tested | 20 | 14 | FSCRT_SS_GF_IT1 (4489804), IT1F refused (4489832, nothing created), ITR (4489864) |

Minutes are approximate (several tasks ran in parallel; split from the time log above).
GL_MANAGE_STATISTICAL_UNITS_OF_MEASURE was first planned for this batch; it moved to batch 02 (see there).

## Problems and findings
- FSCR's Data Loader must run task-routed: preflight, Task Hook preview, approval, archive check, then upload. Wrapped in
  `common-features/scripts/gf_import.py`; the upload answer gives a UCM content id (UCMFA...), which is what the status call takes.
- A new journal category makes Oracle add one default line for it to EVERY journal reversal criteria set (new rows; no existing
  row changes). Fresh tests running in parallel saw this as "added other".
- Intercompany TrxTypeCode allows at most 15 characters (JBO-27040 at 16). The skill had said 16 loaded: tester caught it.
- Testers' recurring notes: use python3; full read-back commands; never fixed row counts; hide user-name columns
  (inspect_export.py now hides them); the export prints the environment name in its file name.
- Test AutoPost sets, intercompany types are created disabled.

## What is left
150 missing tasks after batch 01 (see MODULE_TRACKER.csv).
