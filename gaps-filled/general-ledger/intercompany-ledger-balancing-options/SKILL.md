# Manage Additional Intercompany Balancing and Clearing Options (FUN_MANAGE_LEDGER_BALANCING_OPTIONS) - FSM CSV

## What it is and when to use
A ledger balancing option (Oracle object "Ledger Balancing Option", detail object `BalancingIntracompanyRule`) tells
General Ledger how to balance a journal that is out of balance by balancing segment value inside ONE legal entity
(intracompany): which clearing option to use, which clearing balancing segment value, whether to balance in detail or
summary net, and which intracompany receivable and payable accounts to use. It is chosen by ledger, legal entity,
journal source, journal category and start date. Use this skill to create a NEW option through the FSM setup task CSV
import. It never updates an existing option. VERIFIED (loaded and read back live).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Additional Intercompany Balancing and Clearing Options" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<PREFIX>` | your test prefix; the source and category names start with it | `MYCO_T_` |
| `<LEDGER>` | ledger name (`Name` in the CSV) | |
| `<LE_NAME>` / `<LE_ID>` | legal entity name (`LeName` and `LeNameTrans`) and its `LegalEntityIdentifier` | |
| `<SOURCE>` / `<CATEGORY>` | journal source and category the option applies to (must exist). For a test, use ones you created (journal-sources / journal-categories skills): then the option touches only your journals | `MYCO_T_JS1` / `MYCO_T_JC1` |
| `<CLEAR_BSV>` | clearing balancing segment value (`ClearingBsv`), an existing balancing segment value of the ledger's chart | |
| `<REC>` / `<PAY>` | intracompany receivable / payable account, one segment value per line, in segment order (see Build rows: `<REC_SEG1>`.. / `<PAY_SEG1>`..) | |
| `<START>` | start date `YYYY/MM/DD` | `2026/12/01` |

## Run notes
Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python` with `PYTHONUTF8=1`). Helper scripts:
`gaps-filled/common-features/scripts/`. `<REST>` below means `core/fusion-api/rest-api-client/scripts/fusion_rest_client.py`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before/*.zip`, `<RUN>/after/*.zip`);
the ZIP name holds the environment name, which the export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites (all read-only)
1. Ledger: `python3 <REST> /fscmRestApi/resources/11.13.18.05/ledgersLOV --query "q=Name='<LEDGER>'" --query onlyData=true --token-cache auto --no-open-browser`
   -> `"count": 1`. Note its `ChartOfAccountsId`. VERIFIED (ledgersLOV returns Name, LedgerId, ChartOfAccountsId, LedgerCategoryCode).
2. Legal entity of that ledger: `python3 <REST> /fscmRestApi/resources/11.13.18.05/legalEntitiesLOV --query "q=Name='<LE_NAME>'" --query onlyData=true --token-cache auto --no-open-browser`
   -> `"count": 1`; use its `LegalEntityIdentifier` as `<LE_ID>` (see the intercompany-organizations skill). The legal
   entity must be assigned to the ledger (GUESS: a wrong pair is refused at import).
3. `<SOURCE>` and `<CATEGORY>` exist: `journalSourcesLOV` / `journalCategoriesLOV` GET with `q=UserJeSourceName=...` /
   `q=UserJeCategoryName=...` returns `"count": 1` (see those skills). VERIFIED.
4. Option codes (VERIFIED by REST `standardLookups`; the import accepts the CODE, not the meaning):
   `python3 <REST> /fscmRestApi/resources/11.13.18.05/standardLookups/<TYPE>/child/lookupCodes --query onlyData=true --query fields=LookupCode,Meaning --token-cache auto --no-open-browser`

   | CSV column | Lookup type | Codes |
   |---|---|---|
   | `ClearingOption` | `FUN_INTRA_ACCT_CLEAR_OPT` ("Clearing Option") | `1A` Use clearing company only for intracompany journals; `3M` Use clearing company for all many-to-many journals; `4E` Error out if many-to-many journal |
   | `ManyToManyOption` | `FUN_INTRA_ACCT_M_M_OPT` ("Many-to-Many Option") | `1C` Default clearing balancing segment value; `2D` Default rule; `2E` Manually entered clearing balancing segment value |
   | `BalanceByFlag` | `FUN_INTRA_ACCT_BAL_OPT` ("Balance By Option") | `D` Detail; `S` Summary net |

   Watch out: the two code lists look alike. `1C` is a Many-to-Many code, not a Clearing code (sending
   `ClearingOption=1C` fails, see Worked example).
5. Valid account segment values for `<REC>`, `<PAY>` and `<CLEAR_BSV>` on the ledger's chart. Easiest: take the
   `DrSegments` / `CrSegments` of a working rule in a FUN_MANAGE_INTERCOMPANY_BALANCING_RULES export on the same chart
   (see the intercompany-balancing-rules skill); the first segment value there is a balancing segment value you can
   use as `<CLEAR_BSV>`. Otherwise pick existing, enabled values per segment of the chart (GUESS: the import checks
   that the combination is valid for the chart; dynamic insertion may be needed for a new combination).
6. Import route: an FSCR project with an active Run Book that holds the task.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code FUN_MANAGE_LEDGER_BALANCING_OPTIONS --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
File (VERIFIED): `FUN_BALANCING_INTRACOMPANY_RULE.csv`, one row per option, 40 columns: `Name`, `LeNameTrans`,
`JeSourceName`, `JeCategoryName`, `StartDate`, `EndDate`, `ClearingOption`, `ClearingBsv`, `BalanceByFlag`,
`ManyToManyOption`, `AttributeCategory`, `Attribute1`..`Attribute20`, who-columns, `LegalEntityIdentifier`, `LeName`,
`IntraReceivableSegments`, `IntraPayableSegments`. It may hold 0 rows (header only); then there is nothing to copy
and you build the row from the template below. When you show rows, hide CreatedBy/LastUpdatedBy (`inspect_export.py` does this).

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <SOURCE>` prints no `row:` line,
so no option exists yet for your source. The key is ledger + legal entity + source + category + start date: a second
row with the same key would update the first.

## Build rows (JSON)
`<RUN>/rows.json` (only your new row; who-columns, EndDate and Attribute columns empty, may be left out if the builder
fills missing columns - GUESS; the tested file listed all 40 columns):
```json
{"FUN_BALANCING_INTRACOMPANY_RULE.csv": [{
 "Name": "<LEDGER>", "LeNameTrans": "<LE_NAME>", "LeName": "<LE_NAME>", "LegalEntityIdentifier": "<LE_ID>",
 "JeSourceName": "<SOURCE>", "JeCategoryName": "<CATEGORY>", "StartDate": "<START>", "EndDate": "",
 "ClearingOption": "1A", "ClearingBsv": "<CLEAR_BSV>", "BalanceByFlag": "D", "ManyToManyOption": "1C",
 "AttributeCategory": "", "CreatedBy": "", "CreationDate": "", "LastUpdatedBy": "", "LastUpdateDate": "", "LastUpdateLogin": "",
 "IntraReceivableSegments": "<REC_SEG1>\n<REC_SEG2>\n<REC_SEG3>\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n",
 "IntraPayableSegments": "<PAY_SEG1>\n<PAY_SEG2>\n<PAY_SEG3>\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n"
}]}
```
Segment format (VERIFIED, read back identical): each segment value followed by a newline, in segment order, padded
with empty lines to 30 lines in total (30 newline characters). Example for a 3-segment chart: `"101\n000\n1310\n"` + 27 `"\n"`.
For a chart with more segments, write one value per segment and fewer padding lines (GUESS: always 30 lines in total).

Build the ZIP. Ledger, legal entity, segment and option values are not prefixed, so allow them explicitly:
```
python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <PREFIX> --stamp-now --allow-unprefixed Name,LeNameTrans,LegalEntityIdentifier,LeName,IntraReceivableSegments,IntraPayableSegments,ClearingOption,ClearingBsv,ManyToManyOption,BalanceByFlag,StartDate --out <RUN>/option.zip
```

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/option.zip --match <SOURCE>` shows one `row:`.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/option.zip --project-root <PROJECT_ROOT> --task-name "Manage Additional Intercompany Balancing and Clearing Options" --run-dir <RUN>/import`
No typing needed. Expected: status contains `Succeeded` (written with an icon), total 1, loaded 1, failed 0; log line
"Detail Object: BalancingIntracompanyRule ... Completed successfully". Keep `fsm_process_id`. Never import the same ZIP twice.
A refused row creates nothing; read `log_messages` (it names the Message Code), fix one thing, and use a new ZIP name.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code FUN_MANAGE_LEDGER_BALANCING_OPTIONS --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <PREFIX>`
   The last line must be `SUMMARY added_prefix_rows=1 removed_or_changed_existing_rows=0 -> PASS`.
3. `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/after/*.zip --match <SOURCE>` shows your row with the codes you sent (e.g. `ClearingOption` `1A`).
No REST resource for this object was found; the export is the proof.

## Rules and limits
- New options only. An option for a seeded source such as Manual, or for `All Other`, applies to other people's
  journals: on a shared environment always use your own prefixed source and category.
- `ClearingOption`, `ManyToManyOption`, `BalanceByFlag` take lookup CODES (Prerequisite 4); an invalid code gives
  `FUN_ACCT_CLEARING_OPT_INVALID` "You must enter a valid clearing option" (VERIFIED for ClearingOption).
- Date format `YYYY/MM/DD` (VERIFIED). Segment fields: 30 newline-terminated lines (VERIFIED).
- No delete through this route; ending a test option means a new load with an EndDate (not done here).
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Before export: 0 rows. Option on a test ledger and its legal entity, source `FSCRT_SS_GF_JS1`, category `FSCRT_SS_GF_JC1`,
start 2026/12/01, 3-segment receivable/payable accounts, prefix `FSCRT_SS_GF`.
- Try 1 (`FSCRT_SS_GF_LB1.zip`): `ClearingOption=1C`, `ManyToManyOption=1A`, no `BalanceByFlag` -> FSM ProcessId 4504081,
  Failed 0/1, `FUN_ACCT_CLEARING_OPT_INVALID` (the two codes were swapped).
- Try 2 (`FSCRT_SS_GF_LB2.zip`): `ClearingOption=1A`, `ManyToManyOption=1C`, `BalanceByFlag=D` -> FSM ProcessId 4507092,
  Succeeded, total 1, loaded 1, failed 0; compare `SUMMARY added_prefix_rows=1 removed_or_changed_existing_rows=0 -> PASS`.
