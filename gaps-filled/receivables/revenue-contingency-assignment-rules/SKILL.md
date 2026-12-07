---
skill_id: "gosaas.gap-fills.receivables.revenue-contingency-assignment-rules"
name: "Manage Revenue Contingency Assignment Rules: add a new rule set with one disabled rule by FSM CSV (GoSaaS gap fill)"
description: "Adds ONE new query group (rule set) with ONE DISABLED query (rule) under the seeded Receivables revenue contingency rule context through the task's FSM CSV import; the context row is sent unchanged. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 10, 2026-12-07. Written and tested live on one test environment. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables)"
task_code: "AR_MANAGE_REVENUE_CONTINGENCY_ASSIGNMENT_RULES"
task_name: "Manage Revenue Contingency Assignment Rules"
dataloader_import_mode: "FSM"
type: "import"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "this skill's scripts/rule_rows.py; gosaas receivables/scripts (build_fsm_package.py, compare_fsm_exports.py) and revenue-management/scripts/read_import_log.py"
side_effects:
  - "One CSV import that adds a rule set and one rule under the seeded context AR_REVENUE_DEFERRAL_REASONS (the seeded context row goes in unchanged). A test loads the rule DISABLED (EnabledFlag N) with no conditions and no result, so no transaction gets a contingency from it. There is no delete by CSV: plan as if the records stay."
---

# Manage Revenue Contingency Assignment Rules (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog only routes this task (CSV flag Y). This skill runs FSCR's scripts in place and edits no FSCR file.
> Labels: **VERIFIED** = seen live (2026-12-07) · **GUESS** = not run live.

## What it is and when to use
Revenue contingency assignment rules tell Receivables which revenue contingency (for example a customer acceptance clause) to put on invoice lines that match conditions (customer, item, accounting rule and so on). They are built on Oracle's rules framework. The package (VERIFIED) has 9 CSVs keyed under one seeded rule context, `AR_REVENUE_DEFERRAL_REASONS` (application 222):
| File | Rows before | What |
|---|---:|---|
| `ORA_RECEIVABLES_REVENUE_CONTINGENCY_ASSIGNMENT_RULE.csv` | 1 | the seeded context (parent; sent unchanged) |
| `..._ATTRIBUTE.csv` | 14 | condition attributes of the context (seeded; not sent) |
| `..._CONTEXT_RESULT.csv` | 1 | the result: `CONTINGENCYID` (seeded; not sent) |
| `..._QUERY_GROUP.csv` | 0 | rule sets (NEW row); later runs list earlier test rows |
| `..._QUERY.csv` | 0 | rules of a rule set (NEW row, disabled) |
| `..._QUERY_DEFAULT_RESULT.csv`, `..._ENTITY_REFERENCE.csv`, `..._ENTITY_ATTRIBUTE_REFERENCE.csv` | 0 | not used |
VERIFIED: Oracle fills the rule's `SelectStatement` itself (a placeholder query) when it is sent empty. Conditions and the contingency result of a rule are not in this package's columns (GUESS: they are set on the page); this skill makes an empty, disabled rule in a new rule set.

Use it to add a rule set and a rule shell. Do not use it to change the seeded context or someone's rules.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and the filled-in core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder
S      = <GAPS>/receivables/scripts
H      = <GAPS>/revenue-management/scripts
K      = <GAPS>/receivables/revenue-contingency-assignment-rules/scripts
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (absolute path). Create it first: mkdir -p "<RUN>"
PREFIX = your test prefix, e.g. GAPFILL_XX_
GROUP  = new rule set name = PREFIX + short name
QUERY  = new rule name = PREFIX + short name
```
Do not reuse the names of the worked example. Replace every `<...>` before you run a block.

## Shell, logs and sign-in (read first)
- Start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...`). Shell variables do not survive between tool calls.
- FSCR scripts: full path and `python -B`. Helpers and one-liners: `python -I`.
- Read the import log **only** with `python -I "<H>/read_import_log.py" "<RUN>/import_result"`. Never print the import log, the metadata XML, FSCR's `.out` files or FSCR's output file names: they hold the environment name and a user name.
- If an export makes no ZIP (dropped connection, `WinError 10060`, seen on this task), run it again into a NEW folder and use that folder name in every later command.
- Sign-in: on HTTP 401/403 or a hang, stop and run `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page), then carry on.

## Prerequisites
None for a test (the rule set and rule are new; the seeded context exists in every environment with Receivables, VERIFIED here). A real rule also needs a revenue contingency (task Manage Revenue Contingencies; gap skill `revenue-contingencies`) and its conditions (GUESS: on the page).

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code AR_MANAGE_REVENUE_CONTINGENCY_ASSIGNMENT_RULES --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP count', len(z)); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/exp1"
```
Expect `ZIP count 1` (else run again into a new folder).

## Step 2. Build (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I "<K>/rule_rows.py" exp1/unz <GROUP> <QUERY> <PREFIX> rows.json
python -I "<S>/build_fsm_package.py" --export exp1/*.zip --rows rows.json --prefix <PREFIX> --out "<RUN>/new.zip"
```
Success (VERIFIED): `context AR_REVENUE_DEFERRAL_REASONS (unchanged), groups before N, queries before N; wrote rows.json` and `wrote new.zip` with 1 row in each of the 3 files (`..._RULE.csv`, `..._QUERY_GROUP.csv`, `..._QUERY.csv`). `rule_rows.py` stops if GROUP or QUERY already exists, or if the export does not hold exactly 1 context row.

## Step 3. Import ONCE
Approval: the person must approve the environment, the task, GROUP and QUERY before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code AR_MANAGE_REVENUE_CONTINGENCY_ASSIGNMENT_RULES --task-name "Manage Revenue Contingency Assignment Rules" --zip-file "<RUN>/new.zip" --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<H>/read_import_log.py" "<RUN>/import_result"
```
- `--zip-file` must be an absolute path. Write down the ProcessId. Success (VERIFIED): `Business object: Receivables Revenue Contingency Assignment ... Completed successfully` lines (our log reader showed 4, the fresh tester's showed all 8 objects), `Total Objects Processed: 8`, `Total Objects Failed: 0`, `IMPORT: PASS`.
- If the log shows `JBO-26041` or another generic database error after validation passed, build again with `--fill-audit` (GUESS here; not needed in our run).
- `IMPORT: FAIL (found 0 process logs ...)` after a ProcessId = the connection dropped; the import still runs. **Never import again.** Wait 2 minutes, then do Step 4.

## Step 4. Read back
Export again (Step 1 with `exp1` replaced by `exp2` everywhere, also in the `.out` name; check `ZIP count 1`), then:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I "<S>/compare_fsm_exports.py" exp1/*.zip exp2/*.zip --prefix <PREFIX> | cut -c1-300
```
Pass (VERIFIED): `..._QUERY_GROUP.csv: ... added 1, removed or changed 0` (your GROUP), `..._QUERY.csv: ... added 1, removed or changed 0` (your QUERY, `EnabledFlag: N`), `..._RULE.csv: before 1, after 1, added 0, removed or changed 0` (the seeded context unchanged), every other file `added 0, removed or changed 0`, and `RESULT: only prefix rows added, nothing removed or changed`. No REST resource is known for this object; the export compare is the proof.

## Rules and limits
1. A test loads `EnabledFlag N` only, with no conditions and no result.
2. The seeded context row goes in only unchanged (the builder checks it equals the export row); the compare must show it `removed or changed 0`.
3. New names only. There is no delete by CSV.
4. Conditions, results and default results of a rule are GUESS (not in the tested columns). Tested on one environment.

## Worked example (VERIFIED, 2026-12-07; codes and ProcessIds only). Do not reuse these names.
| Step | Result |
|---|---|
| Before | context 1 row, 14 attributes, 1 result, 0 query groups, 0 queries (first export had no ZIP: `WinError 10060`, re-run) |
| Import | group `GAPFILL_AB_AR10_QG1`, rule `GAPFILL_AB_AR10_Q1` (disabled): ProcessId 100004743593877; 8 objects processed, 0 failed |
| Read back | query group 0 -> 1, query 0 -> 1, context unchanged, all else unchanged: RESULT PASS; Oracle filled a placeholder SelectStatement |
