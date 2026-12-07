# CHANGELOG: Manage Receivables Profile Options (GoSaaS gap fill)

## 1.0.1 (2026-12-07, AB)
- After the fresh test F: the export lists 2 module ids for application 222, not one; the skill now names which to use (the one of AR_USE_INV_ACCT_FOR_CM_FLAG) and prints it. Re-test R passed. Notes: before counts grow with earlier tests.

## 1.0.0 (2026-12-07, AB, batch 12)
- New helper scripts/profile_option_rows.py (1 option, levels PRODUCT off / SITE on / USER off, no value).
- Own test GAPFILL_AB_AR12_PO1: 4 rows 0 failed; REST 1 row; export: option +1, levels +3, values +0, only prefix rows added.
- Fresh test F GAPFILL_AB_AR12_PO4F: PASS. Re-test R GAPFILL_AB_AR12_PO7R: PASS.
