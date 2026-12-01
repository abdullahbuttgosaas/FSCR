# Manage Intercompany Organizations (FUN_MANAGE_INTERCOMPANY_ORGANIZATIONS) - FSM CSV

## What it is and when to use
An intercompany organization is the party that sends and receives intercompany transactions. It belongs to a legal
entity and names the payables and receivables business units used for its intercompany invoices. Use this skill to
create a NEW intercompany organization through the FSM setup task CSV import. It never updates an existing organization
or legal entity. VERIFIED (loaded and read back live). The optional ledger/balancing-segment association
(`ORA_INTERCOMPANY_ORGANIZATION_ASSOCIATION.csv`) is GUESS (not loaded).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Intercompany Organizations" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<CODE>` | new organization name (15 characters loaded fine) | `MYCO_IC_EAST` |
| `<DESC>` | description | `Intercompany org for East entity` |
| `<LE_ID>` | the legal entity's `LegalEntityIdentifier` (read live, Prerequisite 1) | |
| `<PAY_BU>` / `<REC_BU>` | payables and receivables business unit names (read live, Prerequisite 2) | |
| `<ENABLED>` | `Y` usable in transactions, `N` not. Use `N` while testing | `N` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). `<REST>` =
`core/fusion-api/rest-api-client/scripts/fusion_rest_client.py`; helpers in `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder; its name holds the environment name, which the
export command also prints: never share either. REST answers hold server addresses and user names: show only the fields you need.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. The legal entity: `python3 <REST> /fscmRestApi/resources/11.13.18.05/legalEntitiesLOV --query "q=Name='<LE name>'" --token-cache auto --no-open-browser`
   -> `"count": 1`; use its `LegalEntityIdentifier` (not the Name, not the Id). VERIFIED.
2. The business units: `python3 <REST> /fscmRestApi/resources/11.13.18.05/finBusinessUnitsLOV --query "q=BusinessUnitName='<BU>'" --token-cache auto --no-open-browser`
   -> `"count": 1`. VERIFIED.
3. Import route: an FSCR project with an active Run Book that holds the task (`runID` in
   `core/data-loader/config/env.properties`; `runbook_control.status = active` in `<PROJECT_ROOT>/state/project-state.json`).

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code FUN_MANAGE_INTERCOMPANY_ORGANIZATIONS --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Files (VERIFIED): `FUN_INTERCOMPANY_ORGANIZATION.csv` (organizations) and `ORA_INTERCOMPANY_ORGANIZATION_ASSOCIATION.csv`
(ledger and balancing segment values per organization; parent column `FUN_INTERCOMPANY_ORGANIZATION.IntercoOrgName`).
Name check: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <CODE>` prints no `row:` line.

## Build rows
```json
{"FUN_INTERCOMPANY_ORGANIZATION.csv": [{"IntercoOrgName": "<CODE>", "Description": "<DESC>", "EnabledFlag": "<ENABLED>", "LegalEntityIdentifier": "<LE_ID>", "PayBuName": "<PAY_BU>", "RecBuName": "<REC_BU>", "RemoteInstanceFlag": "N"}]}
```
Columns you leave out stay empty and Oracle fills its defaults (it set `HasTransaction` N and `CanBeDisabled` Y).
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <CODE> --stamp-now --out <RUN>/<CODE>.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<CODE>.zip --match <CODE>` shows one `row:`.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<CODE>.zip --project-root <PROJECT_ROOT> --task-name "Manage Intercompany Organizations" --run-dir <RUN>/import`
No typing needed. Expected: status contains `Succeeded` (written with an icon), 1 loaded, 0 failed. Keep `fsm_process_id`.
Never import the same ZIP twice.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code FUN_MANAGE_INTERCOMPANY_ORGANIZATIONS --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CODE>`
   The last line must be `SUMMARY added_prefix_rows=1 removed_or_changed_existing_rows=0 -> PASS`.
3. `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/after/*.zip --match <CODE>` shows your values.
No REST resource for intercompany organizations exists (404); the export is the proof.

## Rules and limits
- New organizations only; never put an existing organization's row in the ZIP (merge by key = update).
- An enabled organization appears in other people's intercompany lists: test with `N`.
- No delete through this route. Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
`FSCRT_SS_GF_IO1` (disabled) for an existing legal entity, one business unit for payables and receivables -> FSM ProcessId
4503007, Succeeded 1/1; compare PASS (`added_prefix_rows=1`, 0 changed).
