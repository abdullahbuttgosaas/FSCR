---
skill_id: "gosaas.gap-fills.expenses.manage-travel-partner-integrations"
name: "Manage Travel Partner Integrations (GoSaaS gap fill)"
description: "Create ONE NEW travel partner integration row with an own PREFIX name (partner type from the fixed list, booking link option, own itinerary validation rule set, contact) through the task's FSM CSV, with no real partner web services. Only for a partner code that has NO live (non-PREFIX) row: rows of the same code share partner-level columns. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Expenses batch 07, 2026-11-30. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_EXM_MANAGE_TRAVEL_PARTNER_INTEGRATIONS"
task_name: "Manage Travel Partner Integrations"
offering: "Financials (Expenses)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.1"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "core.fusion-api.rest-api-client"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
  - "gosaas.gap-fills.expenses.manage-travel-itinerary-validation-rules (an own validation rule set)"
side_effects:
  - "Read-only exports and REST reads; one CSV import that adds one new partner integration row with an own name and no booking sites, so no employee is offered it. There is no delete by CSV: plan as if it stays."
---

# Manage Travel Partner Integrations (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has no skill for this task. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-11-30) · **GUESS** = judgment, not tested.

## What it is and when to use
A travel partner integration tells Expenses which online booking partner the company uses, how people reach it (booking link option) and which itinerary validation rule set checks the trips. The task's CSV package (VERIFIED) holds:
- `ORA_EXM_TRAVEL_PARTNER_INTEGRATION.csv`: one row per partner integration, key = `TravelPartnerCode` + `TravelPartnerName` (the child files point to both),
- child files for booking sites, site countries and site job assignments (`ORA_EXM_TRAVEL_PARTNER_BOOKING_SITE.csv`, `ORA_EXM_TRAVEL_SITE_COUNTRY.csv`, `ORA_EXM_TRAVEL_SITE_EMPLOYMENT.csv`),
- the validation rule set files (`ORA_EXM_TRAVEL_VAL_RULE_SET.csv`, `ORA_EXM_TRAVEL_DATA_VAL_RULE.csv`; those belong to the itinerary validation rules task).
`TravelPartnerCode` comes from the fixed (system) lookup `ORA_EXM_TRVL_INTEGRAT_PARTNER` (VERIFIED: `GET_THERE`, `THIRD_PARTY`). `BookingLinkOptionCode` comes from `ORA_EXM_BOOKING_LINK_LEVEL` (VERIFIED: `SITE` = use direct site link, `INTEGRATION` = use company-wide link). `ContactPerson` is required (VERIFIED: without it `JBO-27014: Attribute ContactPerson in TravelIntegrationEO is required`).
**Rows of the same partner code share partner-level columns (VERIFIED):** importing a new `THIRD_PARTY` row with an empty `SSOLink` cleared the `SSOLink` of an earlier own `THIRD_PARTY` row; the `GET_THERE` row did not change. So a new row for a code that a live partner uses could change that live partner. This skill therefore STOPS unless every existing row of PARTNER is an own PREFIX row (Step 1 checks it). On our environment the live partner uses `GET_THERE`, so tests use `THIRD_PARTY`.
This skill adds ONE new row with an own name (PREFIX) and **no booking sites**: nothing is offered to employees. It sends **no real partner web-service addresses, customer account or sign-on link**: those belong to a real partner contract and are entered by the person who owns it. Never edit an existing partner row: it may hold a live partner's addresses and account.
No REST resource was found for this task (`expenseTravelPartners`, `expenseTravelPartnerIntegrations`: HTTP 404). The read-back is a second export.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds expenses\scripts\ and common-features\scripts\rest_call.py
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it FIRST: mkdir -p "<RUN>"   then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"
       The check must print the OK line. (Run it only after mkdir: on a folder that does not exist it prints OK too and proves nothing.)
PREFIX  = your test prefix, e.g. GAPFILL_<INITIALS>_
NAME    = the new partner integration name = PREFIX + short name (upper case, underscores, no "|"), e.g. GAPFILL_AB_X1_TP1
PARTNER = a code from ORA_EXM_TRVL_INTEGRAT_PARTNER that NO live (non-PREFIX) row uses, e.g. THIRD_PARTY (Step 1 checks it)
RULESET = the name of an OWN itinerary validation rule set (starts with PREFIX) that is in the export, e.g. GAPFILL_AB_X1_TVR1
CONTACT = a test contact text, not a real person, e.g. "GAPFILL AB test contact"
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<NAME>`, `<PARTNER>`, `<RULESET>`, `<CONTACT>` in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`). VERIFIED
- **Never print the export CSVs whole**: `CreatedBy` / `LastUpdatedBy` hold user names, and the existing partner row holds a partner's name, contact, web-service addresses, customer account and sign-on link. Print only the columns the steps below print. Never print the metadata XML (it holds the submitting user).
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run Step 4; if your row is not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_EXM_MANAGE_TRAVEL_PARTNER_INTEGRATIONS --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
1. An own itinerary validation rule set RULESET (GoSaaS skill `manage-travel-itinerary-validation-rules`). Step 1 checks it is in the export.
2. NAME must be new: Step 1 and the Step 2 builder check it.
3. Optional, read only: the partner and booking link lists (REST):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
H="<GAPS>/common-features/scripts/rest_call.py"
for T in ORA_EXM_TRVL_INTEGRAT_PARTNER ORA_EXM_BOOKING_LINK_LEVEL; do
python -B "$H" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/standardLookups/$T/child/lookupCodes" --query onlyData=true --no-open-browser --output "<RUN>/$T.json" > "<RUN>/$T.out" 2>&1; echo "$T rc=$?"
python -I -c "import json,sys; print([(i.get('LookupCode'),i.get('EnabledFlag')) for i in json.load(open(sys.argv[1]))['items']])" "<RUN>/$T.json"; done
```
   Expect (VERIFIED) `rc=0` twice, `[('GET_THERE', 'Y'), ('THIRD_PARTY', 'Y')]` and `[('SITE', ...), ('INTEGRATION', ...)]` (order may differ). Run `rest_call.py` **without** `-I` (FSCR sign-in needs packages from the user site on Windows).

## Step 1. Read-only export and checks
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_EXM_MANAGE_TRAVEL_PARTNER_INTEGRATIONS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I -c "
import csv,sys
u=sys.argv[1]
p=list(csv.DictReader(open(u+'/ORA_EXM_TRAVEL_PARTNER_INTEGRATION.csv',encoding='utf-8-sig')))
s=[x['Name'] for x in csv.DictReader(open(u+'/ORA_EXM_TRAVEL_VAL_RULE_SET.csv',encoding='utf-8-sig'))]
print('partner rows', len(p), '| NAME taken' if any(x['TravelPartnerName']==sys.argv[2] for x in p) else '| NAME free')
print('RULESET found' if sys.argv[3] in s else 'RULESET NOT FOUND')
live=[x for x in p if x['TravelPartnerCode']==sys.argv[4] and not x['TravelPartnerName'].startswith(sys.argv[5])]
own=[x for x in p if x['TravelPartnerCode']==sys.argv[4] and x['TravelPartnerName'].startswith(sys.argv[5])]
print('PARTNER', sys.argv[4], '| own rows', len(own), '| live rows', len(live), '| STOP: a live partner uses this code' if live else '| OK')
" "<RUN>/export_before/unz" "<NAME>" "<RULESET>" "<PARTNER>" "<PREFIX>"
```
Expect (VERIFIED): `ZIP written` (6 CSV files and the metadata XML), `partner rows <n> | NAME free`, `RULESET found` and `PARTNER <PARTNER> | own rows <k> | live rows 0 | OK` (counts may differ). `NAME taken` = choose another NAME; `RULESET NOT FOUND` = make the rule set first; `STOP: a live partner uses this code` = do not import (the new row could change that live partner); there is no safe test with this code.

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key ORA_EXM_TRAVEL_PARTNER_INTEGRATION.csv=TravelPartnerName \
  --row "ORA_EXM_TRAVEL_PARTNER_INTEGRATION.csv|TravelPartnerCode=<PARTNER>|TravelPartnerName=<NAME>|BookingLinkOptionCode=SITE|ValidationRuleSetName=<RULESET>|ContactPerson=<CONTACT>" \
  --only
```
Expect (VERIFIED): `ORA_EXM_TRAVEL_PARTNER_INTEGRATION.csv: 1 row(s)` then `ZIP: <path>`. `--only` keeps the other files out of the package, so no rule set or booking site row is sent. The builder refuses a NAME that is already in the export or does not start with PREFIX. Leave the web-service, customer account and sign-on columns empty: a test has no partner contract. Do not send a placeholder `SSOLink` either: partner-level columns are shared by all rows of PARTNER, so it would also change your earlier own rows of that code (VERIFIED). (In our first own test `CustomerAccount` and `SuperSiteName` sent with `SITE` were stored empty: VERIFIED.)

## Step 3. Import
Approval: the person must approve the environment, the task and NAME before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_EXM_MANAGE_TRAVEL_PARTNER_INTEGRATIONS --task-name "Manage Travel Partner Integrations" \
  --zip-file "<RUN>/payload/new.zip" \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): four objects `Completed successfully` (Travel Partner Booking Site with `A total of 1 rows were processed. 0 rows of them failed`, Travel Partner Integration, Travel Booking Site Country Assignment, Travel Booking Site Employment Role Assignment), `Total Objects Succeeded: 4`, `Total Objects Failed: 0`, `IMPORT: PASS`. The 1-row count is printed under the booking-site name although the row is the partner row (log order). Refused example (VERIFIED, no `ContactPerson`): all four `Completed with errors`, `JBO-27014 ... ContactPerson ... is required`, `IMPORT: FAIL`; nothing created.

## Step 4. Read back (second export and compare)
Run this step also when the import failed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_EXM_MANAGE_TRAVEL_PARTNER_INTEGRATIONS --data \
  --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser \
  --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key ORA_EXM_TRAVEL_PARTNER_INTEGRATION.csv=TravelPartnerCode+TravelPartnerName --key ORA_EXM_TRAVEL_VAL_RULE_SET.csv=Name \
  --expect ORA_EXM_TRAVEL_PARTNER_INTEGRATION.csv=<PARTNER>+<NAME>
python -I -c "
import csv,sys
r=[x for x in csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')) if x['TravelPartnerName']==sys.argv[2]]
print([(x['TravelPartnerCode'],x['TravelPartnerName'],x['BookingLinkOptionCode'],x['ValidationRuleSetName']) for x in r])
" "<RUN>/export_after/unz/ORA_EXM_TRAVEL_PARTNER_INTEGRATION.csv" "<NAME>"
```
`RESULT: PASS` (VERIFIED) = `ORA_EXM_TRAVEL_PARTNER_INTEGRATION.csv` added 1 (`<PARTNER>+<NAME>`), removed 0 and changed 0 in every file.
`RESULT: FAIL` with `changed 1` (or more) on the partner file and nothing else wrong (VERIFIED): an earlier OWN row of PARTNER took the partner-level values of your new row (e.g. its `SSOLink` was a placeholder and is now empty). Check that every changed row is an own PREFIX row of PARTNER (prints only names and column names, never values):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I -c "
import csv,sys
L=lambda f:{(r['TravelPartnerCode'],r['TravelPartnerName']):r for r in csv.DictReader(open(f,encoding='utf-8-sig'))}
A=L(sys.argv[1]+'/ORA_EXM_TRAVEL_PARTNER_INTEGRATION.csv'); B=L(sys.argv[2]+'/ORA_EXM_TRAVEL_PARTNER_INTEGRATION.csv')
ch=[(k,[c for c in B[k] if A[k][c]!=B[k][c]]) for k in A if k in B and A[k]!=B[k]]
bad=[k for k,c in ch if k[0]!=sys.argv[3] or not k[1].startswith(sys.argv[4])]
print('changed rows:', [(k[0], k[1] if k[1].startswith(sys.argv[4]) else '(live)', c) for k,c in ch])
print('STOP: a live row changed, tell the person now' if bad else 'OK: changes only on own rows of '+sys.argv[3])
" "<RUN>/export_before/unz" "<RUN>/export_after/unz" "<PARTNER>" "<PREFIX>"
```
`OK: ...` with the other compare lines clean (added 1 = your row, removed 0, other files changed 0) counts as a PASS. `STOP` = a live row changed: tell the person at once; do not import again. The second command prints `[('<PARTNER>', '<NAME>', 'SITE', '<RULESET>')]` (VERIFIED). Rows others add meanwhile also show as "added".

## Where to see it in Fusion
Setup and Maintenance > Financials offering > functional area Expenses > task **Manage Travel Partner Integrations**. GUESS (not opened by the agent)

## Rules and limits
1. Only NEW rows with an own PREFIX name, and only for a partner code with no live row (Step 1). Never send a row with the name of an existing partner integration (the builder's `--key` check stops that), and never a row for a code a live partner uses: rows of one code share partner-level columns such as `SSOLink` (VERIFIED), so the live partner could change.
2. No booking sites, countries or job assignments for a test: those make the partner visible to employees. GUESS
3. Never put real partner web-service addresses, customer accounts or passwords in a test row.
4. Test rows stay (no delete by CSV). Record them.
5. Tested on one environment, release 11.13.26.10.0 (26D).

## Worked example (VERIFIED, 2026-11-30). Do not reuse these names.
| Step | Result |
|---|---|
| Try 1 (no ContactPerson) | ProcessId 100004743497521, refused (`ContactPerson ... is required`), nothing created |
| Try 2 | `THIRD_PARTY` + `GAPFILL_AB_E7_TP1` (sent with a placeholder `SSOLink`; not needed), `SITE`, rule set `GAPFILL_AB_E3_TVR1`, ProcessId 100004743500452; partner rows 1 -> 2, compare PASS |
| Fresh F (v1.0.0) | `THIRD_PARTY` + `GAPFILL_AB_E7_TP2F`, ProcessId 100004743498985; added 1, and own `GAPFILL_AB_E7_TP1` changed (`SSOLink` placeholder -> empty); live `GET_THERE` row unchanged |
