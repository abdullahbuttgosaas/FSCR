---
task_code: ORA_RCS_MANAGE_DEFAULT_EXPENDITURE_TYPES
---
# Manage Default Expenditure Types (ORA_RCS_MANAGE_DEFAULT_EXPENDITURE_TYPES): set a default by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management module, 2026-12-03. Version 1.0.0.
**Status: written, NOT load-tested (unsafe to test on a shared environment).** Read steps (export) are VERIFIED; load steps are GUESS.

## What it is and when to use
For project-tracked supply chain transactions (material issues, work order headers, labor and non-labor resource charges) Oracle needs an expenditure type to send the cost to Project Costing. This task holds one row per seeded SCM transaction type with the default expenditure type to use. Use this skill to read the defaults and, on an environment you own or with the owner's written approval, set one.

Why unsafe here: the task has a fixed list of 4 seeded rows (`RCS_PRJ_MATERIAL`, `RCS_PRJ_WO_HEADER`, `RCS_PRJ_LABOR_RESOURCE`, `RCS_PRJ_NON_LABOR_RESOURCE`; VERIFIED). No new row can be added with your own name, so a test can only change a shared default that every project-tracked transaction of that type uses. The old value is empty on all 4 rows (VERIFIED), and an FSM CSV import is not known to clear a value back to empty (empty cells are normally ignored: GUESS), so the change cannot be shown to be put back. What would make it safe: an environment you own, or a proof that an import with an empty `ExpenditureTypeName` clears the value (then test-and-restore).

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/cost-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<TXN>` | one of the 4 seeded `ScmTransactionType` codes |
| `<EXP_TYPE>` | an existing project expenditure type name (Prerequisite 1) |

Use absolute paths. On Windows set `PYTHONUTF8=1` first and write `python` for `python3`.

## Sign-in
FSCR's own sign-in (a person signs in in the browser; never type or print user names, passwords, tokens or server addresses):
```bash
cd "<FSCR>"
python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto
```
A sign-in lasts about an hour; on HTTP 401/403 or a call that hangs, sign in again.

## Prerequisites
1. An expenditure type that exists in Project Financial Management (task Manage Expenditure Types) and is valid for the transaction kind (for example a material type for `RCS_PRJ_MATERIAL`). Read the name from that task's export or the Manage Expenditure Types page (GUESS: the column takes the expenditure type name, as its header `ExpenditureTypeName` says).
2. The written approval of the environment owner (the default applies to everyone's project-tracked transactions).

## Step 1: Read-only export (VERIFIED)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_RCS_MANAGE_DEFAULT_EXPENDITURE_TYPES --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --rows 10
```
Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `ORA_RCS_DEFAULT_EXPENDITURES_TYPE.csv`, columns `ScmTransactionType, ExpenditureTypeName`, 4 rows (one per seeded transaction type). Keep this export: it is the record of the old values.

## Step 2: Build the row (GUESS)
`<RUN>/rows.json` with ONE row:
```json
{"ORA_RCS_DEFAULT_EXPENDITURES_TYPE.csv": [{"ScmTransactionType": "<TXN>", "ExpenditureTypeName": "<EXP_TYPE>"}]}
```
`build_fsm_package.py` needs a prefix value in every row; this row has none (the key is seeded), so write the package by hand: copy the export ZIP's `ASM_SETUP_CSV_METADATA.xml` unchanged and a CSV with the export's header line and your one row (GUESS).

## Step 3: Import (GUESS; only with the owner's approval)
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_RCS_MANAGE_DEFAULT_EXPENDITURE_TYPES --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 \
  --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
Keep the ProcessId. If the connection drops after the import started, do not import again: wait 2 minutes and go to Step 4.

## Step 4: Read back (GUESS for the changed row)
Export again into `<RUN>/export_after` and compare (`compare_fsm_exports.py --before ... --after ... --prefix <any>`): the only difference must be `ExpenditureTypeName` on the `<TXN>` row; the other 3 rows unchanged. No REST resource for this object (VERIFIED: `defaultExpenditureTypes` HTTP 404).

## Rules and limits
- Only 4 seeded rows exist; never add or change another key.
- Never set a default on a shared environment without the owner's written approval: it changes how every project-tracked transaction of that type is costed.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example
Read only (VERIFIED, 2026-12-03): export with 4 rows, all with an empty `ExpenditureTypeName`. No load was made (unsafe, see above).
