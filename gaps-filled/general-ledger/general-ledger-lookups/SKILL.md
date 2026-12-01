# Manage General Ledger Lookup Values (GL_MANAGE_GENERAL_LEDGER_LOOKUPS) - REST

## What it is and when to use
General Ledger lookups are code lists owned by the General Ledger module (for example the journals watchlist or the
financial category list). Use this skill to create a NEW lookup type in the General Ledger module with its own codes.
Adding codes to an existing (shared) list also works the same way (step "Add a code"), but it adds an option other
people see; for tests, create your own type. It never updates an existing type or code. VERIFIED (created live; the FSM
export of this task then lists the new type and code).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<TYPE>` | new lookup type, upper case, letters/digits/underscore (15 characters loaded fine; limit not checked) | `MYCO_GL_REASONS` |
| `<TYPE_MEANING>` / `<TYPE_DESC>` | display name and description of the type | `Journal reasons` |
| `<CODE>` | new lookup code (14 characters loaded fine) | `MYCO_REVIEW` |
| `<CODE_MEANING>` / `<CODE_DESC>` | display name and description of the code | `Needs review` |
| `<GL_MODULE>` | the General Ledger module id; read it live (Prerequisite 1) | |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). `<REST>` =
`core/fusion-api/rest-api-client/scripts/fusion_rest_client.py`. First create the run folder: `mkdir -p <RUN>`.
REST answers hold `links[].href` (server address) and `CreatedBy`/`LastUpdatedBy` (user names): show only the fields you
need, e.g. `grep -E '"count"|"LookupType"|"LookupCode"|"ModuleId"'`.

## Sign-in
If a cached token still works (`--token-cache auto`; the REST reads below do not return 401/403), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. Read the General Ledger module id from a lookup type Oracle ships in that module (read-only):
   `python3 <REST> /fscmRestApi/resources/11.13.18.05/standardLookups --query "q=LookupType='GL_JOURNALS_WATCHLIST'" --query "fields=LookupType,ModuleId" --token-cache auto --no-open-browser`
   `"count": 1`; its `ModuleId` is `<GL_MODULE>`. VERIFIED. (Do not copy an id from another environment.)
2. The type is free: `python3 <REST> /fscmRestApi/resources/11.13.18.05/standardLookups --query "q=LookupType='<TYPE>'" --token-cache auto --no-open-browser`
   must return `"count": 0`.
3. No FSCR project or Run Book is needed (this route does not use the Data Loader).

## Export (read-only, proof)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_GENERAL_LEDGER_LOOKUPS --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Files: `ORA_FINANCIALS_GENERIC_LOOKUP_TYPE.csv`, `FUN_APP_GENERIC_LOOKUP.csv` and their `_TRANSLATION` files. The export
lists only lookup types created by users in the GL module; it may be empty. One ZIP per folder; its file name holds the
environment name: never share it.

## Create the type (POST once)
Save `<RUN>/type.json`:
```json
{"LookupType": "<TYPE>", "Meaning": "<TYPE_MEANING>", "Description": "<TYPE_DESC>", "ModuleId": "<GL_MODULE>"}
```
`python3 <REST> /fscmRestApi/resources/11.13.18.05/standardLookups --method POST --body-file <RUN>/type.json --token-cache auto --no-open-browser > <RUN>/post_type.json`
Expected: the answer holds your `LookupType`, the `ModuleId` you sent and `"CustomizationLevel": "U"` (user lookup). Never
POST twice; after a timeout, run the GET of Prerequisite 2 first.

## Add a code (POST once per code)
Save `<RUN>/code.json`:
```json
{"LookupCode": "<CODE>", "Meaning": "<CODE_MEANING>", "Description": "<CODE_DESC>", "EnabledFlag": "Y"}
```
`python3 <REST> "/fscmRestApi/resources/11.13.18.05/standardLookups/<TYPE>/child/lookupCodes" --method POST --body-file <RUN>/code.json --token-cache auto --no-open-browser > <RUN>/post_code.json`
Expected: the answer holds your `LookupCode` and `"EnabledFlag": "Y"`.

## Read back
1. `python3 <REST> "/fscmRestApi/resources/11.13.18.05/standardLookups/<TYPE>/child/lookupCodes" --token-cache auto --no-open-browser`
   returns `"count": 1` with `<CODE>`.
2. Export again to `<RUN>/after` (same command as Export), then
   `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <TYPE>`
   The last line must be `SUMMARY added_prefix_rows=4 removed_or_changed_existing_rows=0 -> PASS` (type, code and their
   two translation rows). The export shows `ModuleKey` `GL`, which proves the type sits in the General Ledger module.

## Rules and limits
- POST only; never PATCH or DELETE, never re-send an existing type or code.
- Codes added to Oracle's own GL lookup types appear in other people's lists: test with your own type.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Type `FSCRT_SS_GF_LT1` in the GL module, code `FSCRT_SS_GF_C1` -> both POSTs answered; GET count 1; FSM export compare PASS
(`added_prefix_rows=4`, 0 changed).
