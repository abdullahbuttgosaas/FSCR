# Define Budget Scenarios (GL_DEFINE_BUDGET) - REST

## What it is and when to use
Budget scenarios (Budget, Forecast, Plan ...) are values of the value set behind the Scenario dimension used for
budgets, forecasts and allocations. Use this skill to add a NEW scenario value. It uses Oracle's REST value-set API,
because the FSM CSV route needs the existing value set row in the ZIP (the parent of the value), and re-sending an
existing record is not allowed in our test rules. The REST call creates only the new value. VERIFIED (created and read back live).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root (exports hold user names) | |
| `<VALUE_SET>` | the scenario value set code. It is the value set of the FSM task export (see Export), Oracle's seeded one is `Accounting Scenario` (VERIFIED) | `Accounting Scenario` |
| `<VALUE_SET_URL>` | `<VALUE_SET>` with spaces written as `%20` | `Accounting%20Scenario` |
| `<CODE>` | the new scenario value; at most the value set's MaximumLength (read it, Prerequisite 1); upper/lower case allowed when UppercaseOnlyFlag (Prerequisite 1) is false/N | `MYCO_FORECAST_Q3` |
| `<DESC>` | description, plain text | `Third quarter forecast` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). REST client:
`core/fusion-api/rest-api-client/scripts/fusion_rest_client.py` (below: `<REST>`). First create the run folder: `mkdir -p <RUN>`.
REST answers hold `links[].href` (server address) and `CreatedBy`/`LastUpdatedBy` (user names): never show those lines.
Filter them out: `grep -vE 'href|CreatedBy|LastUpdatedBy'`.

## Sign-in
If a cached token still works (`--token-cache auto`; the REST reads below do not return 401/403), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`
(own login). About one hour; on 401/403 sign in again.

## Prerequisites
1. The value set exists; read its rules live:
   `python3 <REST> /fscmRestApi/resources/11.13.18.05/valueSets --query "q=ValueSetCode='<VALUE_SET>'" --query "fields=ValueSetId,ValueSetCode,ValidationType,MaximumLength,UppercaseOnlyFlag" --token-cache auto --no-open-browser`
   must return `"count": 1` with ValidationType `INDEP` (independent: values are stored in the set). Note MaximumLength (30 in Oracle's seed) and UppercaseOnlyFlag (if true, use upper case only).
2. The value is free:
   `python3 <REST> "/fscmRestApi/resources/11.13.18.05/valueSets/<VALUE_SET_URL>/child/values" --query "q=Value='<CODE>'" --token-cache auto --no-open-browser`
   must return `"count": 0`. If it returns 1, choose another `<CODE>` (never POST over an existing value).
3. No FSCR project or Run Book is needed for this route (it does not use the Data Loader).

## Export (read-only, optional but recommended as proof)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_DEFINE_BUDGET --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Files: `FND_APP_FLEX_VALUE_SET.csv` (the value set) and `ORA_FND_APP_FLEX_VALUE_SET_VALUE.csv` (its values).
The export may list only some values of the set; that is normal.

## Build the record
The body is three fields (save it as `<RUN>/body.json`):
```json
{"Value": "<CODE>", "Description": "<DESC>", "EnabledFlag": "Y"}
```
`EnabledFlag` `Y` makes the scenario selectable; `N` keeps it hidden (GUESS: not tested with N).

## Create (POST once)
`python3 <REST> "/fscmRestApi/resources/11.13.18.05/valueSets/<VALUE_SET_URL>/child/values" --method POST --body-file <RUN>/body.json --token-cache auto --no-open-browser > <RUN>/post.json`
Expected: the answer holds your `Value`, a new `ValueId` and `CreationDate`. Look at it with `grep -vE 'href|CreatedBy|LastUpdatedBy' <RUN>/post.json`.
Never POST twice. If the call times out or the connection drops, wait 2 minutes and run the GET of Prerequisite 2: if it
finds the value, it was created.

## Read back
1. The GET of Prerequisite 2 now returns `"count": 1` with your `<CODE>`.
2. If you exported before: export again to `<RUN>/after`, then
   `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CODE>`
   The last line must be `SUMMARY added_prefix_rows=1 removed_or_changed_existing_rows=0 -> PASS`.

## Rules and limits
- POST only, never PATCH or DELETE; new values only.
- The FSM CSV route for this task needs the existing value set row in the ZIP (an FSM child row is processed only with its
  parent). Our rules forbid re-sending existing records, so use this REST route.
- A created value cannot be deleted through this route; use clearly named test values.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Value set `Accounting Scenario`, value `FSCRT_SS_GF_BS1` -> POST returned a new ValueId; GET count 1; FSM export compare
PASS (`added_prefix_rows=1`, 0 changed).
