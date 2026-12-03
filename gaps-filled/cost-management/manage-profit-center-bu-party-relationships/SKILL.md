---
task_code: ORA_FOS_DEFINE_PROFIT_CENTER_BUSINESS_UNIT_PARTY_RELATIONSHIP
---
# Manage Profit Center Business Unit Party Relationship (ORA_FOS_DEFINE_PROFIT_CENTER_BUSINESS_UNIT_PARTY_RELATIONSHIP): give a business unit its intercompany customer and supplier by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management module, 2026-12-03. Version 1.0.0. 
**Status: open (1 try, 2026-12-03); not a working recipe yet.** Export and the refusal are VERIFIED.

## What it is and when to use
For supply chain financial orchestration each profit center business unit needs an internal customer (party, account, site; plus the receivables business unit) and an internal supplier (supplier and site; plus the payables and procurement business units). Intercompany invoices between business units use these. A row for a REAL business unit sets its intercompany customer and supplier for every flow (no delete by CSV), so tests must use an own business unit.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/cost-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<BU>` | your own PROFIT CENTER business unit (see Prerequisites) |
| `<SUPPLIER>`, `<SUPPLIER_NUMBER>` | your own test supplier (REST `suppliers`, `q=Supplier LIKE '<PREFIX>%'`) |

Use absolute paths. On Windows set `PYTHONUTF8=1` first and write `python` for `python3`; in Git Bash give paths as `E:/...`.

## Sign-in
FSCR's own sign-in (a person signs in in the browser; never type or print user names, passwords, tokens or server addresses):
```bash
cd "<FSCR>"
python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto
```
A sign-in lasts about an hour; on HTTP 401/403 or a call that hangs, sign in again. Logs and export file names hold the environment and user names: quote only codes, counts and ProcessIds.

## Prerequisites
An own business unit that Oracle accepts as a profit center business unit. VERIFIED: an own business unit made only with a name (`finBusinessUnitsLOV` shows it) is refused with `JBO-27014: Attribute ProfitCenterBuId in ProfitCenterBuHeaderEO is required` (the name is not found in the profit center list). GUESS: the business unit needs business functions such as Materials Management or Customer Contract Management (Manage Business Unit Function).

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_FOS_DEFINE_PROFIT_CENTER_BUSINESS_UNIT_PARTY_RELATIONSHIP --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --rows 20
```
Package (VERIFIED, 0 rows in every file on 2026-12-03): `ORA_FOS_PROFIT_CENTER_BU_HEADER.csv` (`Name` = business unit, `OrganizationName`, `PartySiteNumber`, location columns, `AccountNumber`, `VendorName`, `Segment1` = supplier number, dates), `ORA_FOS_CUSTOMER_ASSOCIATION.csv`, `ORA_FOS_SUPPLIER_ASSOCIATION.csv`, `ORA_FOS_PAYABLES_BU_ASSIGNMENT.csv`, `ORA_FOS_RECEIVABLES_BU_ASSIGNMENT.csv`.

## Step 2: Rows (first try, refused)
```json
{"ORA_FOS_PROFIT_CENTER_BU_HEADER.csv": [{"Name": "<BU>", "EffectiveStartDate": "<TODAY>", "EffectiveEndDate": "4712/12/31", "VendorName": "<SUPPLIER>", "Segment1": "<SUPPLIER_NUMBER>"}]}
```
Try 1 (ProcessId 100004744526727, own business unit and own supplier) was refused for the business unit, so the other columns are not proved.

## Step 3: Import and read back
```bash
python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" \
  --prefix <PREFIX> --out "<RUN>/load.zip"
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_FOS_DEFINE_PROFIT_CENTER_BUSINESS_UNIT_PARTY_RELATIONSHIP --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 \
  --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
Then export again into `<RUN>/export_after` and run `python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip --after "<RUN>/export_after/"*.zip --prefix <PREFIX>`. Trust only the compare: an import can say `IMPORT RESULT: OK` and still add nothing (VERIFIED in this module).

## Rules and limits
- New records only, with your prefix. Never edit, re-send or delete an existing record; never import the full export.
- A dropped connection after an import started: do NOT import again; export and compare first.
- At most 3 tries per task, each after reading the refusal; write down what you changed.
- Never add a row for a real business unit.
