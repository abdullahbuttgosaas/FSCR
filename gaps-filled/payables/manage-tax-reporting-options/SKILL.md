---
name: manage-tax-reporting-options
task_code: AP_MANAGE_TAX_REPORTING_AND_WITHHOLDING_TAX_OPTIONS
task_name: Manage Tax Reporting and Withholding Tax Options
module: Payables
route: FSM setup CSV export/import (task level), AP_SYSTEM_PARAMETER.csv (update of a BU's Payables options row) + ZX_CONFIGURATION_OWNER_TAX_OPTIONS.csv; no REST resource
---

# Manage Tax Reporting and Withholding Tax Options (CSV)

## What it is and when to use

Changes a business unit's Payables tax reporting and withholding tax options through the FSM setup CSV
import of task `AP_MANAGE_TAX_REPORTING_AND_WITHHOLDING_TAX_OPTIONS`:

- `AP_SYSTEM_PARAMETER.csv` (business object "Payables System Option", one row per BU, key `BuName`,
  124 columns, VERIFIED): the tax reporting options `CombinedFilingFlag` (use combined filing program),
  `IncomeTaxRegionFlag` (use supplier tax region), `IncomeTaxRegion`, `Enable1099OnAwtFlag`, and the
  withholding options `AllowAwtFlag`, `AllowAwtOverride`, `CreateAwtDistsType`, `CreateAwtInvoicesType`,
  `AwtIncludeDiscountAmt`, `AwtIncludeTaxAmt`, `AwtName` - plus every other Payables option of the BU.
- `ZX_CONFIGURATION_OWNER_TAX_OPTIONS.csv`: configuration owner tax options per party and event class
  (`IndirectTaxOrWhtFlag` I or W). Not loaded in this skill.

The BU row exists already (it is created with the BU's Payables setup), so the import UPDATES it (an
unchanged round trip gave added 0, changed 0, VERIFIED). Every invoice and payment of that BU uses the row, so
a TEST on a shared environment is a test-and-restore: change, read back, set the old values back at once,
and prove the row equals the first export. For a real configuration, do steps 1-4 with the values you need.

## Placeholders

| Placeholder | Meaning |
| --- | --- |
| `<FSCR_ROOT>` | FSCR repository root (run every command from there) |
| `<RUN>` | a run folder OUTSIDE the repository and outside any git repo |
| `<BU_NAME>` | the business unit (exactly as in the export's `BuName`) |
| `<GF_SCRIPTS>` | `gaps-filled/payables/scripts` inside the pack (helper scripts, standard library only) |
| `<YOUR_TEST_PREFIX>` | your test prefix; the row has no name, so the prefix check is switched off for it with `--prefix-exempt` |

Create `<RUN>` first (`mkdir -p <RUN>`). Do not share it: the raw export CSVs and logs in it hold user names.

## Sign-in

Use FSCR's `core/auth/fusion-oauth-authentication` (`fusion_login.py`, token cache `auto`). A sign-in lasts
about one hour. If you are not allowed to sign in yourself, stop and report on HTTP 401/403; otherwise
sign in again and continue. Never print tokens, server addresses or user names. Start step 4 only with at
least 15 minutes of sign-in left, so the restore is not stopped by an expired sign-in.

## Prerequisites

1. Signed in. A BU with Payables options (a row in the export).
2. Paired options (VERIFIED by Oracle's refusals):
   - `CombinedFilingFlag` = Y alone is refused: `AP_DEPENDENT_MANDATORY_PTO` "You must enter a value for
     Income Tax Region if you select the Use combined filing program option but not the Use supplier tax
     region option".
   - `IncomeTaxRegionFlag` = Y alone is refused: `AP_DEPENDENT_DISABLE_TAX` "When the Use combined filing
     program option isn't selected, the Use supplier tax region option and Income Tax Region field must not
     be selected or have values".
   - Both Y together was accepted on a BU with complete reference data (VERIFIED). A refused row changes
     nothing (export compare 0).
3. The BU's own data must pass Oracle's full validation, which runs only when a value really changes (an
   unchanged round trip skips it). VERIFIED refusal on another BU: `AP_PMT_TERM_SETUP_INCOMPLETE` "The set
   assignment for payment term Immediate isn't complete for this business unit" (its TermName /
   EmployeeTermName / PrepaymentTermName point to a term whose set assignment is incomplete for that BU).
   Choose a BU that Payables really uses (invoices are entered in it); if the change is refused this way,
   the BU's data is incomplete: restore, prove (step 5) and use another BU.

## Steps

1. Export (read only) and read the old values:
   ```bash
   python3 <GF_SCRIPTS>/gf_export.py --task-code AP_MANAGE_TAX_REPORTING_AND_WITHHOLDING_TAX_OPTIONS --run <RUN> --label before
   python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip --file AP_SYSTEM_PARAMETER.csv --grep "<BU_NAME>" --cols BuName,CombinedFilingFlag,IncomeTaxRegionFlag,IncomeTaxRegion
   ```
   "status (unknown)" is normal. The test below needs both flags `N` and `IncomeTaxRegion` empty.
2. Build the three rows files and packages (round trip, change, restore) with the helper. It reads the row
   from the export, keeps its non-empty values except who/date columns, and restores the values it read:
   ```bash
   python3 <GF_SCRIPTS>/test_restore_rows.py --export <RUN>/before.zip --file AP_SYSTEM_PARAMETER.csv \
     --match "BuName=<BU_NAME>" --column CombinedFilingFlag --new Y --also IncomeTaxRegionFlag=Y --out-prefix <RUN>/rows
   for l in rt chg rst; do
     python3 <GF_SCRIPTS>/build_fsm_package.py --export <RUN>/before.zip --rows <RUN>/rows_$l.json \
       --prefix <YOUR_TEST_PREFIX> --prefix-exempt AP_SYSTEM_PARAMETER.csv --out <RUN>/load_$l.zip
   done
   ```
3. Round trip (proves the import updates this row in place and creates nothing; it does NOT prove the
   change will be accepted, see prerequisite 3):
   ```bash
   python3 <GF_SCRIPTS>/gf_import.py --task-code AP_MANAGE_TAX_REPORTING_AND_WITHHOLDING_TAX_OPTIONS --zip <RUN>/load_rt.zip --run <RUN> --label imp_rt
   python3 <GF_SCRIPTS>/gf_export.py --task-code AP_MANAGE_TAX_REPORTING_AND_WITHHOLDING_TAX_OPTIONS --run <RUN> --label after_rt
   python3 <GF_SCRIPTS>/compare_fsm_exports.py --before <RUN>/before.zip --after <RUN>/after_rt.zip --prefix <YOUR_TEST_PREFIX>
   ```
   Pass: log "SystemOption ... 1 rows were processed. 0 rows of them failed"; compare "added 0,
   removed/changed 0" in both CSVs and `RESULT: NO ROWS ADDED` (exit code 1 is expected: nothing added).
   If anything is added or changed, STOP.
4. Change, read back, and RESTORE AT ONCE (run together, without a pause):
   ```bash
   python3 <GF_SCRIPTS>/gf_import.py --task-code AP_MANAGE_TAX_REPORTING_AND_WITHHOLDING_TAX_OPTIONS --zip <RUN>/load_chg.zip --run <RUN> --label imp_chg
   python3 <GF_SCRIPTS>/gf_export.py --task-code AP_MANAGE_TAX_REPORTING_AND_WITHHOLDING_TAX_OPTIONS --run <RUN> --label after_chg
   python3 <GF_SCRIPTS>/inspect_export.py <RUN>/after_chg.zip --file AP_SYSTEM_PARAMETER.csv --grep "<BU_NAME>" --cols BuName,CombinedFilingFlag,IncomeTaxRegionFlag
   python3 <GF_SCRIPTS>/gf_import.py --task-code AP_MANAGE_TAX_REPORTING_AND_WITHHOLDING_TAX_OPTIONS --zip <RUN>/load_rst.zip --run <RUN> --label imp_rst
   ```
   Pass: after_chg shows both flags `Y`. If the change import is REFUSED, fails or its connection drops,
   still run the restore import (it holds the old values; sending it is always safe) and still do step 5;
   then the test result is FAIL for that BU (read the refusal; see prerequisite 3).
5. Prove the restore:
   ```bash
   python3 <GF_SCRIPTS>/gf_export.py --task-code AP_MANAGE_TAX_REPORTING_AND_WITHHOLDING_TAX_OPTIONS --run <RUN> --label after_rst
   python3 <GF_SCRIPTS>/inspect_export.py <RUN>/after_rst.zip --file AP_SYSTEM_PARAMETER.csv --grep "<BU_NAME>" --cols BuName,CombinedFilingFlag,IncomeTaxRegionFlag
   python3 <GF_SCRIPTS>/compare_fsm_exports.py --before <RUN>/before.zip --after <RUN>/after_rst.zip --prefix <YOUR_TEST_PREFIX>
   ```
   Pass: both flags `N` again and "added 0, removed/changed 0" in both CSVs (`RESULT: NO ROWS ADDED`,
   exit code 1 expected): the row equals the first export (who/date columns ignored).

Keep every ProcessId (gf_import prints it and saves `<label>_processid.txt`).

## Rules and limits

- Never send a value you did not read from the export, except the columns you change.
- Change options in their valid pairs (prerequisite 2); a refused row changes nothing, but check with an
  export before the next try.
- The window between change and restore is 2-3 minutes (each import or export takes about 40-60 s).
- Withholding options (`AllowAwtFlag` etc.) and configuration owner tax options were not changed live (GUESS:
  same test-and-restore pattern with `--column`/`--also`).

## Worked example (VERIFIED, 2026-12-07)

- Export before: 21 BU rows, 7 configuration owner rows (at that time); the BU's both flags N.
- Round trip ProcessId 100004744567388: 1 processed, 0 failed; compare 0 / 0.
- Try 1 CombinedFilingFlag alone: ProcessId 100004743598067, refused (AP_DEPENDENT_MANDATORY_PTO); restore
  sent anyway ProcessId 100004744567476; compare 0.
- Try 2 IncomeTaxRegionFlag alone: ProcessId 100004743598095, refused (AP_DEPENDENT_DISABLE_TAX); restore
  ProcessId 100004743596785; compare 0.
- Try 3 both together: change ProcessId 100004744567615 (export shows Y, Y); restore ProcessId
  100004743598168 (export shows N, N); final compare with the first export: added 0, removed/changed 0.
