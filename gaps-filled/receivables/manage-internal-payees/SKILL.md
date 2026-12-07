---
skill_id: "gosaas.gap-fills.receivables.manage-internal-payees"
name: "Manage Internal Payees: add a new inactive internal payee with no business unit and no routing rules by FSM CSV (GoSaaS gap fill)"
description: "Adds ONE new INACTIVE funds capture internal payee, with no business unit assignment, no routing rules and no default routes, through the task's FSM CSV import. Read back by an export compare. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 11, 2026-12-07. Written and tested live on one test environment. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables / Payments)"
task_code: "IBY_MANAGE_INTERNAL_PAYEES"
task_name: "Manage Internal Payees"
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
  - "One CSV import that adds one inactive internal payee. With no business unit assignment and no routing rule it is used by no funds capture transaction. There is no delete by CSV: plan as if the record stays."
---

# Manage Internal Payees (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog only routes this task (CSV flag Y). This skill runs FSCR's scripts in place and edits no FSCR file.
> Labels: **VERIFIED** = seen live (2026-12-07) · **GUESS** = not run live.

## What it is and when to use
An internal payee is the party that receives funds in Oracle Payments funds capture (credit card and bank account transfers for Receivables). It is assigned to business units and has routing rules that pick the payment system account. The package (VERIFIED) has 6 CSVs keyed by `IBY_INTERNAL_PAYEE.Payeeid`:
| File | What | Used |
|---|---|---|
| `IBY_INTERNAL_PAYEE.csv` (30 columns) | the payee: `Payeeid, Name, Ecappid, Activestatus, StartDate`, ... | NEW row |
| `ORA_IBY_FC_INT_PAYEE_MAP.csv` | business unit assignment (`OrgType, BuName`) | no |
| `IBY_FC_ROUTING_RULE.csv`, `ORA_IBY_FC_ROUTING_CONDITION.csv` | routing rules and their conditions | no |
| `ORA_IBY_FC_DEFAULT_ROUTE.csv` | default payment system account per instrument | no |
| `ORA_IBY_FC_ACCNT_PAYMENT.csv` | accepted instrument types | no |

Use it to add a new payee shell. Do not use it to change an existing payee, and do not add a business unit assignment without approval (it can change which payee real receipts use).

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and the filled-in core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder
S      = <GAPS>/receivables/scripts
H      = <GAPS>/revenue-management/scripts
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (absolute path). Create it first: mkdir -p "<RUN>"
PREFIX = your test prefix, e.g. GAPFILL_XX_
NAME   = new payee code and name = PREFIX + short name
TODAY  = today as yyyy/mm/dd
```
Do not reuse the names of the worked example. Replace every `<...>` before you run a block.

## Shell, logs and sign-in (read first)
- Start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...`). Shell variables do not survive between tool calls.
- FSCR scripts: full path and `python -B`. Helpers and one-liners: `python -I`.
- Read the import log **only** with `python -I "<H>/read_import_log.py" "<RUN>/import_result"`. Never print the import log, the metadata XML, FSCR's `.out` files or FSCR's output file names: they hold the environment name and a user name.
- If an export makes no ZIP (dropped connection, `WinError 10060`, seen on this task), run it again into a NEW folder and use that folder name in every later command.
- Sign-in: on HTTP 401/403 or a hang, stop and run `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page), then carry on.

## Prerequisites
None for an inactive payee with no assignment. A real payee needs business units (assignment) and payment system accounts (routing), not covered here.

## Step 1. Read-only export
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code IBY_MANAGE_INTERNAL_PAYEES --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.out" 2>&1
python -I -c "import sys,zipfile,glob,csv,io; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP count', len(z)); f=zipfile.ZipFile(z[0]); r=list(csv.DictReader(io.TextIOWrapper(f.open('IBY_INTERNAL_PAYEE.csv'),'utf-8-sig'))); print('payees', len(r), 'name used' if any(x['Payeeid']=='<NAME>' for x in r) else 'name free')" "<RUN>/exp1"
```
Expect `ZIP count 1` and `name free` (any count of payees is fine; earlier tests add rows).

## Step 2. Build (offline)
Write `<RUN>/rows.json` (VERIFIED values):
```json
{"IBY_INTERNAL_PAYEE.csv": [{"Payeeid": "<NAME>", "Name": "<NAME>", "Ecappid": "222", "Activestatus": "N", "StartDate": "<TODAY>"}]}
```
`Ecappid` is required (`JBO-27014: Attribute Ecappid in InternalPayeeEO is required` without it, VERIFIED); `222` (Receivables) is accepted. `Activestatus N` keeps the payee inactive. Oracle fills `EndDate 4712/12/31`.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I "<S>/build_fsm_package.py" --export exp1/*.zip --rows rows.json --prefix <PREFIX> --out "<RUN>/new.zip"
```
Success: `wrote new.zip {'IBY_INTERNAL_PAYEE.csv': 1}`.

## Step 3. Import ONCE
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code IBY_MANAGE_INTERNAL_PAYEES --task-name "Manage Internal Payees" --zip-file "<RUN>/new.zip" --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<H>/read_import_log.py" "<RUN>/import_result"
```
- `--zip-file` must be an absolute path. Write down the ProcessId. Success (VERIFIED): all 6 business objects `Completed successfully` (among them `Business object: Internal Payee`), one line `A total of 1 rows were processed. 0 rows of them failed` (it may be listed under another object, such as Funds Capture Routing Rule, and the order of objects varies), `Total Objects Processed: 6`, `Total Objects Failed: 0`, `IMPORT: PASS`. Judge by the totals and `IMPORT: PASS`.
- On a refusal ALL 6 objects show "Completed with errors"; the reason (`JBO-...`) is in the log reader output.
- `IMPORT: FAIL (found 0 process logs ...)` after a ProcessId = the connection dropped; the import still runs. **Never import again.** Wait 2 minutes, then do Step 4.

## Step 4. Read back
Run Step 4 only after Step 3 has printed `IMPORT: PASS` (or 2 minutes after a dropped connection). Run only the export command of Step 1 and the ZIP count, with `exp1` replaced by `exp2` (also the `.out` name; the name check would now say `name used`, which is expected). If `ZIP count 0`, export again into `exp3` (then `exp4`) and put that folder name in place of `exp2` in the compare below. Then:
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; python -I "<S>/compare_fsm_exports.py" exp1/*.zip exp2/*.zip --prefix <PREFIX> | cut -c1-300
```
Pass (VERIFIED): `IBY_INTERNAL_PAYEE.csv: ... added 1, removed or changed 0` with your NAME, `Activestatus: N`, `Ecappid: 222`, and `RESULT: only prefix rows added, nothing removed or changed`. No REST resource is known for internal payees; the export compare is the proof.

## Rules and limits
1. A test loads `Activestatus N` with no assignment, routing rule or default route.
2. New names only; never send an existing payee (the import would update it). No delete by CSV.
3. Business unit assignment, routing rules and default routes are GUESS (not tested). Tested on one environment.

## Worked example (VERIFIED, 2026-12-07; codes and ProcessIds only). Do not reuse these names.
| Step | Result |
|---|---|
| Before (at that time) | 0 payees, all 6 files empty |
| Try 1 | `GAPFILL_AB_AR11_IP1` without `Ecappid`: refused `JBO-27014 Ecappid required` (ProcessId 100004743592621); export after: not created |
| Try 2 | `GAPFILL_AB_AR11_IP2` with `Ecappid 222`: ProcessId 100004743595150; 1 row, 0 failed |
| Read back | export 0 -> 1 (`IP2` only), added 1, removed or changed 0: PASS (first after-export had no ZIP, `WinError 10060`, re-run) |
