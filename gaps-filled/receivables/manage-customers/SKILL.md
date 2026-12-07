---
skill_id: "gosaas.gap-fills.receivables.manage-customers"
name: "Manage Customers: change one field of your own test customer by CRM REST (GoSaaS gap fill)"
description: "Finds a customer organization by name through REST crmRestApi accounts, changes one simple field (Comments) of YOUR OWN test customer with one PATCH, and reads it back. The task has no FSM CSV route; customer accounts and sites are not reachable by REST. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 14, 2026-12-07. Written and tested live on one test environment. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables)"
task_code: "AR_MANAGE_CUSTOMERS"
task_name: "Manage Customers"
dataloader_import_mode: "REST"
type: "import"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "gosaas revenue-management/scripts/rest_call.py"
  - "a test customer made with the gap skill create-customer (name starting with your PREFIX)"
side_effects:
  - "One REST PATCH that changes the Comments field of one customer organization whose name starts with your PREFIX. Never run it on a customer you did not create."
---

# Manage Customers (GoSaaS gap fill, REST)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog marks this task CSV flag N (VERIFIED: no CSV export is made). This skill uses FSCR's REST client in place and edits no FSCR file.
> Labels: **VERIFIED** = seen live (2026-12-07) · **GUESS** = not run live.

## What it is and what this skill covers
Manage Customers is where customers (party, account, sites) are searched and changed. By REST (VERIFIED):
- `crmRestApi accounts` GET finds the customer party by name; PATCH on `accounts/<party number>` changes its fields (here `Comments`).
- Customer accounts and account sites have no REST resource here (`customerAccounts`, `receivablesCustomerAccounts`: HTTP 404), so account-level changes (profile class, payment terms, site purposes) stay on the page.

**Own records only:** this skill changes a customer only if its name starts with your PREFIX. A test never changes a real customer.

## Placeholders
```text
FSCR   = the FSCR root folder (read only)
GAPS   = the gaps-filled folder
H      = <GAPS>/revenue-management/scripts
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo (absolute path). Create it first: mkdir -p "<RUN>"
PREFIX = your test prefix, e.g. GAPFILL_XX_
NAME   = the name of YOUR test customer (starts with PREFIX), e.g. made by the gap skill create-customer
TEXT   = the new Comments text, e.g. "<PREFIX> test change"
```
Write the paths out in every block. Replace every `<...>`.

## Shell and sign-in (read first)
- Start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`; paths as `E:/...`; `rest_call.py` with `python -B`, one-liners with `python -I`.
- Never print tokens, the server address or user names. Always pass named `fields`.
- Sign-in: on HTTP 401/403 run `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1`, then carry on.

## Prerequisites
A test customer of your own. If you have none, make one with the gap skill `create-customer` first.

## Step 1. Find your customer (read only)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; timeout 120 python -B "<H>/rest_call.py" "<FSCR>" /crmRestApi/resources/11.13.18.05/accounts --query "q=OrganizationName='<NAME>'" --query onlyData=true --query "fields=PartyNumber,OrganizationName,Type,Comments" --output before.json > before.log 2>&1
python -I -c "import json,sys; it=json.load(open('before.json'))['items']; print(len(it), it); sys.exit(0 if len(it)==1 and it[0]['OrganizationName'].startswith(sys.argv[1]) else 'STOP: need exactly one customer whose name starts with PREFIX')" <PREFIX>
```
If the check fails with a file error, read the status with `grep -oE "HTTP [0-9]{3}.{0,200}" before.log` (401/403: sign in). Expect exactly one row (VERIFIED: `Type ZCA_CUSTOMER`). Write down its `PartyNumber` (PNUM) and the old `Comments` (`None` for a new customer; a customer used by an earlier test keeps that test's text). TEXT must differ from the old `Comments`, or the read-back proves nothing.

## Step 2. Change one field (one PATCH)
Approval: the person must approve the environment, NAME and TEXT (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I -c "import json,sys; json.dump({'Comments': sys.argv[1]}, open('patch.json','w'))" "<TEXT>"
timeout 120 python -B "<H>/rest_call.py" "<FSCR>" /crmRestApi/resources/11.13.18.05/accounts/$(python -I -c "import json; print(json.load(open('before.json'))['items'][0]['PartyNumber'])") --method PATCH --body-file patch.json --output patch_out.json > patch.log 2>&1
grep -oE "HTTP [0-9]{3}.{0,200}" patch.log | head -1
```
The party number is read from `before.json` (no copy by hand). Success (VERIFIED): `HTTP 200`. A PATCH sends only the fields in the body; other fields stay as they were.

## Step 3. Read back
Run Step 1 again with `before` replaced by `after` in all three places (`--output`, the `.log` name and the `json.load` in the check). Pass (VERIFIED): the same one row (same PartyNumber, name and type) with `Comments` = TEXT.

## Rules and limits
1. Own records only (name starts with PREFIX; Step 1 stops otherwise).
2. One field per test. Other fields (addresses, contact points) are GUESS: they are child resources (`Address`, `ContactPoint`) with their own PATCH.
3. Account and site changes are not reachable by REST (VERIFIED 404). Tested on one environment.

## Worked example (VERIFIED, 2026-12-07; codes only). Do not reuse these names.
| Step | Result |
|---|---|
| Find | `GAPFILL_AB_AR14_CUST1`, party 133379, ZCA_CUSTOMER, Comments None |
| PATCH | `Comments` = "GAPFILL_AB_ test change by Manage Customers skill": HTTP 200 |
| Read back | same row, Comments changed: PASS |
