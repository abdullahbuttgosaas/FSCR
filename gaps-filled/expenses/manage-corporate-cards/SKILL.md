---
skill_id: "gosaas.gap-fills.expenses.manage-corporate-cards"
name: "Manage Corporate Cards (GoSaaS gap fill, route checks only)"
description: "Read-only checks for corporate cards: the task has no CSV (flag N) and the only REST resource is read only. Cards are made when a card issuer's transaction file is uploaded and processed for a card program. This skill does NOT create a card: it proves the blockers and lists what a person must provide. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Expenses batch 07, 2026-11-30. Checks run live on one test environment. NOT official FSCR."
task_code: "EXM_MANAGE_CORPORATE_CARDS"
task_name: "Manage Corporate Cards"
offering: "Financials (Expenses)"
dataloader_import_mode: "none (file upload + scheduled process, GUESS)"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "core.fusion-api.rest-api-client"
  - "shared.setup-export.task-level-export"
  - "gosaas.gap-fills.expenses.manage-corporate-card-programs (an own card program: FAILED on the test environment)"
side_effects:
  - "Read only. Nothing is created."
---

# Manage Corporate Cards (GoSaaS gap fill, route checks only)

> **Added by GoSaaS, not part of official FSCR.** Status: **failed** (no load route the test user can run). This file holds the read-only checks and the next step.
> Labels: **VERIFIED** = seen in our live check (2026-11-30) · **GUESS** = judgment, not tested.

## What it is
A corporate card links a card number to a person, a card program and a company account. VERIFIED: the task's own export is refused (`CSVExportImportSupportedFlag: N`, no ZIP), and the only card REST resource, `expenseCreditCardTransactions`, allows GET only (its `describe` lists only `get` for collection and item). GUESS (Oracle's guides): cards are created when the card issuer's transaction file is uploaded to the Expenses import account and the process "Upload Corporate Card Transactions" runs; new card numbers are matched to people by the employee matching rules of the card program.

## Placeholders
```text
FSCR = the FSCR root folder (read only). GAPS = the gaps-filled folder (holds common-features\scripts\rest_call.py).
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo. Create it FIRST: mkdir -p "<RUN>"
```
Start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`; write paths as `E:/...`. Never print tokens, the server address or user names; never print card numbers or REST answers whole.

## Check 1. The task has no CSV (read only)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code EXM_MANAGE_CORPORATE_CARDS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/own_task_export" > "<RUN>/own_task_export.out" 2>&1
python -I -c "import sys,glob; print('ZIP written' if glob.glob(sys.argv[1]+'/*.zip') else 'NO ZIP (expected: do not retry)')" "<RUN>/own_task_export"
grep -o "CSVExportImportSupportedFlag: N" "<RUN>/own_task_export.out"
```
Expect (VERIFIED): `NO ZIP (expected: do not retry)` and `CSVExportImportSupportedFlag: N`.

## Check 2. The card REST resource is read only
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/expenseCreditCardTransactions/describe --no-open-browser --output "<RUN>/cct_describe.json" > "<RUN>/cct_describe.out" 2>&1; echo "rc=$?"
python -I -c "
import json,sys; d=json.load(open(sys.argv[1]))
for n,r in d.get('Resources',{}).items(): print(n, sorted({(p,a.get('method')) for p in ('collection','item') for a in r.get(p,{}).get('actions',[]) or []}))
" "<RUN>/cct_describe.json"
```
Expect (VERIFIED): `rc=0` and `expenseCreditCardTransactions [('collection', 'GET'), ('item', 'GET')]`: no POST. Do not add `onlyData=true` to a `describe` call (HTTP 400: VERIFIED). Other names tried (VERIFIED HTTP 404): `expenseCorporateCards`, `corporateCards`, `expenseCreditCards`, `expenseCards`, `expenseCardholders`, `expenseCorporateCardholders`.

## Why it stops (failed, 2026-11-30)
1. A test card needs an **own card program** (a card in a real program would show to that program's people and payables). The own card program could not be made: the import refuses every program with `You must provide a value for the Card Issuer Site attribute` (skill `manage-corporate-card-programs`, status failed, 4 tries).
2. The file route needs an upload to the Expenses import account. File upload by REST (`uploadFileToUcm`) is refused for the test user (HTTP 400 with an empty answer: seen in the Sourcing gap fill, 3 tries plus 2 probes, 2026-11-30).
3. The issuer transaction file has the issuer's own layout (not an FBDI template): GUESS.

## Next step (for a person)
1. Create one test card issuer on the page (PREFIX name; issuer site name with no trailing space), then rerun `manage-corporate-card-programs` to make an own test program.
2. Ask the admin to allow `uploadFileToUcm` for the test user, or a person uploads one test transaction file for the own program on the page.
3. Then write the load steps here (upload, process, read back by `expenseCreditCardTransactions` GET) and test them with a fresh tester.

## Rules
Never load a card into an existing (real) card program, never use a real card number, never change a person's card.
