# Manage Revenue Contingencies (AR_MANAGE_REVENUE_CONTINGENCIES): create a revenue contingency by FSM CSV import

## What it is and when to use
A revenue contingency (deferral reason) tells Receivables to defer revenue on an invoice line until an event removes
it (expiration, customer acceptance, receipt application, proof of delivery...). Use this skill to create a NEW
contingency through the setup task's FSM CSV import, with no screen work. It never changes an existing or seeded
contingency. Oracle has no public REST resource for revenue contingencies: the FSM export is the read-back. VERIFIED

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR folder (it holds `core/`, `shared/`) |
| `<SKILL_DIR>` | this skill's folder (it holds `scripts/`) |
| `<RUN>` | an empty run folder OUTSIDE any git repository (exports and logs contain user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the new contingency name (ContingencyName), starting with `<PREFIX>`, upper case and underscores, at most 15 characters (only 15 was tried) |
| `<SET>` | the reference data set code (SetCode), for example `COMMON`; read the codes used in the export |
| `<EVENT>` | the removal event code (RevrecEventCode), copied from an existing row, for example `CONTINGENCY_EXPIRATION` |
| `<DAYS>` | days until the contingency expires (ExpirationDays); used with `CONTINGENCY_EXPIRATION` |
| `<START>` | start date, `YYYY-MM-DD` (for example today) |

Run every command from `<FSCR_ROOT>`. `python` below means your Python 3 command (`python` on Windows, `python3` on
Linux and Mac). On Windows set `PYTHONUTF8=1` first. Never print tokens, server addresses or user names; keep every
export and log inside `<RUN>`, and filter command output that shows file paths before you share it.

## Sign-in
Use FSCR's PKCE sign-in (`core/getting-started/onboarding/SKILL.md`):
`python core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`.
The person signs in with their own login. A sign-in lasts about an hour; on 401/403 sign in again and continue.

## Prerequisites
1. None to create. A contingency is a stand-alone row in a reference data set. VERIFIED
2. Read the values you need from the export: an existing `SetCode` (seeded rows use `COMMON`), a `RevrecEventCode`
   (seen: INVOICING, CUSTOMER_ACCEPTANCE, RECEIPT_APPLICATION, PROOF_OF_DELIVERY, CONTINGENCY_EXPIRATION,
   MILESTONE_BILLING, COMPLIANCE_DEFERRAL) and a `PolicyAttached` value (`NONE` for a contingency not tied to a
   revenue policy). VERIFIED

## Export (read only, first)
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_REVENUE_CONTINGENCIES --data --wait-seconds 900 --output-dir <RUN>/before --no-open-browser
python <SKILL_DIR>/scripts/inspect_export.py <RUN>/before/<zip> --rows 3
```
`<zip>` is the file named on the export's "Wrote ... .zip" line (the only .zip in `<RUN>/before`). The ZIP also holds
`ASM_SETUP_CSV_METADATA.xml`, which the build step copies unchanged.
The package has one CSV, `AR_REVENUE_CONTINGENCY.csv` (columns ContingencyName, SetCode, Description, Notes,
RevrecEventCode, ExpirationEventCode, ExpirationDays, PolicyAttached, StartDate, EndDate and audit columns). VERIFIED
Check that `<NAME>` is not already in it; if it is, choose another name.

## Build rows
Write `<RUN>/rows.json`:
```json
{"AR_REVENUE_CONTINGENCY.csv": [{"ContingencyName": "<NAME>", "SetCode": "<SET>",
  "Description": "<PREFIX> test contingency", "RevrecEventCode": "<EVENT>", "ExpirationDays": "<DAYS>",
  "PolicyAttached": "NONE", "StartDate": "<START>"}]}
```
- Write dates as `YYYY-MM-DD`; the export shows them as `YYYY/MM/DD`, and both read back the same. VERIFIED
- `PolicyAttached` `NONE` (upper case) worked; seeded rows also show `None` and policy codes such as PAYMENT_TERM,
  REFUND, CREDIT_CLASSIFICATION. Use `NONE` unless the contingency is tied to a revenue policy. VERIFIED (NONE)
- Leave audit columns (CreatedBy, CreationDate, LastUpdatedBy, LastUpdateDate, LastUpdateLogin) out; the builder
  leaves them empty and Oracle fills them. VERIFIED

Build the package (it keeps Oracle's metadata file and every CSV header, and holds only your rows; every other CSV
is header only):
```
python <SKILL_DIR>/scripts/build_fsm_package.py --export <RUN>/before/<zip> --rows <RUN>/rows.json --prefix <PREFIX> --out <RUN>/new.zip --max-len ContingencyName=15
```
Never import the full export: an FSM import merges by key and would re-send (and could change) every existing record.

## Import
```
python shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code AR_MANAGE_REVENUE_CONTINGENCIES --zip-file <RUN>/new.zip --wait-seconds 900 --output-dir <RUN>/import --no-open-browser
python <SKILL_DIR>/scripts/log_summary.py <RUN>/import/<..._process_log.txt>
```
Write down the ProcessId it prints ("Started setup task CSV import process: <ProcessId>"); it is the key to the full
process log saved in `<RUN>/import`. That log also holds the submitter's user name, so never print it whole: read it
only with `log_summary.py`, which shows row counts, totals and row error messages (an early "In progress" line is
normal). Success reads "DeferralReason ... A total of 1 rows were processed. 0 rows of them failed" and "Total Objects
Failed: 0". VERIFIED
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Read back.

## Read back
```
python shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_REVENUE_CONTINGENCIES --data --wait-seconds 900 --output-dir <RUN>/after --no-open-browser
python <SKILL_DIR>/scripts/compare_fsm_exports.py <RUN>/before/<zip> <RUN>/after/<zip> --prefix <PREFIX>
```
Pass = `AR_REVENUE_CONTINGENCY.csv: ... added 1, removed or changed 0` and the added row shows `<NAME>`. VERIFIED The compare exits 0 and its last line reads "only prefix rows added, nothing removed or changed". If no
row was added it prints "no rows were added" and "CHECK FAILED": read the failed row's message with `log_summary.py`,
fix one thing, and try again with a new name (a refused row creates nothing).

## Rules and limits
- Create only. A row whose ContingencyName and SetCode already exist would update that contingency: never send one.
- Name length: 15 characters loaded; longer names were not tried. `--max-len ContingencyName=15` keeps you inside
  what was tested. GUESS for longer names.
- Revenue contingency assignment rules (another task) can use the new contingency afterwards.

## Worked example
Created `FSCRT_AM_GF_RC1` (COMMON, CONTINGENCY_EXPIRATION, 30 days): import ProcessId 100004744444391; after-export:
AR_REVENUE_CONTINGENCY.csv 1 added, 0 removed or changed. VERIFIED
