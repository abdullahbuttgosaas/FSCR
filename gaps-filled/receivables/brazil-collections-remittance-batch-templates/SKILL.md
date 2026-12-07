---
skill_id: "gosaas.gap-fills.receivables.brazil-collections-remittance-batch-templates"
name: "Manage Collections Remittance Batch Templates for Brazil: create a remittance batch template by FSM CSV (GoSaaS gap fill, written, NOT tested)"
description: "How the task's FSM CSV package is built for a Brazilian collection remittance batch template (selection criteria plus the bank accounts it sends to). NOT loaded: a template needs a Brazilian receipt method and bank account, which the test environment does not have. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 16, 2026-12-07. Written from a live read-only export; never imported. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables, Brazil)"
task_code: "ORA_JL_MANAGE_COLLECTIONS_REMITTANCE_BATCH_TEMPLATES_FOR_BRAZIL"
task_name: "Manage Collections Remittance Batch Templates for Brazil"
dataloader_import_mode: "FSM"
type: "import"
owner_team: "GoSaaS"
version: "1.0.0"
status_note: "written (not tested: needs a Brazilian receipt method and bank account)"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "gosaas receivables/scripts (build_fsm_package.py, compare_fsm_exports.py) and revenue-management/scripts/read_import_log.py"
  - "a business unit, an own Brazilian receipt method (gap skill brazil-global-receipt-methods) on a Brazilian bank account, bank instructions (task Manage Bank Instructions for Brazil; gap card brazil-bank-instructions is failed, no CSV row loaded yet)"
side_effects:
  - "An import adds one new template (by name). It is used only when someone runs a remittance batch with it. Not run."
---

# Manage Collections Remittance Batch Templates for Brazil (GoSaaS gap fill, written only)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog only routes this task (CSV flag Y). This skill runs FSCR's scripts in place and edits no FSCR file.
> Labels: **VERIFIED** = seen live in a read-only export (2026-12-07) · **GUESS** = not run live. **Nothing was imported.**

## What it is
A remittance batch template saves the criteria for a Brazilian collection remittance batch (business unit, receipt method, transaction dates, due dates, amounts, customers, transaction type) and the bank accounts with their split (percentage distribution, limits, bank instructions, portfolio).
Export (VERIFIED, service `ConfigCollDocService`, 0 rows in the test environment), two files:
- `ORA_JL_BR_AR_COLLECTIONS_REMITTANCE_TEMPLATE.csv`: `Name` (template name, the key, GUESS), `TemplateDescription`, `ActiveFlag`, `BusinessUnit`, `ReceiptMethodName`, `SetCode`, `SelectionType`, `BorderoType`, `RemittanceDate`, `SelectionDate`, `InitialDueDate`/`FinalDueDate`, `InitialTrxDate`/`FinalTrxDate`, `InitialTrxAmount`/`FinalTrxAmount`, `InitialTrxNumber`/`FinalTrxNumber`, `InitialCustomerNumber`/`FinalCustomerNumber`, `CustTrxTypeIdDsp`, `DueDateDaysRange`, `StartDueDay`, `DueDateBreakFlag`, and others.
- `ORA_JL_BR_AR_BRAZILIAN_COLLECTIONS_REMIT_BATCH_BANK_ACCOUNTS.csv`: parent key `ORA_JL_BR_AR_COLLECTIONS_REMITTANCE_TEMPLATE.Name`, `BankName1`, `BankBranchName1`, `BankAccountNum1`, `BankAccountName`, `BankInstructionCode1`, `BankInstructionCode2`, `PortfolioCode`, `PercentageDistribution`, min/max document and remittance amounts, `BankChargeAmount`.

## Why it was not tested
The template must name a receipt method set up for Brazilian collection and a Brazilian bank account. The test environment has neither (VERIFIED: no Brazilian bank before this sitting; the test bank `GAPFILL_AB_AR16_BRBK1` has no branch or account; the Brazilian receipt method export is empty). A template on a real US receipt method would be refused or meaningless (GUESS). Build the chain first (see depends_on), then this is a new own record and safe.

## Placeholders
```text
FSCR, GAPS, RUN = as in other gap skills; PREFIX = your test prefix
NAME = template name with PREFIX; BU = business unit; RM = own Brazilian receipt method
BANK, BRANCH, ACCTNUM, ACCTNAME = its Brazilian bank account; INS1 = a bank instruction code; PORT = portfolio code
```

## Step 1. Read-only export (VERIFIED)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_JL_MANAGE_COLLECTIONS_REMITTANCE_BATCH_TEMPLATES_FOR_BRAZIL --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.out" 2>&1
```
Print only file names and row counts; check NAME is not there.

## Step 2. Build (GUESS values)
`rows.json` with one row per file: template `{"Name":"<NAME>","TemplateDescription":"<NAME> test","ActiveFlag":"Y","BusinessUnit":"<BU>","ReceiptMethodName":"<RM>","SelectionType":"<code>"}` and bank account `{"ORA_JL_BR_AR_COLLECTIONS_REMITTANCE_TEMPLATE.Name":"<NAME>","BankName1":"<BANK>","BankBranchName1":"<BRANCH>","BankAccountNum1":"<ACCTNUM>","BankAccountName":"<ACCTNAME>","BankInstructionCode1":"<INS1>","PortfolioCode":"<PORT>","PercentageDistribution":"100"}`; then `build_fsm_package.py --export <zip> --rows rows.json --prefix <PREFIX> --out "<RUN>/new.zip"`.

## Step 3. Import and read back (GUESS)
Import with FSCR `import_setup_task_csv.py` (task name "Manage Collections Remittance Batch Templates for Brazil"), read the log with `read_import_log.py`, export again and compare: one added template and one added bank account row.

## Rules and limits
1. New template names only (PREFIX); the name is the key, an existing name would be updated (GUESS).
2. Flag columns may need their boolean twins filled (see gap card brazil-bank-instructions, JBO-27020).
3. Every import detail is GUESS.
