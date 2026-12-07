---
skill_id: "gosaas.gap-fills.receivables.puid-sequence-generation"
name: "Manage Public Unique Identifier Sequence Generation: set the prefix and radix of an object's public IDs by FSM CSV (GoSaaS gap fill, written, not load-tested)"
description: "Sets, for ONE object (for example accounts or contacts), the prefix and the conversion radix Oracle uses to build the public unique identifier (PUID, the record number shown to users) of every NEW record, through the task's FSM CSV import. Written from the export and live lookups; the load was NOT run (unsafe on a shared environment). Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 10, 2026-12-07. Read steps run live on one test environment; load steps GUESS. NOT official FSCR."
layer: "pillar"
pillar: "ERP / CX common"
offering: "Financials (Receivables) / Sales common"
task_code: "ORA_ZCA_MANAGE_PUID_SEQ"
task_name: "Manage Public Unique Identifier Sequence Generation"
dataloader_import_mode: "FSM"
type: "import"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "gosaas receivables/scripts (build_fsm_package.py, compare_fsm_exports.py) and revenue-management/scripts (read_import_log.py, rest_call.py)"
side_effects:
  - "A loaded row changes the number format of EVERY new record of that object for every user (for example all new customer accounts). There is no delete by CSV and the export does not show the value in force before the first change. Load only on an environment you own, with written approval."
---

# Manage Public Unique Identifier Sequence Generation (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog only routes this task (CSV flag Y). This skill runs FSCR's scripts in place and edits no FSCR file.
> Labels: **VERIFIED** = seen live (2026-12-07) · **GUESS** = not run live.
> **Status: written, not load-tested.** The read steps (export, lookups) were run live; Steps 3 to 5 were NOT run.

## What it is and when to use
A public unique identifier (PUID) is the number Oracle shows to users for a record (for example an account number or a contact number); it is built from an internal sequence, converted with a radix (base) and given a prefix. This task sets, per object, the prefix and the radix. GUESS: the meaning is from the task name, the CSV columns and the radix lookup; Oracle's guide page was not read.

The package (VERIFIED) is one CSV, `ORA_PUBLIC_UNIQUE_IDENTIFIER_SEQUENCE.csv`, with 3 columns: `ObjectCode`, `Prefix`, `Radix`. VERIFIED: the export had 0 rows on the test environment (no object changed yet; Oracle's defaults are not exported).

Radix values (VERIFIED live, lookup `ZCA_PUID_ENCODING`, all enabled):
| Code | Meaning |
|---|---|
| `NONE` | no alphanumeric conversion |
| `BASE_16` | numbers 0-9, letters A-F |
| `BASE_26` | letters A-Z, upper case |
| `BASE_29` | numbers 2-9, letters BCDFGHJKLMNPQRSTVWXYZ |
| `BASE_31` | numbers 0-9, letters ABCDEFGHJKLMNPQRTUWXY |
| `BASE_36` | numbers 0-9, letters A-Z upper case |
| `BASE_62` | numbers 0-9, letters A-Z and a-z |

`ObjectCode` values: GUESS. The objects are those with public IDs in the sales and customer data model (accounts, contacts, households, leads, opportunities and so on); read the exact codes on the task's setup page or in Oracle's documentation before a real load. No REST lookup listing them was found (VERIFIED: `standardLookups` with `%PUID%` finds only `ZCA_PUID_ENCODING`).

## Why a test load is unsafe (and what would make it safe)
- A row for an object changes how every NEW record of that object is numbered, for all users of the environment: other people's tests and integrations that create accounts or contacts would get the new format.
- The export showed 0 rows, so the format in force before a change cannot be read from the export, and the CSV cannot delete a row: the change cannot be proved undone (no test-and-restore).
- There is no own-record way: the object list is fixed by Oracle, so a PREFIX "object" cannot be made.
- Safe: an environment you own (or a fresh pod) and written approval to change the numbering of one object; or an object nobody on the environment creates records of, confirmed by the environment owner.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\, shared\ and the filled-in core\auth\fusionEnv.properties). Read only.
GAPS   = the gaps-filled folder
S      = <GAPS>/receivables/scripts
H      = <GAPS>/revenue-management/scripts
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project" (absolute path)
OBJECT = the object code (see above; GUESS until read on the page)
PFX    = the new prefix text (GUESS: short, letters; for example CUST-)
RADIX  = a radix code from the table above
```

## Shell, logs and sign-in (read first)
- Start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...`. Shell variables do not survive between tool calls.
- FSCR scripts and `rest_call.py`: full path and `python -B`. Helpers and one-liners: `python -I`.
- Read the import log **only** with `python -I "<H>/read_import_log.py" "<RUN>/import_result"`. Never print the import log, the metadata XML or FSCR's `.out` files whole: they hold the environment name and a user name.
- Sign-in: on HTTP 401/403 or a hang, stop and run `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person completes the browser page), then carry on.

## Prerequisites
1. Approval in writing from the environment owner for OBJECT, PFX and RADIX (see "Why a test load is unsafe").
2. Read the radix codes live (read only; VERIFIED):
   ```bash
   export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
   cd "<RUN>"; python -B "<H>/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/standardLookups/ZCA_PUID_ENCODING/child/lookupCodes --query onlyData=true --query fields=LookupCode,Meaning,EnabledFlag --no-open-browser --output radix.json > radix.log 2>&1
   python -I -c "import json; [print(i['LookupCode'],'|',i['Meaning'],'|',i['EnabledFlag']) for i in json.load(open('radix.json',encoding='utf-8'))['items']]"
   ```
   RADIX must be one of the printed codes with `EnabledFlag Y`.

## Step 1. Read-only export (VERIFIED)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code ORA_ZCA_MANAGE_PUID_SEQ --data --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser --output-dir "<RUN>/exp1" > "<RUN>/exp1.out" 2>&1
python -I -c "import sys,zipfile,glob,io,csv; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); R=list(csv.DictReader(io.TextIOWrapper(zipfile.ZipFile(z[0]).open('ORA_PUBLIC_UNIQUE_IDENTIFIER_SEQUENCE.csv'),encoding='utf-8-sig'))) if z else []; print(len(R),'rows'); [print(r) for r in R]" "<RUN>/exp1"
```
VERIFIED: 0 rows. If OBJECT is listed, its current PFX and RADIX are the "old value": write them down (with them a test-and-restore becomes possible: change, check, send the old row back, export again and compare with exp1).

## Step 2. Build (offline; GUESS)
Write `<RUN>/rows.json`:
```json
{"ORA_PUBLIC_UNIQUE_IDENTIFIER_SEQUENCE.csv": [{"ObjectCode": "<OBJECT>", "Prefix": "<PFX>", "Radix": "<RADIX>"}]}
```
```bash
export PYTHONUTF8=1
cd "<RUN>"; python -I "<S>/build_fsm_package.py" --export exp1/*.zip --rows rows.json --prefix "<PFX>" --out "<RUN>/new.zip"
```
(`--prefix` here is only the builder's check that a new row holds your text; give PFX.)

## Step 3. Import ONCE (GUESS, not run)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code ORA_ZCA_MANAGE_PUID_SEQ --task-name "Manage Public Unique Identifier Sequence Generation" --zip-file "<RUN>/new.zip" --token-cache auto --wait-seconds 600 --poll-interval 15 --no-open-browser --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<H>/read_import_log.py" "<RUN>/import_result"
```
Expected (GUESS): `1 rows processed, 0 failed`, `IMPORT: PASS`. A dropped connection after a ProcessId: never import again; wait 2 minutes and fetch the log with `get_setup_task_csv_import_result.py --task-code ORA_ZCA_MANAGE_PUID_SEQ --process-id <n> --output <file>`.

## Step 4. Read back (GUESS)
Export again into `exp2`, then `python -I "<S>/compare_fsm_exports.py" exp1/*.zip exp2/*.zip`: expect your one row added (or, when OBJECT was listed before, that row changed). Create one new record of OBJECT only if the owner approved it, and check its number starts with PFX.

## Rules and limits
1. Never load on a shared environment without the owner's written approval: it changes numbering for everyone and cannot be deleted by CSV.
2. Object codes are GUESS until read on the page; radix codes are VERIFIED.

## Worked example (read steps only, VERIFIED 2026-12-07)
| Step | Result |
|---|---|
| Export | 1 CSV, 3 columns, 0 rows |
| Radix lookup | 7 codes (NONE, BASE_16 ... BASE_62), all enabled |
| Load | not run (unsafe, see above) |
