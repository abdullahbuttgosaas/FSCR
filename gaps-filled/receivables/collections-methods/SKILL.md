---
skill_id: "gosaas.gap-fills.receivables.collections-methods"
name: "Manage Collections Methods: change the collections method preference by FSM CSV (GoSaaS gap fill, written, NOT tested: unsafe)"
description: "How the task's FSM CSV package is built to change the collections method preference. NOT loaded: it changes the one global Collections preference row (set COMMON) for everyone and the old value cannot be restored by an own-record test. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 13, 2026-12-07. Written from a live read-only export; never imported. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables)"
task_code: "ORA_IEX_MANAGE_COLLECTIONS_METHODS"
task_name: "Manage Collections Methods"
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
  - "An import would change the global collections method used by every collector and every Collections process. Not run."
---

# Manage Collections Methods (GoSaaS gap fill, written only)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog only routes this task (CSV flag Y). This skill runs FSCR's scripts in place and edits no FSCR file.
> Labels: **VERIFIED** = seen live in a read-only export (2026-12-07) · **GUESS** = not run live. **Nothing in this skill was imported.**

## What it is
Collections methods (Advanced Collections or Receivables-only collections) are stored as one row of the Collections preferences. VERIFIED: one CSV `IEX_APP_PREFERENCE.csv` (12 columns: `QuestionnaireCode, SetCode, QuestionnaireVarcharValue, QuestionnaireNumberValue, QuestionnaireDateValue, BucketName, BucketSetCode`, audit) with 37 rows, all in set `COMMON`; the method row is `QuestionnaireCode IEX_COLLECTIONS_METHOD`. The task shares this file with Manage Collections Preferences (same 37 rows).

## Why it was not tested (unsafe)
There is no own record to add: every row is a fixed questionnaire code of the one `COMMON` set, so a test can only overwrite a live global setting. A new set code would first need a new reference data set (a permanent object of another task). Rule used: a task that overwrites an existing record is unsafe; written, not loaded.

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
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code "ORA_IEX_MANAGE_COLLECTIONS_METHODS" --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.out" 2>&1
python -I "<S>/inspect_export.py" "<RUN>"/exp1/*.zip --rows 1 | cut -c1-400
```
VERIFIED: `IEX_APP_PREFERENCE.csv: 37 rows` (set `COMMON`), including `IEX_COLLECTIONS_METHOD`.
Keep the export: it is the only record of the old values.

## Step 2. Build (GUESS: never imported)
Copy the `IEX_COLLECTIONS_METHOD` row from the export, change only `QuestionnaireVarcharValue` to the new method code (GUESS: read the codes from the page), and keep every other column.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I "<S>/build_fsm_package.py" --export exp1/*.zip --rows rows.json --prefix <PREFIX> --out "<RUN>/new.zip"
```
(`build_fsm_package.py` writes only rows whose key starts with PREFIX unless a row is marked `"_parent_unchanged": true`; a changed existing row needs the owner to adapt the builder call, GUESS.)

## Step 3. Import (only with the owner's written approval; GUESS)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code "ORA_IEX_MANAGE_COLLECTIONS_METHODS" --task-name "Manage Collections Methods" --zip-file "<RUN>/new.zip" --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
python -I "<H>/read_import_log.py" "<RUN>/import_result"
```
Import once. On `IMPORT: FAIL (found 0 process logs ...)` after a ProcessId never import again; wait 2 minutes and read back.

## Step 4. Read back (GUESS)
Export again into `exp2` and compare: `python -I "<S>/compare_fsm_exports.py" exp1/*.zip exp2/*.zip --prefix <PREFIX>`. For a changed row expect `removed or changed 1` on that file only.

## Rules and limits
1. Never run Step 3 without the owner's written approval naming the environment and the exact change.
2. Change one questionnaire row at a time and keep the export to put the old value back by a second import (GUESS).
3. Nothing here was imported; every import detail is GUESS. Next step: a test environment that can be thrown away, or a person's go-ahead.
