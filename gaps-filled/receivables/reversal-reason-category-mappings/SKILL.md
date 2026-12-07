---
skill_id: "gosaas.gap-fills.receivables.reversal-reason-category-mappings"
name: "Manage Receivables Reversal Reason to Category Mappings: add one new disabled mapping by FSM CSV (GoSaaS gap fill)"
description: "Adds ONE new DISABLED mapping of a reversal reason code to a reversal category for one payment standard through the task's FSM CSV import. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 09, 2026-12-07. Written and tested live on one test environment. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables)"
task_code: "ORA_AR_MANAGE_RECEIVABLES_REVERSAL_REASON_TO_CATEGORY_MAPPING"
task_name: "Manage Receivables Reversal Reason to Category Mappings"
dataloader_import_mode: "FSM"
type: "import"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "gosaas receivables/scripts (build_fsm_package.py, compare_fsm_exports.py) and revenue-management/scripts/read_import_log.py"
side_effects:
  - "One CSV import that adds one mapping row. A test loads it DISABLED (EnableFlag N) with a reason code no bank file uses, so no receipt reversal is affected. There is no delete by CSV: plan as if the record stays."
---

# Manage Receivables Reversal Reason to Category Mappings (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog only routes this task (CSV flag Y). This skill runs FSCR's scripts in place and edits no FSCR file.
> Labels: **VERIFIED** = seen live (2026-12-07) · **GUESS** = not run live.

## What it is and when to use
When a bank file (lockbox or bank statement) reports a returned or reversed receipt, it carries a reversal reason code defined by a payment standard (for example ISO 20022). This task maps each such reason code to a Receivables reversal category (for example NSF = non-sufficient funds), so the receipt is reversed with the right category. GUESS: the meaning above is from the task name and the column names; Oracle's guide page was not reachable in our run.

The package (VERIFIED) is one CSV, `ORA_AR_REVERSAL_REASONS.csv`, with 4 columns: `ReversalReasonCode`, `ReversalCategory`, `PaymentStandard`, `EnableFlag`. VERIFIED: the export was empty on the test environment (no mapping yet); after the test it lists the new row.

Use it to add a mapping. Do not use it to change an existing mapping (a row with an existing reason code and payment standard would update it; GUESS for the exact key).

## Values (read before building)
- `PaymentStandard`: `ISO20022` was accepted and stored (VERIFIED). Others: GUESS.
- `ReversalCategory`: `NSF` was accepted and stored (VERIFIED). Other Receivables reversal categories (GUESS): `REV` (reverse payment), `STOP` (stop payment).
- `ReversalReasonCode`: free text was accepted (VERIFIED: an own `PREFIX` code). For real use, take the code from the payment standard's own list (for ISO 20022 for example `AC04`, `AM04`; GUESS). **For a test use an own PREFIX code**: no bank file sends it, so the mapping can never be used.
- `EnableFlag`: `N` for a test (VERIFIED stored as N).
- The import did not check the reason code or the category against a lookup in our run (VERIFIED: an own code was accepted). So a typing error is NOT caught by Oracle: check the values yourself.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and the filled-in core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder
S      = <GAPS>/receivables/scripts
H      = <GAPS>/revenue-management/scripts
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (absolute path). Create it first: mkdir -p "<RUN>"
PREFIX = your test prefix, e.g. GAPFILL_XX_
CODE   = new reason code = PREFIX + short name (upper case, digits, _), not in the export
```
Do not reuse the names of the worked example. Replace every `<...>` before you run a block.

## Shell, logs and sign-in (read first)
- Start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...`). Shell variables do not survive between tool calls.
- FSCR scripts: full path and `python -B`. Helpers and one-liners: `python -I`.
- Read the import log **only** with `python -I "<H>/read_import_log.py" "<RUN>/import_result"`. Never print the import log, the metadata XML or FSCR's `.out` files whole: they hold the environment name and a user name. Never copy FSCR's output file names (they start with the environment name).
- If an export makes no ZIP (dropped connection, `WinError 10060`), run it again into a NEW folder (read only) and use that folder in every later command.
- Sign-in: on HTTP 401/403 or a hang, stop and run `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page), then carry on.

## Prerequisites
None for a test: the reason code is your own text, and the category and payment standard are fixed values (see Values). Real mappings need the bank's reason code list.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_AR_MANAGE_RECEIVABLES_REVERSAL_REASON_TO_CATEGORY_MAPPING --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.out" 2>&1
python -I -c "import sys,zipfile,glob,io,csv; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); R=list(csv.DictReader(io.TextIOWrapper(zipfile.ZipFile(z[0]).open('ORA_AR_REVERSAL_REASONS.csv'),encoding='utf-8-sig'))) if z else []; print(len(R),'rows'); [print(r['ReversalReasonCode'],r['ReversalCategory'],r['PaymentStandard'],r['EnableFlag']) for r in R]" "<RUN>/exp1"
```
VERIFIED: 0 rows on the first run; later runs list the earlier test rows, so your counts differ from the worked example (for example 1 -> 2). CODE must not be listed.

## Step 2. Build (offline)
Write `<RUN>/rows.json`:
```json
{"ORA_AR_REVERSAL_REASONS.csv": [{"ReversalReasonCode": "<CODE>", "ReversalCategory": "NSF", "PaymentStandard": "ISO20022", "EnableFlag": "N"}]}
```
```bash
export PYTHONUTF8=1
cd "<RUN>"; python -I "<S>/build_fsm_package.py" --export exp1/*.zip --rows rows.json --prefix <PREFIX> --out "<RUN>/new.zip"
```
Success (VERIFIED): `wrote new.zip {'ORA_AR_REVERSAL_REASONS.csv': 1}`.

## Step 3. Import ONCE
Approval: the person must approve the environment, the task and CODE before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_AR_MANAGE_RECEIVABLES_REVERSAL_REASON_TO_CATEGORY_MAPPING --task-name "Manage Receivables Reversal Reason to Category Mappings" --zip-file "<RUN>/new.zip" --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<H>/read_import_log.py" "<RUN>/import_result"
```
- `--zip-file` must be an absolute path. Write down the ProcessId. Success (VERIFIED): `Business object: Receivables Reversal Reason. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed`, `IMPORT: PASS`.
- `IMPORT: FAIL (found 0 process logs ...)` after a ProcessId = the connection dropped while waiting; the import still runs. **Never import again.** Wait 2 minutes, then fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_AR_MANAGE_RECEIVABLES_REVERSAL_REASON_TO_CATEGORY_MAPPING --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt" > "<RUN>/recover.out" 2>&1` and read it with the `read_import_log.py` line.

## Step 4. Read back
Export again (Step 1's first line with `exp1` replaced by `exp2`). Check the ZIP exists first: `ls "<RUN>"/exp2/*.zip`. If there is none (a dropped connection makes no ZIP and may print no error; seen in a fresh test), run the export again into a NEW folder (for example `exp2b`) and use that folder name in the compare below. Then:
```bash
export PYTHONUTF8=1
cd "<RUN>"; python -I "<S>/compare_fsm_exports.py" exp1/*.zip exp2/*.zip --prefix <PREFIX>
```
Pass (VERIFIED) = `ORA_AR_REVERSAL_REASONS.csv: ... added 1, removed or changed 0` with your row (`EnableFlag: N`, `PaymentStandard: ISO20022`, `ReversalCategory: NSF`) and `RESULT: only prefix rows added, nothing removed or changed`. No REST resource is known for this object (the reversal lookups were not visible by REST `standardLookups`, VERIFIED); the export compare is the proof.

## Rules and limits
1. A test loads `EnableFlag N` and an own PREFIX reason code only.
2. New codes only; never resend an existing mapping row with other values. There is no delete by CSV.
3. Only `NSF` + `ISO20022` are tested; other categories and standards are GUESS. Tested on one environment.

## Worked example (VERIFIED, 2026-12-07; codes and ProcessIds only). Do not reuse these names.
| Step | Result |
|---|---|
| Before | 0 rows |
| Import | `GAPFILL_AB_AR9_RR1`, NSF, ISO20022, EnableFlag N: ProcessId 100004744564069; 1 row processed, 0 failed |
| Read back | 0 -> 1 row, added 1, removed or changed 0: RESULT PASS |
