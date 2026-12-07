---
skill_id: "gosaas.gap-fills.receivables.revenue-policies"
name: "Manage Revenue Policies: change the revenue policy of one business unit by FSM CSV (GoSaaS gap fill, written, NOT tested: unsafe)"
description: "How the task's FSM CSV package is built to change the revenue policy of one business unit. NOT loaded: revenue policies live in the Receivables system options row of each business unit; a test can only overwrite a live business unit's options. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 14, 2026-12-07. Written from a live read-only export; never imported. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables)"
task_code: "AR_MANAGE_REVENUE_POLICIES"
task_name: "Manage Revenue Policies"
dataloader_import_mode: "FSM"
type: "import"
owner_team: "GoSaaS"
version: "1.0.0"
status_note: "written (unsafe to test)"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "gosaas receivables/scripts (build_fsm_package.py, compare_fsm_exports.py) and revenue-management/scripts/read_import_log.py"
side_effects:
  - "An import would change the revenue policy (credit classification and contingency settings) used by every revenue contingency decision in that business unit. Not run."
---

# Manage Revenue Policies (GoSaaS gap fill, written only)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog only routes this task (CSV flag Y). This skill runs FSCR's scripts in place and edits no FSCR file.
> Labels: **VERIFIED** = seen live in a read-only export (2026-12-07) · **GUESS** = not run live. **Nothing in this skill was imported.**

## What it is
Revenue policies (for example the standard refund policy days, payment term threshold days and the credit classifications that put invoices on hold for revenue) are part of the Receivables system options of each business unit. VERIFIED: one CSV `AR_SYSTEM_OPTIONS.csv` (202 columns: `BUName` and every system option, including accounting flexfield segment columns) with one row per business unit (19 rows in the test environment).

## Why it was not tested (unsafe)
Each row is the live system options of a real business unit; the CSV merges by business unit, so a test row would overwrite that unit's options (all 202 columns travel together). A new row needs a new business unit (a permanent object of another task). Rule used: a task that overwrites an existing record is unsafe; written, not loaded.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and the filled-in core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder
S      = <GAPS>/receivables/scripts
H      = <GAPS>/revenue-management/scripts
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo (absolute path). Create it first: mkdir -p "<RUN>"
PREFIX = your test prefix, e.g. GAPFILL_XX_ (the builder needs it even for a changed existing row)
```

## Shell, logs and sign-in
- Start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`; paths as `E:/...`; FSCR scripts with `python -B`, helpers with `python -I`.
- Read an import log **only** with `python -I "<H>/read_import_log.py" "<RUN>/import_result"`. Never print the import log, FSCR's `.out` files or output file names (they hold the environment name and a user name).
- Sign-in: on HTTP 401/403 run `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page).

## Step 1. Read-only export (VERIFIED, safe)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code "AR_MANAGE_REVENUE_POLICIES" --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.out" 2>&1
python -I "<S>/inspect_export.py" "<RUN>"/exp1/*.zip --rows 1 | cut -c1-400
```
VERIFIED: `AR_SYSTEM_OPTIONS.csv: 19 rows, 202 columns`, one per business unit (names not printed here).
Keep the export: it is the only record of the old values.

## Step 2. Build (GUESS: never imported)
Copy the row of the chosen business unit from the export, change only the revenue policy columns to be set, keep every other column exactly as exported (account segment columns are multi-line values: copy them unchanged).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I "<S>/build_fsm_package.py" --export exp1/*.zip --rows rows.json --prefix <PREFIX> --out "<RUN>/new.zip"
```
(`build_fsm_package.py` writes only rows whose key starts with PREFIX unless a row is marked `"_parent_unchanged": true`; a changed existing row needs the owner to adapt the builder call, GUESS.)

## Step 3. Import (only with the owner's written approval; GUESS)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code "AR_MANAGE_REVENUE_POLICIES" --task-name "Manage Revenue Policies" --zip-file "<RUN>/new.zip" --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
python -I "<H>/read_import_log.py" "<RUN>/import_result"
```
Import once. On `IMPORT: FAIL (found 0 process logs ...)` after a ProcessId never import again; wait 2 minutes and read back.

## Step 4. Read back (GUESS)
Export again into `exp2` and compare: `python -I "<S>/compare_fsm_exports.py" exp1/*.zip exp2/*.zip --prefix <PREFIX>`. For a changed row expect `removed or changed 1` on that file only.

## Rules and limits
1. Never run Step 3 without the owner's written approval naming the environment and the exact change.
2. Keep the export to put the old values back by a second import (GUESS). Only the owner of the business unit may approve.
3. Nothing here was imported; every import detail is GUESS. Next step: a test environment that can be thrown away, or a person's go-ahead.
