---
task_code: ORA_FOS_MANAGE_DROP_SHIP_AGREEMENTS_NEW
---
# Drop Ship Financial Flows (ORA_FOS_MANAGE_DROP_SHIP_AGREEMENTS_NEW): create a new record by FSM CSV

Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management module, 2026-12-03. Version 1.0.1. v1.0.1: one `<TODAY>` line, one name placeholder `<NAME>`, command to read all existing rows. ProcessIds are not in time order; counts in the worked example grow as people add records.

## What it is and when to use
A drop ship financial flow (supply chain financial orchestration) says which business units trade with each other, and how, when a supplier ships straight to a customer. It has a header (number, type `DROP_SHIP`, priority, status), a translation (description) and a primary route (selling and buying business unit, receiving organization). This skill adds ONE new flow in status `DRAFT` that does not activate itself, so no transaction uses it.

Use this skill to create a NEW drop ship financial flow (DRAFT) through the setup task's FSM CSV import (task-level export, then a task-level import of a package that holds only your new rows). It never changes or deletes an existing record.
Route: FSM CSV (FSCR `shared/setup-export/task-level-export` and `shared/setup-import/task-level-import`). VERIFIED.
Read-back: export compare. VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in; run FSCR commands from there |
| `<GF_SCRIPTS>` | the folder `gaps-filled/cost-management/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<NAME>` | your flow number: `<PREFIX>` plus a short upper-case suffix, at most 30 characters (GUESS; 18 VERIFIED) |
| `<PRIORITY>` | a priority number no other flow of type `DROP_SHIP` uses (Step 1 export shows the used ones) |
| `<SELL_BU>`, `<BUY_BU>`, `<RECV_ORG>` | selling and buying business unit names and receiving inventory organization code, copied from an existing drop ship route in the Step 1 export (`ORA_FOS_TRADE_AGREEMENT_PTR.csv`) |
| `<EVENT>` | `DsFwdOwnsChangeEventId` of an existing drop ship flow in the export (1200 in our test) |
| `<TODAY>` | today's date as `YYYY/MM/DD` (only where a row asks for it) |

Use absolute paths. On Windows set `PYTHONUTF8=1` first and write `python` for `python3`.

## Sign-in
FSCR's own sign-in (the person signs in in the browser with their own Oracle account; never type or print user names, passwords, tokens or server addresses):
```bash
cd "<FSCR>"
python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto
```
If you were told a sign-in is already cached, skip this. The FSCR export and import commands below already carry `--token-cache auto --no-open-browser`; `rest_read.py` adds them itself, and the other helpers work offline. A sign-in lasts about an hour; on HTTP 401/403 or a call that hangs, sign in again (or stop and report "SIGN-IN NEEDED" if you may not).

Privacy: FSCR starts export and import file names with the environment name, and logs name the submitting user. Never paste file names, folder listings or raw log text into a report; quote only codes, counts and ProcessIds.

## Prerequisites
None beyond the export: the flow only refers to business units and an organization that already exist; with status `DRAFT` and `AutoActiveFlag` `N` it is never used (VERIFIED: loaded with nothing else created first).

## Step 1: Read-only export (before)
```bash
cd "<FSCR>"
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_FOS_MANAGE_DROP_SHIP_AGREEMENTS_NEW --data --wait-seconds 600 --poll-interval 15 \
  --output-dir "<RUN>/export_before" --token-cache auto --no-open-browser > "<RUN>/export_before.out" 2>&1
python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --grep <NAME>
```
There must be exactly one `*.zip` in `<RUN>/export_before` (if there is none, run the export once more into a new folder; an HTTP 500 from Oracle is usually temporary). Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `ORA_FOS_TRADE_AGREEMENT_DEFINITION.csv` (flow header), `ORA_FOS_TRADE_AGREEMENT_DEFINITION_TRANSLATION.csv`, `ORA_FOS_TRADE_AGREEMENT_PTR.csv` (primary route) and `ORA_FOS_TRADE_AGREEMENT_FTR.csv` (financial routes; 0 rows in our test). The same package is exported by task `ORA_FOS_MANAGE_SUPPLY_CHAIN_FINANCIAL_TRADE_AGREEMENTS`.
With `--grep` the script prints, per file, its name, total row count and columns, plus a `row:` line only for rows that contain `<NAME>` anywhere in a value (part of a value counts). The clean result is file and column lines with no `row:` line at all. A `row:` line whose code equals `<NAME>` exactly means the name is taken: pick another `<NAME>`. Never reuse or update an existing record.
The helper scripts in `<GF_SCRIPTS>` take absolute paths and run from any folder; only the FSCR export and import commands need `cd "<FSCR>"`. Each export or import usually takes 1 to 5 minutes.

## Step 2: Build the rows
Write `<RUN>/rows.json` with only your new rows:
```json
{
  "ORA_FOS_TRADE_AGREEMENT_DEFINITION.csv": [
    {"AgreementNumber": "<NAME>", "AgreementType": "DROP_SHIP", "EffectiveStartDate": "<TODAY>", "EffectiveEndDate": "4712/12/31",
     "Priority": "<PRIORITY>", "AutoActiveFlag": "N", "FromEntityBasis": "ALL", "Status": "DRAFT", "ToEntityBasis": "ALL",
     "DsFwdOwnsChangeEventId": "<EVENT>", "MultiFtrFlag": "Y"}
  ],
  "ORA_FOS_TRADE_AGREEMENT_DEFINITION_TRANSLATION.csv": [
    {"ORA_FOS_TRADE_AGREEMENT_DEFINITION.AgreementNumber": "<NAME>", "ORA_FOS_TRADE_AGREEMENT_DEFINITION.AgreementType": "DROP_SHIP",
     "ORA_FOS_TRADE_AGREEMENT_DEFINITION.EffectiveStartDate": "<TODAY>", "ORA_FOS_TRADE_AGREEMENT_DEFINITION.EffectiveEndDate": "4712/12/31",
     "Description": "<NAME> test flow", "Language": "US", "SourceLang": "US", "EffectiveStartDate": "<TODAY>", "EffectiveEndDate": "4712/12/31"}
  ],
  "ORA_FOS_TRADE_AGREEMENT_PTR.csv": [
    {"ORA_FOS_TRADE_AGREEMENT_DEFINITION.AgreementNumber": "<NAME>", "ORA_FOS_TRADE_AGREEMENT_DEFINITION.AgreementType": "DROP_SHIP",
     "ORA_FOS_TRADE_AGREEMENT_DEFINITION.EffectiveStartDate": "<TODAY>", "ORA_FOS_TRADE_AGREEMENT_DEFINITION.EffectiveEndDate": "4712/12/31",
     "PtrNumber": "1", "EffectiveStartDate": "<TODAY>", "EffectiveEndDate": "4712/12/31",
     "BuyingBuName": "<BUY_BU>", "SellingBuName": "<SELL_BU>", "ReceivingOrganizationCode": "<RECV_ORG>"}
  ]
}
```
Keep `Status` `DRAFT` and `AutoActiveFlag` `N`: then the flow is never picked for a transaction. A drop ship route may have the same selling and buying business unit and no financial route (VERIFIED). A SHIPMENT flow is different: it refuses equal shipping and selling business units and needs a financial route with a Receivables invoice type (VERIFIED in the flows task). To see every existing row (codes to copy, used values): `python3 "<GF_SCRIPTS>/inspect_export.py" "<RUN>/export_before/"*.zip --rows 200` (`--grep` prints only rows holding your name).

Build the package (it copies the export's metadata and every CSV header, and writes only your rows; it stops when a row has no `<PREFIX>` value or a value is too long):
```bash
python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" \
  --prefix <PREFIX> --out "<RUN>/load.zip" --max-len AgreementNumber=30
```
It must print `wrote ... load.zip` with 1 row in each of the three CSVs and `other CSVs header only`.

## Step 3: Import
The person must have approved creating this test record on this environment.
```bash
cd "<FSCR>"
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_FOS_MANAGE_DROP_SHIP_AGREEMENTS_NEW --zip-file "<RUN>/load.zip" --wait-seconds 900 --poll-interval 15 \
  --output-dir "<RUN>/import" --token-cache auto --no-open-browser > "<RUN>/import.out" 2>&1
grep -o "process: [0-9]*" "<RUN>/import.out" | head -1
python3 "<GF_SCRIPTS>/check_import_log.py" "<RUN>/import/"*process_log.txt
```
The number after `process:` is the **ProcessId** (keep it; it is the only key to the full process log; if the grep prints nothing, the ProcessId is the 15-digit number in the file names under `<RUN>/import`).
Success (VERIFIED): `Status: Completed successfully` and the last line `IMPORT RESULT: OK (0 failed objects)`. `StatusCode: (unknown)` in FSCR's own output is normal. If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Step 4 (the record may already exist).

## Step 4: Read back
1. Export again (same command as Step 1, output folder `<RUN>/export_after`; again exactly one `*.zip`), then compare:
```bash
python3 "<GF_SCRIPTS>/compare_fsm_exports.py" --before "<RUN>/export_before/"*.zip \
  --after "<RUN>/export_after/"*.zip --prefix <PREFIX>
```
It must end with `RESULT: PASS (only prefix rows added, existing changed 0)` and list `<NAME>` as added in the header, translation and route CSVs (ONE new row each). Other rows with your prefix (earlier test records) may also be listed as added if they were made after your before-export; existing rows changed or missing must be 0.
2. There is no REST resource for this object (VERIFIED: GET returns HTTP 404 for the names tried: `financialOrchestrationFlows`, `supplyChainFinancialFlows`). The export compare in step 1 is the proof.

## Rules and limits
- Never activate the test flow and never change an existing flow (status, priority, routes).
- The flow stays as a DRAFT (no delete by CSV).
- New records only. Never edit, re-send or delete an existing record; never import the full export (an FSM import merges by key and would re-send every existing row). The build script in Step 2 writes only your rows.
- Never print or save sign-in values, tokens, server addresses or user names.
- A refused row creates nothing; read the `JBO-` message from `check_import_log.py`, fix one thing, and confirm with a new export before the next try (at most 3 tries).

## Worked example (VERIFIED; counts will differ in your run)
Own test `GAPFILL_AB_CM6_DS1` (DRAFT, priority 990, same business unit on both sides, as an existing drop ship route), ProcessId 100004744527559: headers 2 -> 3, translations 2 -> 3, routes 2 -> 3, existing changed 0.
