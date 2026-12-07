---
skill_id: "gosaas.gap-fills.receivables.brazil-global-receipt-methods"
name: "Manage Global Receipt Methods for Brazil: add Brazilian collection details to a receipt method by FSM CSV (GoSaaS gap fill, written, NOT tested)"
description: "How the task's FSM CSV package is built to add the Brazilian collection settings (bank instructions, portfolio, remittance limits, formats) to a receipt method's bank account. NOT loaded: it extends an existing receipt method, and no own Brazilian receipt method with a Brazilian bank account exists. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 16, 2026-12-07. Written from a live read-only export; never imported. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables, Brazil)"
task_code: "ORA_JL_MANAGE_GLOBAL_RECEIPT_MEHOTDS_FOR_BRAZIL"
task_name: "Manage Global Receipt Methods for Brazil"
dataloader_import_mode: "FSM"
type: "import"
owner_team: "GoSaaS"
version: "1.0.0"
status_note: "written (not tested: needs an own receipt method on a Brazilian bank account)"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "gosaas receivables/scripts (build_fsm_package.py, compare_fsm_exports.py) and revenue-management/scripts/read_import_log.py"
  - "a Brazilian bank, branch and bank account, a receipt class and a receipt method using that account; bank instructions for that bank (task Manage Bank Instructions for Brazil; its gap card brazil-bank-instructions is failed, no CSV row loaded yet)"
side_effects:
  - "An import adds Brazilian collection settings to the named receipt method's bank account; collection documents and remittances of that method then follow them. Not run."
---

# Manage Global Receipt Methods for Brazil (GoSaaS gap fill, written only)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog only routes this task (CSV flag Y). This skill runs FSCR's scripts in place and edits no FSCR file.
> Labels: **VERIFIED** = seen live in a read-only export (2026-12-07) · **GUESS** = not run live. **Nothing was imported.**

## What it is
In Brazil, a receipt method used for bank collection (cobranca) carries extra settings per bank account: bank instruction codes, portfolio code, minimum and maximum document and remittance amounts, bank charge, factoring rate, write-off tolerances and the collection and occurrence file formats.
Export (VERIFIED): one file `ORA_JL_AR_RECEIPT_METHOD.csv`, 0 rows in the test environment, service `RecvReceiptMethodService`. Columns include `Name` / `Name1` / `Name2` (receipt class, receipt method and bank account names, GUESS mapping), `BankAccountName`, `BankInstructionCode1`, `BankInstructionCode2`, `PortfolioCode`, `MinDocumentAmount`, `MaxDocumentAmount`, `MinRemittanceAmount`, `MaxRemittanceAmount`, `BankChargeAmount`, `FactoringRate`, `FactoringRatePeriod`, `WriteoffAmountTolerance`, `WriteoffPercTolerance`, `CollRemittanceMedia`, `CollFormatPgm`, `OccFileFormatPgm`, `PrintCollDocForCustFlag`, plus audit columns.

## Why it was not tested
The row extends an **existing receipt method on a Brazilian bank account**. The test environment has no Brazilian bank account and no Brazilian receipt method (VERIFIED: all 20 banks were US before this sitting; the test bank `GAPFILL_AB_AR16_BRBK1` has no branch or account). Putting the settings on a real receipt method would change how its receipts are collected. A safe test needs an own chain: Brazilian branch and bank account (gap skills under cash-management), a receipt class and receipt method on that account, then this row.

## Placeholders
```text
FSCR, GAPS, RUN = as in other gap skills (RUN outside FSCR and git)
PREFIX = your test prefix; RM = your own receipt method; RC = its receipt class; ACCT = its Brazilian bank account name
INS1, INS2 = bank instruction codes of that bank (made on the Manage Bank Instructions for Brazil page; the CSV route failed, see gap card brazil-bank-instructions); PORT = portfolio code
```

## Step 1. Read-only export (VERIFIED)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_JL_MANAGE_GLOBAL_RECEIPT_MEHOTDS_FOR_BRAZIL --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.out" 2>&1
```
Note the task code is spelled `MEHOTDS` by Oracle (VERIFIED). Expect one ZIP with `ORA_JL_AR_RECEIPT_METHOD.csv`; print only row counts.

## Step 2. Build (GUESS values)
`rows.json`: `{"ORA_JL_AR_RECEIPT_METHOD.csv":[{"Name":"<RC>","Name1":"<RM>","Name2":"<ACCT>","BankAccountName":"<ACCT>","BankInstructionCode1":"<INS1>","BankInstructionCode2":"<INS2>","PortfolioCode":"<PORT>","MinDocumentAmount":"1","MaxDocumentAmount":"100000","PrintCollDocForCustFlag":"N"}]}` then
`python -I "<GAPS>/receivables/scripts/build_fsm_package.py" --export <exp1 zip> --rows rows.json --prefix <PREFIX> --out "<RUN>/new.zip"` (RM must hold PREFIX).

## Step 3. Import and read back (GUESS)
Import with FSCR `import_setup_task_csv.py` (task name "Manage Global Receipt Methods for Brazil"), read the log with `read_import_log.py`, export again and compare: one added row for RM.

## Rules and limits
1. Only on your own receipt method (name with PREFIX); never on a real one.
2. Boolean-style columns may need both the flag and its boolean twin filled (`PrintCollDocForCustFlag` and `BooleanPrintCollDocForCustFlag`): in the sister task Bank Instructions an empty boolean twin failed with JBO-27020 (VERIFIED there).
3. Every import detail is GUESS.
