---
name: manage-disbursement-system-options
task_code: IBY_MANAGE_DISBURSEMENT_SYSTEM_OPTIONS
task_name: Manage Disbursement System Options
module: Payables
route: FSM setup CSV export/import (task level), IBY_INTERNAL_PAYER.csv (update of the existing options row); no REST resource
---

# Manage Disbursement System Options (CSV)

## What it is and when to use

Changes Oracle Payments disbursement system options (business object "Internal Payer"; screen "Manage
Disbursement System Options"): payment method defaulting basis, document and payment rejection levels,
review of proposed payments, payee bank account override, exclusive payments, saving payment files in the
database, PPR status report format and submission, payment approval, separate remittance advice e-mail.

There is ONE options row for the enterprise (`BuName` empty), and optionally one per business unit
(VERIFIED here: only the enterprise row exists). The import UPDATES the row whose key matches (an
unchanged round trip gave added 0, changed 0, VERIFIED); it does not create a second enterprise row.

Because every payment of the enterprise uses this row, a TEST on a shared environment must be a
test-and-restore: export, change one value, read it back, set the old value back at once, export again and
prove the row equals the first export. For a real configuration, do steps 1-4 only, with the values you need.

## Placeholders

| Placeholder | Meaning |
| --- | --- |
| `<FSCR_ROOT>` | FSCR repository root (run every command from there) |
| `<RUN>` | a run folder OUTSIDE the repository and outside any git repo |
| `<COLUMN>` | the option to change (test: `SavePaymentFileInDb`, a Y/N flag that only matters while payment files are created) |
| `<NEW_VALUE>` / `<OLD_VALUE>` | the new value; the value in the export (read it, never assume it) |
| `<GF_SCRIPTS>` | `gaps-filled/payables/scripts` inside the pack (helper scripts, standard library only) |
| `<YOUR_TEST_PREFIX>` | your test prefix; the row has no name, so the builder's prefix check is switched off for it with `--prefix-exempt` |

Create `<RUN>` first (`mkdir -p <RUN>`). Do not share it: the raw export CSVs and logs in it hold user names.

## Sign-in

Use FSCR's `core/auth/fusion-oauth-authentication` (`fusion_login.py`, token cache `auto`). A sign-in lasts
about one hour. If you are not allowed to sign in yourself, stop and report on HTTP 401/403; otherwise
sign in again and continue. Never print tokens, server addresses or user names. Check that the sign-in has at
least 15 minutes left before step 4 (the restore must not be stopped by an expired sign-in).

## Prerequisites

1. Signed in. No other record is needed.
2. Columns of `IBY_INTERNAL_PAYER.csv` (VERIFIED): BuName, PaymentMethodAtPayeeFlag,
   DocumentRejectionLevelCode, PaymentRejectionLevelCode, RequirePropPmtsReviewFlag,
   AllowExtAcctOverrideFlag, ExclusivePaymentFlag, SavePaymentFileInDb, OrgType, BankChargeBearer,
   PprReportFormat, AutomaticPprReportSubmit, BusinessUnitId1, ModuleId, ModuleKey, PaymentsApprovalFlag,
   SraEmailSubject, SraSendFrom, plus who/date columns.

## Steps

1. Export (read only) and note the old value:
   ```bash
   python3 <GF_SCRIPTS>/gf_export.py --task-code IBY_MANAGE_DISBURSEMENT_SYSTEM_OPTIONS --run <RUN> --label before
   python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip --file IBY_INTERNAL_PAYER.csv --cols BuName,<COLUMN> --rows 5
   ```
   "status (unknown)" is normal. Use the row with `BuName` empty (enterprise) unless you mean a BU row.
2. Build three packages from that row with a small script: read the row from `<RUN>/before.zip`, keep its
   NON-EMPTY values except the who/date columns (CreatedBy, CreationDate, LastUpdatedBy, LastUpdateDate,
   LastUpdateLogin), and write three rows files:
   `rows_rt.json` (unchanged), `rows_chg.json` (`<COLUMN>` = `<NEW_VALUE>`), `rows_rst.json`
   (`<COLUMN>` = `<OLD_VALUE>`), each `{"IBY_INTERNAL_PAYER.csv": [ {row} ]}`. Then for each:
   ```bash
   python3 <GF_SCRIPTS>/build_fsm_package.py --export <RUN>/before.zip --rows <RUN>/rows_rt.json \
     --prefix <YOUR_TEST_PREFIX> --prefix-exempt IBY_INTERNAL_PAYER.csv --out <RUN>/load_rt.zip
   ```
   (same for `chg` and `rst`). Only the old value is restored, so pick a column whose old value is NOT empty
   (an empty cell may not clear a value; GUESS).
3. Round trip (proves the import updates this row and creates nothing):
   ```bash
   python3 <GF_SCRIPTS>/gf_import.py --task-code IBY_MANAGE_DISBURSEMENT_SYSTEM_OPTIONS --zip <RUN>/load_rt.zip --run <RUN> --label imp_rt
   python3 <GF_SCRIPTS>/gf_export.py --task-code IBY_MANAGE_DISBURSEMENT_SYSTEM_OPTIONS --run <RUN> --label after_rt
   python3 <GF_SCRIPTS>/compare_fsm_exports.py --before <RUN>/before.zip --after <RUN>/after_rt.zip --prefix <YOUR_TEST_PREFIX>
   ```
   Pass: log "InternalPayer ... 1 rows were processed. 0 rows of them failed"; compare "added 0,
   removed/changed 0" and `RESULT: NO ROWS ADDED` (exit code 1 is expected here: nothing was added).
   If anything is added or changed, STOP: do not go on.
4. Change, read back, and RESTORE AT ONCE (run these together, without a pause):
   ```bash
   python3 <GF_SCRIPTS>/gf_import.py --task-code IBY_MANAGE_DISBURSEMENT_SYSTEM_OPTIONS --zip <RUN>/load_chg.zip --run <RUN> --label imp_chg
   python3 <GF_SCRIPTS>/gf_export.py --task-code IBY_MANAGE_DISBURSEMENT_SYSTEM_OPTIONS --run <RUN> --label after_chg
   python3 <GF_SCRIPTS>/inspect_export.py <RUN>/after_chg.zip --file IBY_INTERNAL_PAYER.csv --cols BuName,<COLUMN> --rows 5
   python3 <GF_SCRIPTS>/gf_import.py --task-code IBY_MANAGE_DISBURSEMENT_SYSTEM_OPTIONS --zip <RUN>/load_rst.zip --run <RUN> --label imp_rst
   ```
   Pass: after_chg shows `<NEW_VALUE>`. If the change import fails or its connection drops, still run the
   restore import (it is the old value; sending it is always safe).
5. Prove the restore:
   ```bash
   python3 <GF_SCRIPTS>/gf_export.py --task-code IBY_MANAGE_DISBURSEMENT_SYSTEM_OPTIONS --run <RUN> --label after_rst
   python3 <GF_SCRIPTS>/compare_fsm_exports.py --before <RUN>/before.zip --after <RUN>/after_rst.zip --prefix <YOUR_TEST_PREFIX>
   ```
   Pass: `<COLUMN>` = `<OLD_VALUE>` again and "added 0, removed/changed 0" (`RESULT: NO ROWS ADDED`): the
   row equals the first export (who/date columns ignored).

Keep every ProcessId (gf_import prints it and saves `<label>_processid.txt`).

## Rules and limits

- Never send a value you did not read from the export, except the one `<COLUMN>` you change.
- The window between change and restore was about 1 minute live; keep it short (the options apply to every
  payment process request of the enterprise).
- A new BU-level row would be a new record that changes that BU's payments and cannot be removed by import:
  not tested (GUESS: `BuName` = the BU, `OrgType` filled).
- No REST resource found for these options; the export is the read-back.

## Worked example (VERIFIED, 2026-12-07)

- Export before: 1 row (enterprise), `SavePaymentFileInDb` = N.
- Round trip ProcessId 100004743597814: 1 processed, 0 failed; compare added 0, changed 0.
- Change to Y: ProcessId 100004744567262; export shows Y.
- Restore to N: ProcessId 100004743597838; export shows N; compare with the first export: added 0,
  removed/changed 0. Changed window about 1 minute.
