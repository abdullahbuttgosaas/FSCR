---
skill_id: "gosaas.gap-fills.expenses.manage-travel-itinerary-validation-rules"
name: "Manage Travel Itinerary Validation Rules (GoSaaS gap fill)"
description: "Create a NEW travel itinerary validation rule set with its rules loaded disabled (task Manage Travel Itinerary Validation Rules) through FSCR's setup-task CSV export and import, then prove it with a second export. New rule sets only, never linked to a travel partner. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Expenses batch 03, 2026-11-30. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_EXM_MANAGE_TRAVEL_ITINERARY_VALIDATION_RULES"
task_name: "Manage Travel Itinerary Validation Rules"
offering: "Financials (Expenses)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.2"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "Read-only exports; one CSV import that adds one new rule set and its rule rows (disabled). The set is not linked to any travel partner, so it checks no itinerary. There is no delete by CSV: plan as if it stays."
---

# Manage Travel Itinerary Validation Rules (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has a CSV route for this task but no skill. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-11-30) · **GUESS** = judgment, not tested.

## What it is and when to use
A travel itinerary validation rule set lists the checks Expenses runs on itineraries that come from a travel partner (online booking): ticket class, currency and amount, date and time, location, merchant, policy violation, transport number. A set does nothing until a travel partner integration names it (column `ValidationRuleSetName` of `ORA_EXM_TRAVEL_PARTNER_INTEGRATION.csv`, task Manage Travel Partner Integrations). (Meaning: GUESS from the column and code names.)
Use this skill to **add a new rule set**. Never send the name of an existing set (it would update it) and never send a travel partner row (it would link the set or change a live partner). There is no REST resource for these rules (VERIFIED by the assessment: guessed names give HTTP 404), so the second export is the read-back.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds expenses\scripts\ and common-features\scripts\rest_call.py
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
NAME = the new rule set name: PREFIX + short name (upper case, digits, _), e.g. GAPFILL_AB_X1. It is the set's key.
DESC = a short description (no "|"), e.g. "<NAME> test rule set, not linked"
```

## Shell, logs and counts (read first)
- Start **every** Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`. In Git Bash write paths as `E:/...` (never `/e/...` and never `$PWD`). VERIFIED
- Shell variables do **not** survive from one tool call to the next. Every `<FSCR>`, `<GAPS>`, `<RUN>`, `<PREFIX>`, `<NAME>`, `<DESC>` ... in the commands is a placeholder: put the real value in its place before you run the command.
- **Never read the import log with cat, sed or grep**: it holds the environment name and the submitting user name. Read it only with `python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"` (prints the result lines and `IMPORT: PASS` / `IMPORT: FAIL`; it judges the last status line of each object). VERIFIED
- **Never print the export CSVs whole** (`CreatedBy` / `LastUpdatedBy` hold user names) and never print the metadata XML (it holds the submitting user). Existing rules may carry people's or companies' names: do not copy them into reports.
- FSCR's export and import file names start with the environment name; do not copy them into reports.
- Save each export's output to a file and print only whether a ZIP was written. If no ZIP was written, run the export again into a new folder (read-only; up to 3 times) and use **that** folder in every later command.
- Do **not** wrap the import in a shell `timeout`. Save its output to `<RUN>/import.out`; the ProcessId is on the line `Started setup task CSV import process: <n>` (`grep -o` on that line is safe; never print `import.out` whole).
- No ProcessId line after an error: **do not import again**; run the Step 4 export; if your new rows are not there, nothing was created, and a second import needs the person's approval again. Connection dropped **after** the ProcessId: the import still runs, **never import again**; fetch the log with `cd "<FSCR>"; python -B shared/setup-import/task-level-import/scripts/get_setup_task_csv_import_result.py --task-code ORA_EXM_MANAGE_TRAVEL_ITINERARY_VALIDATION_RULES --process-id <n> --token-cache auto --no-open-browser --output "<RUN>/import_result/recovered_process_log.txt"` and read it with `read_import_log.py`.

## Sign-in
- Run FSCR scripts with their full path and `python -B`.
- If a call says HTTP 401/403, or hangs with no output (an expired token waits for a browser sign-in), stop it and sign in: `cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1` (a person signs in on the browser tab; do not print the log). An unattended run stops here and reports instead.
- Never print tokens, the server address or user names.

## Prerequisites
None. The set is a stand-alone record; it is not linked to a travel partner. The 7 rule codes are seeded (VERIFIED: the 2 sets made on the page before our tests each hold the same 7; our test set `GAPFILL_AB_E3_TVR2` holds only 2, so the rule rows are not always 7 times the sets). Step 1 proves NAME is free and shows the rule codes.

## Step 1. Read-only export (files, row counts, NAME free, rule codes)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_EXM_MANAGE_TRAVEL_ITINERARY_VALIDATION_RULES --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_before" > "<RUN>/export_before.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_before"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I -c "
import csv,glob,os,sys
for f in sorted(glob.glob(sys.argv[1]+'/*')):
    n=os.path.basename(f)
    print(n, str(sum(1 for _ in csv.DictReader(open(f,encoding='utf-8-sig'))))+' rows' if n.endswith('.csv') else '(not read: holds a user name)')
" "<RUN>/export_before/unz"
python -I -c "
import csv,sys
d=sys.argv[1]
names=[r['Name'] for r in csv.DictReader(open(d+'/ORA_EXM_TRAVEL_VAL_RULE_SET.csv',encoding='utf-8-sig'))]
print('NAME TAKEN: pick another NAME' if sys.argv[2] in names else 'NAME FREE')
print(sorted({(r['ValidationRuleCode'],r['SourceName'],r['ValidationType']) for r in csv.DictReader(open(d+'/ORA_EXM_TRAVEL_DATA_VAL_RULE.csv',encoding='utf-8-sig'))}))
" "<RUN>/export_before/unz" <NAME>
```
Expect (VERIFIED): `ZIP written`; 7 files: `ASM_SETUP_CSV_METADATA.xml`, `ORA_EXM_TRAVEL_DATA_VAL_RULE.csv`, `ORA_EXM_TRAVEL_PARTNER_BOOKING_SITE.csv`, `ORA_EXM_TRAVEL_PARTNER_INTEGRATION.csv`, `ORA_EXM_TRAVEL_SITE_COUNTRY.csv`, `ORA_EXM_TRAVEL_SITE_EMPLOYMENT.csv`, `ORA_EXM_TRAVEL_VAL_RULE_SET.csv`; row counts (they differ per environment); `NAME FREE`; the list of rule codes with their source and type. If the list is empty (no set exists yet), use the 7 rows of Step 2 as they are (GUESS for such an environment). If the list holds a code that Step 2 does not send, add a row for it with the same SourceName and ValidationType (GUESS).

## Step 2. Build the package (offline)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
T="ORA_EXM_TRAVEL_DATA_VAL_RULE.csv"
S="ORA_EXM_TRAVEL_VAL_RULE_SET.Name=<NAME>|EnableFlag=N"
python -I "<GAPS>/expenses/scripts/build_csv_package.py" \
  --export-dir "<RUN>/export_before/unz" --out "<RUN>/payload/new.zip" --prefix <PREFIX> \
  --key ORA_EXM_TRAVEL_VAL_RULE_SET.csv=Name \
  --row "ORA_EXM_TRAVEL_VAL_RULE_SET.csv|Name=<NAME>|Description=<DESC>" \
  --row "$T|$S|ValidationRuleCode=RULE_AIR_CLASS_TICKET|SourceName=EXM_TICKET_CLASS|ValidationType=RULE_SRC_LOOKUP" \
  --row "$T|$S|ValidationRuleCode=RULE_CURRENCY_AMOUNT|SourceName=GL_LEDGERS|ValidationType=RULE_SRC_TABLE" \
  --row "$T|$S|ValidationRuleCode=RULE_DATE_TIME|ValidationType=RULE_SRC_DATE_TIME" \
  --row "$T|$S|ValidationRuleCode=RULE_LOCATION|ValidationType=RULE_SRC_TCA" \
  --row "$T|$S|ValidationRuleCode=RULE_MERCHANT|SourceName=EXM_MERCHANT|ValidationType=RULE_SRC_TABLE" \
  --row "$T|$S|ValidationRuleCode=RULE_POLICY_VIOLATION|SourceName=EXM_POL_VIOLATION_TYPES|ValidationType=RULE_SRC_LOOKUP" \
  --row "$T|$S|ValidationRuleCode=RULE_TRANSPORT_NUMBER|ValidationType=RULE_SRC_NOT_NULL"
```
`$T` and `$S` are set in the same block, so they work here. Every rule row is `EnableFlag` `N` (disabled): the set checks nothing even if someone links it later.
Expect (VERIFIED): `ORA_EXM_TRAVEL_DATA_VAL_RULE.csv: 7 row(s)`, `ORA_EXM_TRAVEL_VAL_RULE_SET.csv: 1 row(s)`, the 4 partner files `0 row(s)`, then `ZIP: <path>` (a local path inside RUN: safe to report). The builder STOPs on a NAME already in the export or one that does not start with PREFIX.
- **Keep all files in the ZIP (do not pass `--only`).** VERIFIED: a ZIP with only the 2 rule files made the import end `Completed with errors` (`Cannot invoke "org.w3c.dom.Element.getChildNodes()" because "element" is null`), although the set and its rules WERE created. With every file (partner files header only) the import ends `Completed successfully`.
- Leave the audit columns empty (VERIFIED: no who-columns error for this object).

## Step 3. Import
Approval: the person must approve the environment, the task and the new names before this step (a brief that names them and says proceed is the approval).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-import/task-level-import/scripts/import_setup_task_csv.py   --task-code ORA_EXM_MANAGE_TRAVEL_ITINERARY_VALIDATION_RULES --task-name "Manage Travel Itinerary Validation Rules"   --zip-file "<RUN>/payload/new.zip"   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/import_result" > "<RUN>/import.out" 2>&1
grep -o "Started setup task CSV import process: [0-9]*" "<RUN>/import.out"
python -I "<GAPS>/expenses/scripts/read_import_log.py" "<RUN>/import_result"
```
Keep the ProcessId. Success (VERIFIED): `Business object: Travel Data Validation Rule. Status: Completed successfully`, `A total of 1 rows were processed. 0 rows of them failed` (VERIFIED: it is printed under `Travel Data Validation Rule`, after a progress line `A total of 0 rows were processed`; the log does not count the rule rows one by one, so Step 4 proves them), `Business object: Travel Data Validation Rule Set. Status: Completed successfully`, three `Total Objects ...` lines (Processed 2, Succeeded 2, Failed 0) and `IMPORT: PASS`. An extra progress line `A total of 0 rows were processed. 0 rows of them failed` may also appear: normal.

## Step 4. Read back (second export and compare)
Run this step also when the import failed: it proves whether anything changed.
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<FSCR>"
python -B shared/setup-export/task-level-export/scripts/export_setup_task_csv.py   --task-code ORA_EXM_MANAGE_TRAVEL_ITINERARY_VALIDATION_RULES --data   --token-cache auto --wait-seconds 400 --poll-interval 15 --no-open-browser   --output-dir "<RUN>/export_after" > "<RUN>/export_after.out" 2>&1
python -I -c "import sys,zipfile,glob; z=glob.glob(sys.argv[1]+'/*.zip'); print('ZIP written' if z else 'NO ZIP: run again into a new folder'); z and zipfile.ZipFile(z[0]).extractall(sys.argv[1]+'/unz')" "<RUN>/export_after"
```
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I "<GAPS>/expenses/scripts/compare_exports.py" "<RUN>/export_before/unz" "<RUN>/export_after/unz" \
  --key ORA_EXM_TRAVEL_VAL_RULE_SET.csv=Name \
  --key ORA_EXM_TRAVEL_DATA_VAL_RULE.csv=ORA_EXM_TRAVEL_VAL_RULE_SET.Name+ValidationRuleCode \
  --expect ORA_EXM_TRAVEL_VAL_RULE_SET.csv=<NAME>
```
`RESULT: PASS` (VERIFIED) = `ORA_EXM_TRAVEL_VAL_RULE_SET.csv` added 1 (NAME), `ORA_EXM_TRAVEL_DATA_VAL_RULE.csv` added 7 (NAME + each rule code), removed 0 and changed 0 everywhere; the partner files unchanged (the set is not linked). Sets others add meanwhile also show as "added": check NAME is listed and removed / changed are 0.

## Where to see it in Fusion
Setup and Maintenance > Financials offering > functional area Expenses > task **Manage Travel Itinerary Validation Rules**. GUESS (screen path from the task catalog; not opened by the agent)

## Rules and limits
1. New rule sets only, rules disabled, never linked to a travel partner. Linking a set to a partner changes which itineraries pass: only for an approved real change.
2. The set name is the key: never reuse an existing name. Test sets stay (no delete by CSV); record them.
3. Manage Travel Partner Integrations exports the same package: run imports of the two tasks one after the other.
4. Tested on one environment, release 11.13.26.10.0 (26D).

## Worked example (VERIFIED, 2026-11-30). Do not reuse these names.
| Step | Result |
|---|---|
| Export before | 7 files; 2 sets, 14 rules, 1 partner row; NAME FREE |
| Try 1 `GAPFILL_AB_E3_TVR1` (ZIP with `--only`) | ProcessId 100004743493321: `Completed with errors` (getChildNodes), yet the set and its 7 rules were created (compare: sets 2 -> 3, rules 14 -> 21, nothing else changed) |
| Try 2 `GAPFILL_AB_E3_TVR2` (all files, 2 rules) | ProcessId 100004743492636: `Completed successfully`, 1 row processed, 0 failed; compare PASS (sets 3 -> 4, rules 21 -> 23) |
