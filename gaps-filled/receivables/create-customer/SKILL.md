---
skill_id: "gosaas.gap-fills.receivables.create-customer"
name: "Create Customer: create a test customer (organization with customer type and one address) by CRM REST (GoSaaS gap fill)"
description: "Creates ONE new customer organization (party type ZCA_CUSTOMER) with one primary address through REST crmRestApi accounts, and reads it back. The task has no FSM CSV route, and no REST resource makes the Receivables customer ACCOUNT or account site; those stay on the Create Customer page. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 14, 2026-12-07. Written and tested live on one test environment. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables)"
task_code: "AR_CREATE_CUSTOMER"
task_name: "Create Customer"
dataloader_import_mode: "REST"
type: "import"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "gosaas revenue-management/scripts/rest_call.py (runs FSCR's fusion_rest_client.py unchanged, readable errors)"
side_effects:
  - "One REST POST that creates one organization party with customer type and one address. There is no delete: plan as if the record stays. No customer account, account site or business unit link is made."
---

# Create Customer (GoSaaS gap fill, REST)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog marks this task CSV flag N (VERIFIED: the export says "no setup task CSV export was created"). This skill uses FSCR's REST client in place and edits no FSCR file.
> Labels: **VERIFIED** = seen live (2026-12-07) · **GUESS** = not run live.

## What it is and what this skill covers
In Receivables a customer is three layers: the **organization party** (name, addresses), the **customer account** (number, profile class, payment terms) and **account sites** with business purposes (Bill-to, Ship-to) per business unit.
- VERIFIED: REST `crmRestApi accounts` POST makes the party with `Type ZCA_CUSTOMER` and, in the same call, one primary address (child `PrimaryAddress`).
- VERIFIED not possible by REST here: customer account and account site (`customerAccounts`, `receivablesCustomerAccounts` in crm and fscm: HTTP 404). The `accounts` resource is the sales account (party); its children have no customer account.
- So this skill makes the party + address. Account and sites: the Create Customer page (or a file import, not tested).

Use it to create a test customer party for other setups (tax profiles, contacts, relationships). Do not use it to change an existing customer (see the gap skill `manage-customers`, own records only).

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and the filled-in core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder
H      = <GAPS>/revenue-management/scripts
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo (absolute path). Create it first: mkdir -p "<RUN>"
NAME   = new customer name = PREFIX + short name (e.g. GAPFILL_XX_CUST1); never a real company name
ADDR   = a street line of your choice; CITY, STATE, COUNTY, ZIP = a real US place that exists in the geography (VERIFIED: DALLAS, TX, DALLAS, 75201)
```
Write the paths out in every block (shell variables do not survive between tool calls). Replace every `<...>`.

## Shell and sign-in (read first)
- Start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...`. Run `rest_call.py` with `python -B`, one-liners with `python -I`.
- Never print tokens, the server address or user names. Always ask REST for named `fields` (full rows hold user names in `CreatedBy`).
- **Never POST twice:** if a POST drops or times out, run the GET of Step 1 again before anything else.
- Sign-in: on HTTP 401/403 run `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person may need to complete the browser page), then carry on.

## Step 1. Check the name is free (read only)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; timeout 120 python -B "<H>/rest_call.py" "<FSCR>" /crmRestApi/resources/11.13.18.05/accounts --query "q=OrganizationName='<NAME>'" --query onlyData=true --query "fields=PartyNumber,OrganizationName" --output before.json > before.log 2>&1
python -I -c "import json; print('found', len(json.load(open('before.json'))['items']))"
```
Expect `found 0` (else pick another NAME).

## Step 2. Create (one POST)
Approval: the person must approve the environment and NAME before this step (a brief that names them and says proceed is the approval).
Write `<RUN>/body.json` with the Write tool or a quoted heredoc (`cat > body.json <<'EOF'` ... `EOF`) (VERIFIED attribute names: the address line is `AddressLine1`, not `Address1`; `Address1` is refused with HTTP 400 "Invalid attribute"):
```json
{"OrganizationName":"<NAME>","Type":"ZCA_CUSTOMER","PrimaryAddress":[{"AddressLine1":"<ADDR>","City":"<CITY>","State":"<STATE>","County":"<COUNTY>","PostalCode":"<ZIP>","Country":"US"}]}
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; timeout 120 python -B "<H>/rest_call.py" "<FSCR>" /crmRestApi/resources/11.13.18.05/accounts --method POST --body-file body.json --output post.json > post.log 2>&1
grep -oE "HTTP [0-9]{3}.{0,200}" post.log | head -1
python -I -c "import json; d=json.load(open('post.json')); print(d['PartyNumber'], d['OrganizationName'], d['Type'])"
```
Success (VERIFIED): `HTTP 201` and `<party number> <NAME> ZCA_CUSTOMER`. Write down the party number: it replaces `<PNUM>` in Step 3 (shell variables do not carry over). The POST answer does not echo the address; Step 3 reads it.

## Step 3. Read back
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; timeout 120 python -B "<H>/rest_call.py" "<FSCR>" /crmRestApi/resources/11.13.18.05/accounts --query "q=OrganizationName='<NAME>'" --query onlyData=true --query "fields=PartyNumber,OrganizationName,Type" --output rb.json > rb.log 2>&1
timeout 120 python -B "<H>/rest_call.py" "<FSCR>" /crmRestApi/resources/11.13.18.05/accounts/<PNUM>/child/PrimaryAddress --query onlyData=true --query "fields=AddressNumber,AddressLine1,City,State,County,PostalCode,Country" --output rbA.json > rbA.log 2>&1
python -I -c "import json; print(json.load(open('rb.json'))['items']); print(json.load(open('rbA.json'))['items'])"
```
Pass (VERIFIED): one row `{PartyNumber: PNUM, OrganizationName: NAME, Type: ZCA_CUSTOMER}` and one address row with your street, city, state, county, postal code and `US` (Oracle gives it an `AddressNumber`).

## Rules and limits
1. One POST per NAME; GET before any retry. New names only; no delete.
2. Customer account, account sites, site purposes and business unit links are not made (no REST resource, VERIFIED 404). GUESS: the Create Customer page or a customer file import.
3. An address outside the geography may be refused (GUESS); use a real city.
4. Tested on one environment.

## Worked example (VERIFIED, 2026-12-07; codes only). Do not reuse these names.
| Step | Result |
|---|---|
| Name check | `GAPFILL_AB_AR14_CUST1`: found 0 |
| Try 1 | address with `Address1`: HTTP 400 Invalid attribute "Address1", nothing created |
| Try 2 | `AddressLine1`, DALLAS TX 75201: HTTP 201, party number 133379, ZCA_CUSTOMER |
| Read back | party row as sent; address row DALLAS, TX, DALLAS, 75201, US with an address number: PASS |
