---
skill_id: "gosaas.gap-fills.manufacturing.manage-ic-cm-suppliers"
name: "Manage Intercompany and Contract Manufacturing Suppliers (GoSaaS gap fill, REST)"
description: "Create ONE new spend-authorized supplier with one ordering address through the Fusion REST resource suppliers (FSCR's REST client), for use as a contract manufacturer or intercompany supplier, and read it back. New records only. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Manufacturing batch 01, 2026-12-03. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_RCS_MANAGE_SUPPLIER"
task_name: "Manage Intercompany and Contract Manufacturing Suppliers"
offering: "Manufacturing (Manufacturing Master Data)"
dataloader_import_mode: "REST"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "core.fusion-api.rest-api-client"
side_effects:
  - "Two REST POSTs: one new supplier party, one address on it. Suppliers cannot be deleted: plan as if they stay."
---

# Manage Intercompany and Contract Manufacturing Suppliers (GoSaaS gap fill, REST)

> **Added by GoSaaS, not part of official FSCR.** The task has no FSM CSV (`CSVExportImportSupportedFlag N`: FSCR's task export refuses it, VERIFIED 2026-12-03) and FSCR has no skill. The task opens the supplier pages; the same supplier record is created by REST `POST suppliers` (VERIFIED). This skill runs FSCR's REST client in place (through the GoSaaS wrapper `rest_call.py`, which shows Oracle's real error text) and edits no FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-03) · **GUESS** = not run live.

## What it is and when to use
Contract manufacturing and intercompany manufacturing need a supplier that represents the contract manufacturer (or the other company's plant). Later that supplier and one of its purchasing sites are linked to a contract manufacturing plant (gap skill `associate-supplier-contract-mfg-plant`). This skill creates a NEW supplier with business relationship `SPEND_AUTHORIZED` (only spend-authorized suppliers may have sites: Oracle refuses sites on a prospective supplier with `POZ-2130320`, VERIFIED) and one ordering address.

## Placeholders
```text
FSCR = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties filled in). Read only.
GFS  = the absolute path of the folder gaps-filled/manufacturing/scripts (it holds rest_call.py and rest_read.py)
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo (absolute path); create it first: mkdir -p "<RUN>"
SUP  = the new supplier name: your test prefix + short name, e.g. GAPFILL_AB_SUP1 (upper case, no spaces)
ADDR = the new address name: your test prefix + short name, e.g. GAPFILL_AB_A1
```
Every `<...>` below is a placeholder: put the real value in its place. Git Bash: paths as `E:/...`; start every call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`; shell variables do not survive between tool calls, so set `H`, `API` again each time. Windows: `python` for `python3`.

## Sign-in
If a call says HTTP 401/403, or hangs with no output, stop it and sign in: `cd "<FSCR>"; python3 -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). Never print tokens, the server address or user names. Supplier records of other people may hold people's names: print only the fields shown below.

## Prerequisites
None. Codes used (VERIFIED accepted): `TaxOrganizationTypeCode CORPORATION`, `BusinessRelationshipCode SPEND_AUTHORIZED` (`PROSPECTIVE` also accepted, but then no site is possible), address `CountryCode US` with a US state code.

## Step 1. Check SUP is new (and that the check works)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1; H="<GFS>/rest_call.py"; API=/fscmRestApi/resources/11.13.18.05
cd "<RUN>"
python3 -B "$H" "<FSCR>" "$API/suppliers" --query limit=1 --query onlyData=true --query fields=Supplier --no-open-browser --output "<RUN>/any.json" > any.out 2>&1; echo "rc=$?"
K=$(python3 -I -c "import json,sys; print(json.load(open(sys.argv[1],encoding='utf-8'))['items'][0]['Supplier'])" "<RUN>/any.json")
python3 -B "$H" "<FSCR>" "$API/suppliers" --query "q=Supplier='$K'" --query onlyData=true --query fields=SupplierId --no-open-browser --output "<RUN>/control.json" > control.out 2>&1
python3 -B "$H" "<FSCR>" "$API/suppliers" --query "q=Supplier='<SUP>'" --query onlyData=true --query fields=SupplierId --no-open-browser --output "<RUN>/before.json" > before.out 2>&1
python3 -I -c "
import json,sys; c=json.load(open(sys.argv[1]))['count']; b=json.load(open(sys.argv[2]))['count']
print('check works' if c==1 else 'STOP: the name check does not find a known supplier', '| SUP is new' if b==0 else '| STOP: SUP exists')
" "<RUN>/control.json" "<RUN>/before.json"
rm -f "<RUN>/any.json"
```
Do not print `$K` (someone else's supplier name). Expect `check works | SUP is new`. If the known name holds an apostrophe the control can fail: then run it again (another first supplier is not guaranteed) or skip the control and note it. VERIFIED

## Step 2. Create the supplier (POST once)
Approval: the person must approve the environment and the new supplier's name before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1; H="<GFS>/rest_call.py"; API=/fscmRestApi/resources/11.13.18.05
cd "<RUN>"
python3 -I -c "import json,sys; json.dump({'Supplier':sys.argv[2],'TaxOrganizationTypeCode':'CORPORATION','BusinessRelationshipCode':'SPEND_AUTHORIZED'}, open(sys.argv[1],'w'))" "<RUN>/body.json" "<SUP>"
python3 -B "$H" "<FSCR>" "$API/suppliers" --method POST --body-file "<RUN>/body.json" --header "Content-Type=application/vnd.oracle.adf.resourceitem+json" --no-open-browser --output "<RUN>/post.json" > post.out 2>&1; echo "rc=$?"; head -1 post.out
python3 -I -c "import json,sys; x=json.load(open(sys.argv[1],encoding='utf-8')); print({k:x.get(k) for k in ('Supplier','SupplierId','SupplierNumber','BusinessRelationshipCode','Status')})" "<RUN>/post.json"
```
Success (VERIFIED): `rc=0`, `HTTP 201`, `BusinessRelationshipCode SPEND_AUTHORIZED`, `Status ACTIVE`. Note `SupplierId` (call it SID). **Never POST again** after a timeout or error: run only the first command of Step 4 (the name query) first; if it shows `count 1`, the supplier exists: take its `SupplierId` from that read (add `SupplierId` to `--fields`) and go on. A supplier name can exist only once. On `rc=1` the last line of `post.out` is Oracle's message.

## Step 3. Add one ordering address (POST once)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1; H="<GFS>/rest_call.py"; API=/fscmRestApi/resources/11.13.18.05
cd "<RUN>"
python3 -I -c "import json,sys; json.dump({'AddressName':sys.argv[2],'CountryCode':'US','AddressLine1':'1 Test Street','City':'Redwood City','State':'CA','PostalCode':'94065','AddressPurposeOrderingFlag':True,'AddressPurposeRemitToFlag':False,'AddressPurposeRFQOrBiddingFlag':False}, open(sys.argv[1],'w'))" "<RUN>/addr.json" "<ADDR>"
python3 -B "$H" "<FSCR>" "$API/suppliers/<SID>/child/addresses" --method POST --body-file "<RUN>/addr.json" --header "Content-Type=application/vnd.oracle.adf.resourceitem+json" --no-open-browser --output "<RUN>/addr_post.json" > addr_post.out 2>&1; echo "rc=$?"; head -1 addr_post.out
```
Then print what you made (keep it: suppliers cannot be deleted):
```bash
python3 -I -c "import json,sys; x=json.load(open(sys.argv[1],encoding='utf-8')); print({k:x.get(k) for k in ('AddressName','SupplierAddressId')})" "<RUN>/addr_post.json"
```
Success (VERIFIED): `rc=0`, `HTTP 201`, and the print shows ADDR with a `SupplierAddressId` (needed in Step 5).

## Step 4. Read back
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"
python3 "<GFS>/rest_read.py" "<FSCR>" suppliers "q=Supplier='<SUP>'" --fields Supplier,SupplierNumber,BusinessRelationshipCode,TaxOrganizationTypeCode,Status,CreationSourceCode
python3 "<GFS>/rest_read.py" "<FSCR>" "suppliers/<SID>/child/addresses" --fields AddressName,CountryCode,City,AddressPurposeOrderingFlag
```
PASS = `count 1` supplier `SUP`, `SPEND_AUTHORIZED`, `CORPORATION`, `Status ACTIVE`, `CreationSourceCode WEB_SERVICE`; and `count 1` address `ADDR`, `US`, ordering flag true. VERIFIED

## Step 5 (optional, GUESS). Purchasing site
A contract manufacturer needs a purchasing site in a procurement business unit:
`POST suppliers/<SID>/child/sites` with `{"SupplierSite":"<max 15 characters>","ProcurementBU":"<BU>","SupplierAddressId":<id from Step 3>,"SitePurposePurchasingFlag":true,"SitePurposePayFlag":false}`.
Oracle allows this only if the signed-in person is a **procurement agent allowed to manage suppliers** in that business unit: otherwise `POZ-2130514` (VERIFIED refused twice on our environment; nothing created). Do not grant yourself that access on a shared environment; ask the environment owner, or use an existing test supplier's site in the next skill.

## Rules and limits
1. New suppliers only; never PATCH or upsert an existing supplier. Name a test supplier only with your prefix, never a real company name.
2. A supplier cannot be deleted; record the name and number.
3. No approval workflow ran on our environment (supplier created at once). An environment with supplier registration approval may answer differently (GUESS).
4. Tested on one environment, release 11.13.26.10.0.

## Worked example (VERIFIED, 2026-12-03). Do not reuse these names.
| Step | Result |
|---|---|
| Task export | refused: `CSVExportImportSupportedFlag is N` |
| Check | known supplier found (count 1); new names count 0 |
| POST `GAPFILL_AB_MF1_SUP1` PROSPECTIVE | HTTP 201, number 12341; a site on it refused `POZ-2130320` |
| POST `GAPFILL_AB_MF1_SUP2` SPEND_AUTHORIZED | HTTP 201, number 12342, Status ACTIVE |
| Address `GAPFILL_AB_MF1_A2` | HTTP 201 |
| Site in two business units | refused `POZ-2130514` (not a procurement agent there) |
