# Manage Federal Groups (ORA_FV_MANAGE_FEDERAL_GROUPS) - FSM CSV

## What it is and when to use
U.S. Federal Financials uses federal groups for budgetary control: a group is tied to a natural account value set and
holds an ordered list of budget levels (sequence 1, 2, ...), plus optional budget/commitment/obligation/expenditure
accounts and trees. Use this skill to create a NEW federal group with its budget levels through this task's FSM CSV
import. It never updates an existing group. A read-only REST resource (`fedGroups`) gives a second read-back.

Status: TESTED. VERIFIED live: one group with one budget level loaded (`Succeeded`, 2 loaded, 0 failed), export
compare PASS, REST GET shows the group and its level.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Federal Groups" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<PREFIX>` | start every new name must have under your naming rule | `TEST_AB_` |
| `<GROUP>` | new federal group name, starts with `<PREFIX>`, **at most 30 characters** (REST describe `FederalGroup` length 30, VERIFIED) | `TEST_AB_FG1` |
| `<LEVEL>` | new budget level name, at most 30 characters (REST describe, VERIFIED) | `TEST_AB_BL1` |
| `<VALUE_SET>` | existing natural account value set code (read only, never changed) | `<ACCOUNT_VS>` |

## Run notes
Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). `<REST>` =
`core/fusion-api/rest-api-client/scripts/fusion_rest_client.py`; helpers in `gaps-filled/common-features/scripts/`.
Wrap REST calls in `timeout 60` so a refused call cannot leave a waiting sign-in listener.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before`, `<RUN>/after`). The export
file name holds the environment name: never share it. REST answers hold server addresses (`links[].href`) and user names
(`CreatedBy`): use `--query onlyData=true` and show only the fields you need.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. Federal groups are readable and the name is free (read-only):
   `timeout 60 python3 <REST> /fscmRestApi/resources/11.13.18.05/fedGroups --query "q=FederalGroup='<GROUP>'" --query onlyData=true --token-cache auto --no-open-browser`
   -> `"count": 0`. VERIFIED: the resource exists (GET; describe also lists create/upsert/update/delete, not used here).
   Field rules (VERIFIED by `.../fedGroups/describe`): `FederalGroup` 30, `Description` 100 and required;
   child `fedGroupBudgetLevels`: `BudgetSequenceNumber` (integer), `BudgetLevelName` 30, `Description` 100, all required.
2. A natural account value set exists and has values (read-only):
   `timeout 60 python3 <REST> /fscmRestApi/resources/11.13.18.05/valueSets --query "q=ValueSetCode LIKE '%ACCOUNT%'" --query fields=ValueSetCode,ValidationType,MaximumLength --query onlyData=true --token-cache auto --no-open-browser`
   `timeout 60 python3 <REST> /fscmRestApi/resources/11.13.18.05/valueSets/<VALUE_SET>/child/values --query limit=2 --query fields=Value,EnabledFlag --query onlyData=true --token-cache auto --no-open-browser`
   VERIFIED: an independent account value set was accepted. GUESS: the import does not check that the value set is the
   natural account segment of a ledger chart; pick the one your federal ledger uses for real work.
3. Federal options: VERIFIED the load works on an environment with no federal groups at all (0 rows before). Do not
   change environment-wide federal options for a test.
4. Import route: an FSCR project with an active Run Book that holds the task (`runID` in
   `core/data-loader/config/env.properties`; `runbook_control.status = active` in `<PROJECT_ROOT>/state/project-state.json`).

## Export (read-only; gives the CSV headers)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_FV_MANAGE_FEDERAL_GROUPS --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`
Files (VERIFIED):
- `ORA_FV_GROUPS.csv`: `GroupName, Attribute1..15, AttributeCategory, AttributeDate1..5, AttributeNumber1..5,
  BudgetLevelFreezeFlag, Description, ValueSetCode, BalanceTypeTreeCode, BudgetAccount, BudgetDistributionAccount,
  BudgetTypeTreeCode, CommitmentAccount, ConsumptionBudgetAccount, DistributionBudgetAccount, ExpenditureAccount,
  ObligationAccount`
- `ORA_FV_GROUP_BUDGET_LEVELS.csv`: `ORA_FV_GROUPS.GroupName, BudgetLevelName, Attribute..., BudgetSequenceNum, Description`
There is no enabled/inactive flag; `BudgetLevelFreezeFlag` = `N` keeps the levels editable.

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <GROUP>` -> no `row:` line.
Also: `<GROUP>` and `<LEVEL>` at most 30 characters.

## Build rows (JSON)
`<RUN>/rows.json` (written from the export columns; the export had no row to copy). VERIFIED minimal set:
```json
{"ORA_FV_GROUPS.csv": [{"GroupName": "<GROUP>", "Description": "Test federal group one", "ValueSetCode": "<VALUE_SET>", "BudgetLevelFreezeFlag": "N"}],
 "ORA_FV_GROUP_BUDGET_LEVELS.csv": [{"ORA_FV_GROUPS.GroupName": "<GROUP>", "BudgetLevelName": "<LEVEL>", "BudgetSequenceNum": "1", "Description": "Test budget level one"}]}
```
The account and tree columns can stay empty (VERIFIED). GUESS: filled accounts must be values of `<VALUE_SET>`.
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <PREFIX> --stamp-now --max-len 30 --out <RUN>/<GROUP>.zip`
Check: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<GROUP>.zip --match <GROUP>` shows one `row:`
in each CSV.

## Import
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<GROUP>.zip --project-root <PROJECT_ROOT> --task-name "Manage Federal Groups" --run-dir <RUN>/import`
No typing needed. Expected (VERIFIED): status contains `Succeeded` (written with an icon), total 2, loaded 2, failed 0;
log: detail object `FederalGroupsVO`, "Completed successfully". About 1-2 minutes. Keep `fsm_process_id`. Never
import the same ZIP twice; on a refusal read `log_messages` in `<RUN>/import/import_result.json`, confirm with a new
export that nothing was added, then retry with a new name (`..._FG2`).

## Read back
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_FV_MANAGE_FEDERAL_GROUPS --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser > <RUN>/after.log 2>&1`
`python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <PREFIX>`
Expected (VERIFIED): `SUMMARY added_prefix_rows=2 removed_or_changed_existing_rows=0 -> PASS`.
REST (VERIFIED, `"count": 1`, `FreezeBudgetLevel` shown as `No`, one child level):
`timeout 60 python3 <REST> /fscmRestApi/resources/11.13.18.05/fedGroups --query "q=FederalGroup='<GROUP>'" --query expand=fedGroupBudgetLevels --query onlyData=true --token-cache auto --no-open-browser`
(REST field names differ from CSV: `FederalGroup`=GroupName, `NaturalAccountValueSet`=ValueSetCode,
`FreezeBudgetLevel`=BudgetLevelFreezeFlag, `BudgetSequenceNumber`=BudgetSequenceNum.)

## Rules and limits
- Group and level names: at most 30 characters; descriptions required, at most 100 (VERIFIED by REST describe).
- New groups only; never put an existing group or level row in the ZIP (merge by key = update). There is no
  disable flag, so a test group stays in the list: use an obviously test name and description.
- A new group is used by nothing until someone assigns it in federal budget setup; do not assign a test group.
- The value set is only referenced, never changed.
- Do not use the REST create/update/delete actions for a test; the FSM import is the tested route.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Try 1: group `FSCRT_SS_GF_FG1` (15 characters) on an independent account value set, freeze flag `N`, one level
`FSCRT_SS_GF_BL1` sequence 1 -> FSM ProcessId 4507151, `Succeeded` 2/2, 0 failed. Compare: `added_prefix_rows=2
removed_or_changed_existing_rows=0 -> PASS`. REST GET `fedGroups`: count 1 with the level.
