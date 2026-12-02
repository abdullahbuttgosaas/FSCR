# Account Aliases (ORA_ACCOUNT_ALIASES): create a new record by FSM CSV

## What it is and when to use
Account Aliases is the feature task behind Manage Account Aliases: it exports and imports the same package (VERIFIED: same CSV). An account alias is an easy-to-use name for a general ledger account, used in miscellaneous inventory transactions of one inventory organization; its name is a value of the inventory account alias key flexfield. This skill creates a NEW alias in an organization; no existing alias changes.

Use this skill to create a NEW account alias in an inventory organization through the setup task's FSM CSV import (task-level export, then
task-level import of a package that holds only your new rows). It never changes an existing record.

Route: FSM CSV (task-level export and import, FSCR `shared/setup-export/task-level-export` and
`shared/setup-import/task-level-import`). VERIFIED.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | the FSCR repository (pack) root; run every command from there |
| `<GF_SCRIPTS>` | `gaps-filled/inventory-management/scripts` inside `<FSCR_ROOT>` |
| `<RUN_DIR>` | a run folder OUTSIDE the repository (exports hold user names) |
| `<PREFIX>` | your test prefix, for example `FSCRT_AB_GF_` |
| `<NAME>` | the Description that marks your alias: `<PREFIX>` plus a short upper-case suffix, no spaces (the alias value itself cannot carry the prefix, see Step 2) |
| `<TODAY>` | today's date (the server may still show the previous day in its logs; today's date loads fine, VERIFIED) |

## Sign-in
Use FSCR's PKCE login (the person types their own Oracle user name and password in the browser; never type or
print them, and never print tokens or server addresses):
```bash
python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto
```
If a valid sign-in is already cached (you were told so, or a read-only call works), skip this login and use
`--token-cache auto --no-open-browser` on every command. A sign-in lasts about an hour. On HTTP 401/403 or a call
that hangs, a new sign-in is needed: run the login above if you may, otherwise stop and report "SIGN-IN NEEDED".
On Windows set `PYTHONUTF8=1` first.

Privacy: FSCR starts every export and import file name with the environment name, and the process log names the
submitting user. The export and import scripts also print `Wrote <file path>` lines that contain the environment
name. Never paste file names, folder listings, script output or raw log text into a report; quote only codes,
counts and ProcessIds. FSCR scripts print `StatusCode: (unknown)` or `StatusCode: (no result yet)` even on success; those lines are normal. The
import also prints its ProcessId on screen as `Started setup task CSV import process: <ProcessId>`.

## Prerequisites
1. An inventory organization that already has an alias with an account (to copy a valid account from) and an alias value it does not use yet (see Step 2). Both are only referenced.
2. For this task `<NAME>` goes into Description (see Step 2); the Step 1 name check is on Description, and in addition the pair (organization, alias value) must not exist yet.

## Step 1: Read-only export (before)
```bash
python3 shared/setup-export/task-level-export/scripts/export_setup_task_csv.py \
  --task-code ORA_ACCOUNT_ALIASES --data --wait-seconds 400 \
  --output-dir "<RUN_DIR>/export_before" --token-cache auto --no-open-browser
python3 <GF_SCRIPTS>/inspect_export.py "<RUN_DIR>/export_before/<export zip>"
```
`<export zip>` is the only `*.zip` file in that folder. Without options the helper prints each CSV's columns, its
total row count and only its first 3 rows; add `--grep <text>` to list every row containing that text and
`--rows <N>` to print up to N rows.
Expected package (VERIFIED): `ASM_SETUP_CSV_METADATA.xml` plus `INV_ACCOUNT_ALIAS.csv` (one row per alias and organization; same as Manage Account Aliases).
Name check for this task: `inspect_export.py "<zip>" --grep <NAME>` must show no `row:` line whose Description equals
`<NAME>` exactly (`--grep` matches part of a value, so an older record whose Description merely starts the same way can
show up; that one does not block you). Also make sure no row has both your OrganizationCode and your alias value
(see Step 2). If either exists, pick another; never reuse or update an existing record.
If the export times out, run the same command once more; do not start a third.

## Step 2: Build the rows
Write `<RUN_DIR>/rows.json` with only your new row(s):
```json
{
  "INV_ACCOUNT_ALIAS.csv": [
    {
      "OrganizationCode": "<inventory organization code>",
      "AliasConcatenatedSegments": "<alias value>",
      "Segment1": "<alias value>",
      "Description": "<NAME>",
      "EnableDate": "<TODAY as YYYY/MM/DD>",
      "AccountConcatenatedSegments": "<account combination valid for that organization>"
    }
  ]
}
```
**The alias value cannot carry your prefix** (VERIFIED): Segment1 is validated against the value set of the alias key flexfield (`FND_VS_VAL_NOT_IN_LIST ... is not in the list of values` for a new name), and that value set allows only 10 characters here. So reuse an EXISTING value of that value set that is not yet an alias in your organization, and put `<NAME>` (with your prefix) in Description; Description is how you and the compare find your record.

Find the value set and its values (read-only):
1. Export the key flexfield task: run the Step 1 command with `--task-code INV_MANAGE_INVENTORY_ACCOUNT_ALIAS_KEY_FLEXFIELD` into `<RUN_DIR>/kff`. In `ORA_FND_APP_KEY_FLEXFIELD_STRUCTURE_INSTANCE.csv` take the enabled instance (EnabledFlag Y); in `ORA_FND_APP_KEY_FLEXFIELD_STRUCTURE_INSTANCE_SEGMENT.csv` its row gives the ValueSetCode (`inspect_export.py "<kff zip>" --rows 20` shows them). The instance's value set is the one Oracle validates against; a segment's DefaultValueSetCode in `ORA_FND_APP_KEY_FLEXFIELD_STRUCTURE_SEGMENT.csv` is only a default and may differ.
2. List the values:
```bash
python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py \
  "/fscmRestApi/resources/11.13.18.05/valueSets/<ValueSetCode>/child/values?onlyData=true&limit=50" \
  --token-cache auto --no-open-browser --output "<RUN_DIR>/alias_values.json"
```
3. In your Step 1 export (`inspect_export.py "<zip>" --rows 100`) see which values each organization already uses, in column AliasConcatenatedSegments (older rows may hold another text in Segment1 with AliasConcatenatedSegments empty; such a text is not a value of the set and does not block a value). Pick an organization and an enabled value that is not yet in AliasConcatenatedSegments there. The value set can be small (three values in the worked example), so free pairs can run out: then use another organization whose existing alias gives you a valid account.

**The account must belong to that organization's chart of accounts** (VERIFIED: an organization on another chart refused the account with `FND_VS_VAL_NOT_IN_LIST` and `DistributionAccount ... is required`, ProcessId 100004743536509, nothing created). Copy AccountConcatenatedSegments from an existing alias of the SAME organization in your export, or use an account combination you know is valid for its ledger. EnableDate: today.

Build the import package (it keeps every CSV header and only your rows):
```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export "<RUN_DIR>/export_before/<export zip>" \
  --rows "<RUN_DIR>/rows.json" --prefix <PREFIX> --out "<RUN_DIR>/load.zip"
```
Never import the full export: an FSM import merges by key and would re-send every existing record.

## Step 3: Import
```bash
python3 shared/setup-import/task-level-import/scripts/import_setup_task_csv.py \
  --task-code ORA_ACCOUNT_ALIASES --zip-file "<RUN_DIR>/load.zip" --wait-seconds 400 \
  --output-dir "<RUN_DIR>/import" --token-cache auto --no-open-browser
```
Note the ProcessId: the 15-digit number in the written file names, just before `.json` or `_process_log.txt` (for example 100004744433283). It is
the key to the full process log. The "Request ID" inside the log is a different number (the ESS request).
Check the log with the helper; do not print the raw log (it is one line with literal `\r\n` and names the
environment and the submitter):
```bash
python3 <GF_SCRIPTS>/check_import_log.py "<RUN_DIR>/import/<the only *_process_log.txt file in that folder>"
```
It must end with `IMPORT RESULT: OK (0 failed objects)`. Look at the business object line too: an insert error
shows there as `Completed with errors` with a JBO message even when the row count says `0 rows of them failed`.
If the connection drops after the import started, do NOT import again: wait 2 minutes and go to Step 4.

## Step 4: Read back
1. Export again into `<RUN_DIR>/export_after` (same command as Step 1, other folder).
2. Compare:
   ```bash
   python3 <GF_SCRIPTS>/compare_fsm_exports.py --before "<RUN_DIR>/export_before/<zip>" \
     --after "<RUN_DIR>/export_after/<zip>" --prefix <PREFIX>
   ```
   Your row is found by its Description `<NAME>` (no spaces, so the compare lists it).
   It must end with `RESULT: PASS`, and `<NAME>` must appear in the bracketed list after `rows added 1` (that list
   also shows any prefix names your new row only refers to, so it can be longer than the added-row count); existing rows changed or missing
   must be 0. Row counts differ from the worked example because other people add records over time.
3. No REST read-back is used for this object (see Rules and limits); the export compare in item 2 is the proof.

## Rules and limits
- Alias value: at most 10 characters here (the value set's maximum, VERIFIED); it cannot hold your prefix, so Description carries it.
- One alias per value and organization: never send a row for a pair that exists (it would update that alias).
- This package is shared with Manage Account Aliases (INV_MANAGE_ACCOUNT_ALIASES): run their tests one after the other.
- A new alias changes nothing for others (VERIFIED: existing rows changed 0).
- No REST resource is used for this object; the export compare is the proof.
- New records only. Never edit, re-send or delete an existing record.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED; counts will differ in your run)
Description FSCRT_HF_GF_AA2 (written with extra words in the own test) on alias value B in an existing test organization, account copied from that organization's existing alias. Try 2 (alias A in an organization on another chart) was refused, ProcessId 100004743536509, nothing created. Try 3: ProcessId 100004744494008, 0 failed objects. Export before: 6 aliases. Export after: 7, existing changed 0.
