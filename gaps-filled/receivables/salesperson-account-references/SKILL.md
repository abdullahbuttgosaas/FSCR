---
skill_id: "gosaas.gap-fills.receivables.salesperson-account-references"
name: "Manage Salesperson Account References: add reference accounts for a salesperson by REST (GoSaaS gap fill, written, NOT tested: unsafe)"
description: "How to add a salesperson's reference accounts (receivables, revenue, freight account combinations per business unit) through REST fscmRestApi salespersonReferenceAccounts. NOT loaded: it needs an existing salesperson, so a test would change a real person's accounting. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 14, 2026-12-07. Written from live read-only REST checks; never posted. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables)"
task_code: "AR_MANAGE_SALESPERSON_ACCOUNT_REFERENCES"
task_name: "Manage Salesperson Account References"
dataloader_import_mode: "REST"
type: "import"
owner_team: "GoSaaS"
version: "1.0.0"
status_note: "written (unsafe to test)"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "gosaas revenue-management/scripts/rest_call.py"
  - "an existing salesperson (resource with a salesperson role in the business unit's set)"
side_effects:
  - "A POST would make the transactions credited to that salesperson in that business unit use the given accounts (AutoAccounting can take accounts from the salesperson). Not run."
---

# Manage Salesperson Account References (GoSaaS gap fill, written only)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog marks this task CSV flag N (VERIFIED: no CSV export is made). Labels: **VERIFIED** = seen live read-only (2026-12-07) · **GUESS** = not run. **Nothing was posted.**

## What it is
Salesperson account references give a salesperson default receivable, revenue and freight accounts per business unit; AutoAccounting can build transaction accounts from them. REST (VERIFIED, `describe` and GET): `/fscmRestApi/resources/11.13.18.05/salespersonReferenceAccounts`, 0 rows in the test environment. Attributes: `SalespersonId` (mandatory), `SalespersonNumber`, `SalespersonName`, `SalespersonSet`, `BusinessUnit`, `Ledger`, `ReceivablesAccountCombination`, `FreightAccountCombination`, `RevenueAccountCombination`, plus read-only status and dates; child `RefAccountBusinessUnitVA` (business unit list).

## Why it was not tested (unsafe)
1. A reference account belongs to an existing salesperson. No salesperson REST resource was found (`salespersons`, `receivablesSalespersons`, crm `salesPersons`, `salesCreditSalespersons`, `resourceSalesRepresentatives`: HTTP 404), so a test salesperson cannot be made here by REST; a salesperson is a person resource (an HR person record: permanent).
2. Adding accounts to someone else's salesperson changes how their transactions are accounted in that business unit. Rule used: changing an existing record (or a shared setting) is unsafe; written, not posted.
What would make it safe: a test salesperson the owner creates on the page (Manage Salespersons), and the owner's approval.

## Placeholders
```text
FSCR = the FSCR root folder (read only); H = <GAPS>/revenue-management/scripts; RUN = a new work folder outside FSCR and git
SPID = the salesperson id; BU = business unit name; REC, REV, FRT = account combinations as segment strings (e.g. 101-10-1210-000-000)
```

## Step 1. Read (VERIFIED, safe)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; timeout 120 python -B "<H>/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/salespersonReferenceAccounts --query onlyData=true --query limit=50 --query "fields=SalespersonId,SalespersonNumber,BusinessUnit,ReceivablesAccountCombination,RevenueAccountCombination,FreightAccountCombination" --output before.json > before.log 2>&1
python -I -c "import json; print(len(json.load(open('before.json'))['items']), 'reference rows')"
```
Do not print `SalespersonName` (it is a person's name).

## Step 2. Create (GUESS, only with the owner's approval and a test salesperson)
Body (GUESS shape, from `describe`): `{"SalespersonId": <SPID>, "BusinessUnit": "<BU>", "ReceivablesAccountCombination": "<REC>", "RevenueAccountCombination": "<REV>", "FreightAccountCombination": "<FRT>"}`; POST once to the same resource; GET again before any retry.

## Step 3. Read back (GUESS)
Step 1 with `q=SalespersonId=<SPID>`: one row for BU with the three accounts.

## Rules and limits
1. Never post for a real person's salesperson record without the owner's written approval.
2. Every create detail is GUESS; tested only read-only on one environment.
