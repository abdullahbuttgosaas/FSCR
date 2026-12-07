---
skill_id: "gosaas.gap-fills.sourcing.load-supplier-interface"
name: "Load Supplier Interface through Scheduled Process: supplier import file by REST importBulkData (GoSaaS gap fill)"
description: "Loads ONE new supplier row (own batch id) into the supplier interface table with the scheduled process Load Interface File for Import, and imports it with Import Suppliers for that batch only, through REST erpintegrations importBulkData; proves 1 row loaded and reads the new PROSPECTIVE supplier back. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Sourcing and Supplier Management batch 05, 2026-11-28. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_POZ_LOAD_SUPPLIER_INTERFACE_VIA_SCHEDULED_PROCESS"
task_name: "Load Supplier Interface through Scheduled Process"
offering: "Procurement (Supplier Management)"
dataloader_import_mode: "FBDI by REST erpintegrations importBulkData"
owner_team: "GoSaaS"
version: "1.0.2"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "core.fusion-api.rest-api-client"
side_effects:
  - "Puts one zip file in the supplier import account (prc/supplier/import), one row in the supplier interface table POZ_SUPPLIERS_INT, and creates ONE new PROSPECTIVE supplier through Import Suppliers, limited to your own batch id. Suppliers cannot be deleted."
---

# Load Supplier Interface through Scheduled Process (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** The task has no FSM CSV (`CSVExportImportSupportedFlag N`: the task export is refused, VERIFIED) and FSCR has no skill. This skill uses FSCR's REST client in place (through `rest_call.py`) and the helper `supplier_fbdi.py`; it edits no FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-11-28) · **GUESS** = judgment, not tested.

## What it is and when to use
The setup task "Load Supplier Interface through Scheduled Process" is steps (2) and (3) below: run the scheduled process that loads the uploaded file into the supplier interface table, then import the rows. **The proof of this task is Step 3's `1 Row successfully loaded.` and Step 4's `READBACK: PASS`.**

Oracle's supplier import is file based (FBDI, template `SupplierImportTemplate.xlsm`, interface table `POZ_SUPPLIERS_INT`): (1) upload a zip with `PozSuppliersInt.csv` to the content account `prc/supplier/import`, (2) the scheduled process **Load Interface File for Import** (import process "Import Suppliers") puts the rows in the interface table, (3) the scheduled process **Import Suppliers** creates the suppliers. REST `erpintegrations` operation `importBulkData` does all three in one call (VERIFIED). This skill loads ONE new prospective supplier, for a test or as the pattern for a real file.

## Placeholders
```text
FSCR  = the FSCR root folder (holds core\ and the filled-in core\auth\fusionEnv.properties). Read only.
GAPS  = the gaps-filled folder (holds sourcing-supplier-mgmt\scripts\supplier_fbdi.py and common-features\scripts\rest_call.py)
X     = <GAPS>/sourcing-supplier-mgmt/scripts/supplier_fbdi.py
W     = <GAPS>/common-features/scripts/rest_call.py
RUN   = a NEW empty work folder OUTSIDE FSCR and outside any git repo (absolute path; job logs hold user names). Create it: mkdir -p "<RUN>"
SUP   = the new supplier name: your test prefix + short name, e.g. GAPFILL_XX_SUP1 (upper case, digits, underscores; never a real company name)
BATCH = your own batch id, NEW for every load, e.g. GAPFILL_XX_BT1 (same characters)
FILE  = the zip file name without .zip, NEW for every load, e.g. GAPFILL_XX_UP1
REQ   = the load request id that Step 2 prints
```
Every `<...>` is a placeholder. Git Bash: paths as `E:/...`; start each call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1` and `C=(--fscr "<FSCR>" --rest-call "<W>" --run "<RUN>")` (shell variables do not survive between tool calls, so every block below repeats them).

## Sign-in
Needed before Step 1 unless a valid cached sign-in exists: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600` (a person completes the browser page on port 8765). It lasts about an hour. On `HTTP 401/403` or a hang (no answer for 5 minutes), stop the call and sign in again (or, if you may not sign in, stop and report). Never print tokens, the server address or user names.

## Prerequisites
None (VERIFIED). No setup record is needed for a PROSPECTIVE supplier with no site. The user needs the right to run supplier import (the test user had it).

## Step 1. Build the file and check the name (no change, VERIFIED)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1; C=(--fscr "<FSCR>" --rest-call "<W>" --run "<RUN>")
python -I "<X>" build "${C[@]}" --sup <SUP> --batch <BATCH> --file <FILE>
python -I "<X>" check "${C[@]}" --sup <SUP>
```
`build` writes `<RUN>/<FILE>.zip` holding `PozSuppliersInt.csv` with ONE row in Oracle's column order (control file `PozSuppliersInt.ctl`, 156 columns): Import Action `CREATE`, Supplier Name `<SUP>`, Tax Organization Type `Corporation`, Supplier Type `Supplier`, Business Relationship `PROSPECTIVE`, Batch ID `<BATCH>` (column 149). Expect `check works | SUP is new`. Any `STOP:` line: fix the name and run again.

## Step 2. Send ONCE: upload + load + import (VERIFIED)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1; C=(--fscr "<FSCR>" --rest-call "<W>" --run "<RUN>")
python -I "<X>" bulk "${C[@]}" --file <FILE> --batch <BATCH>
```
One REST POST to `erpintegrations` with `OperationName importBulkData`: the zip (Base64), `DocumentAccount prc$/supplier$/import$`, `JobName /oracle/apps/ess/prc/poz/supplierImport,ImportSuppliers`, `ParameterList NEW,N,<BATCH>` (Import Options NEW, Report Exceptions Only N, Batch ID) and `JobOptions InterfaceDetails=24,ImportOption=Y,PurgeOption=N,ExtractFileType=ALL` (24 = the supplier import process). Success: `bulk accepted: load request id <REQ>`; note `<REQ>`. **Never send twice**: after an error or a timeout, do Step 3 and Step 4 first (the script refuses a second send from the same RUN folder). The batch id is the safety: Import Suppliers then imports only rows with YOUR batch id (VERIFIED: its log says `Batch Id: <BATCH>`, `Total record count : 1`); without a batch id it would import every NEW row anyone left in the interface table.

## Step 3. Wait for the load and read its log (VERIFIED)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1; C=(--fscr "<FSCR>" --rest-call "<W>" --run "<RUN>")
python -I "<X>" status "${C[@]}" --request-id <REQ> --wait
python -I "<X>" details "${C[@]}" --request-id <REQ> --file <FILE>
```
`status --wait` checks every 20 seconds, up to 15 times (5 minutes), and stops by itself when the job ends. `READY`, `RUNNING`, `WAIT` and `PAUSED` are normal in-between states (`PAUSED` = the load job waits for its child jobs): they need nothing from you. It took 20 to 40 seconds on the test environment (VERIFIED). The last line must be `request <REQ>: SUCCEEDED`. `ERROR` or `WARNING`: run `details` and report its lines. `STOP: ... not finished`: report it and do not send again.
`details` downloads the job files into `<RUN>/details_<REQ>` (4 files: the load job's log `<REQ>.log`, the logs of the two child jobs Transfer File and Load File to Interface, whose request ids are higher than `<REQ>` but not fixed (seen: +1 and +2, +1 and +3, +3 and +5), and the CSV) and prints the useful lines with the file name in front. Success: `File Successfully Transferred from UCM` (in `<REQ>.log`), `1 Row successfully loaded.` and `0 Rows not loaded due to data errors.` (in the Load File to Interface child log, a higher request id than `<REQ>`), and `UPLOAD CHECK: PASS` (the CSV that Oracle took from the import account equals the CSV you sent). The job tree holds only the load jobs; Import Suppliers runs as its own request afterwards (Step 4 reads its result).

## Step 4. Read back the supplier (VERIFIED)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1; C=(--fscr "<FSCR>" --rest-call "<W>" --run "<RUN>")
python -I "<X>" readback "${C[@]}" --sup <SUP>
```
Success: one line with `'Supplier': '<SUP>'`, a new `SupplierNumber`, `BusinessRelationshipCode PROSPECTIVE`, `TaxOrganizationTypeCode CORPORATION`, `SupplierTypeCode SUPPLIER`, `Status ACTIVE`, `CreationSourceCode IMPORT`, then `READBACK: PASS`. It passed on the first read in all four live runs (VERIFIED). Import Suppliers may finish up to a minute after the load: if `READBACK: FAIL`, wait 30 seconds (Git Bash: `python -c "import time; time.sleep(30)"`) and read again (up to 5 times). Still FAIL after that: run `python -I "<X>" import "${C[@]}" --batch <BATCH>` ONCE (Import Suppliers for your batch only), wait for its request with `status --wait`, read its log with `details --request-id <its id>` (lines `Batch Id`, `Total record count`, `Rejected count`; for a rejected row the reason is in the job output), then read back again.

## Rules and limits
1. New suppliers only: Import Action `CREATE`, a new name, PROSPECTIVE, no sites, contacts or bank accounts. Suppliers cannot be deleted: record name and number.
2. Always a NEW batch id and a NEW file name per load, and always pass the batch id: Import Suppliers with an empty batch id imports every NEW row in the shared interface table (other people's work).
3. Never send twice. A refused send creates nothing; a send that timed out may still run: check `status` and `readback` first.
4. `uploadFileToUcm` (upload only) was refused on the test environment with HTTP 400 and an empty answer (3 tries plus 2 probes on two accounts, 2026-11-28), while `importBulkData`, `submitESSJobRequest` and the GET finders work with the same sign-in. Use `importBulkData`. VERIFIED (refusal); cause not known (GUESS: a missing upload privilege of the user).
5. The finder `DocumentIdsByFilePrefixRF` found no file after the load (the file is stamped as processed); use the `UPLOAD CHECK` of Step 3 as the proof of the upload. VERIFIED
6. Addresses, sites and contacts use other interface files of the same template (`PozSupAddressesInt`, `PozSupplierSitesInt`, ...) with their own import jobs: GUESS, not tested.
7. Tested on one environment (release 11.13.26.10.0).

## Worked example (VERIFIED, 2026-11-28). Do not reuse these names.
| Step | Result |
|---|---|
| Task export | refused: `CSVExportImportSupportedFlag N` |
| Safety probe | Import Suppliers for an empty own batch (request 4493830): `Total record count : 0` (proves the batch filter) |
| Load | file `GAPFILL_AB_S5_LD2.zip`, batch `GAPFILL_AB_S5_BT2`: load request 4493847 SUCCEEDED, `1 Row successfully loaded.`, 0 rejected, `UPLOAD CHECK: PASS` |
| Read back | `GAPFILL_AB_S5_SUP2`, supplier number 12334, PROSPECTIVE, CORPORATION, ACTIVE, `CreationSourceCode IMPORT`: PASS |
| Fresh test F (v1.0.0) | `GAPFILL_AB_S5_SUP4F`, load request 4493858 (first status `PAUSED`), `1 Row successfully loaded.` in the child log, supplier number 12336: PASS |
| Re-test R (v1.0.1) | `GAPFILL_AB_S5_SUP6R`, load request 4493876, `1 Row successfully loaded.` in child log 4493881 (REQ+5), supplier number 12337: PASS |
