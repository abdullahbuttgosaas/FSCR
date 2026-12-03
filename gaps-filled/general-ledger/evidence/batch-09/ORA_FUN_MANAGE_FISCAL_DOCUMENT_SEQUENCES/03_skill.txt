# Manage Localization Document Numbering (ORA_FUN_MANAGE_FISCAL_DOCUMENT_SEQUENCES) - FSM CSV

## What it is and when to use
This task (Financials for Regional Localizations) holds fiscal document series: a series code with a fiscal document
model, a delivery note printing format and an enabled flag, plus, per series, the document sequences assigned to a legal
entity / establishment for a date range. It is used by the Brazil fiscal document flow. Use this skill to create a NEW,
disabled document series through the task's FSM CSV import. It never updates an existing series.

STATUS: NOT LOADED (UNSAFE / code limit). VERIFIED: the import refuses a series code of 13 or more characters
(JBO-27040 "exceeds the maximum length allowed"). A test code must start with a test prefix of the form
`FSCRT_<INITIALS>_GF_` (12 characters), so no test-prefixed code fits. Everything below the import step is GUESS until a
prefix that fits the limit is allowed (see "Rules and limits").

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Localization Document Numbering" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<SERIES>` | new series code; 12 characters or fewer (VERIFIED: 13 and 15 refused; exact maximum not known) | `MY1` |
| `<SERIES_DESC>` | description | `Test series` |
| `<MODEL>` | fiscal document model code (Prerequisite 1) | `55` |
| `<PRINT_FMT>` | delivery note printing format code (Prerequisite 2) | `P` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). `<REST>` =
`core/fusion-api/rest-api-client/scripts/fusion_rest_client.py`; helpers in `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before/*.zip`, `<RUN>/after/*.zip`); the
ZIP name holds the environment name: never share it. REST answers and error lines hold the server address: show only
the fields you need (`grep -E '"count"|"LookupCode"|"Meaning"'`).

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. Fiscal document model codes (read-only):
   `python3 <REST> "/fscmRestApi/resources/11.13.18.05/standardLookups/JG_BR_NOTA_FISCAL_MODEL/child/lookupCodes" --query "fields=LookupCode,Meaning,EnabledFlag" --token-cache auto --no-open-browser`
   VERIFIED read: 10 codes (`1`, `1A`, `21`, `22`, `4`, `55`, `57`, `62`, `65`, `67`). GUESS that this lookup is the one
   the column is validated against (the import never reached that check). Other candidate: `ORA_CMF_DOC_MODEL`
   (codes `ORA_1`, `ORA_55`, `ORA_NFSe`, ...).
2. Delivery note printing format codes (read-only):
   `python3 <REST> "/fscmRestApi/resources/11.13.18.05/standardLookups/JLBR_PRINT_ORIENTATION/child/lookupCodes" --query "fields=LookupCode,Meaning" --token-cache auto --no-open-browser`
   VERIFIED read: `L` Landscape, `P` Portrait. GUESS that this is the lookup used by the column.
3. The series is free: it is not in the export (Name check below). No REST resource for this object was found.
4. Import route: an FSCR project with an active Run Book that holds the task (`runID` in
   `core/data-loader/config/env.properties`; `runbook_control.status = active` in `<PROJECT_ROOT>/state/project-state.json`).

## Export (read-only; gives the CSV headers)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_FUN_MANAGE_FISCAL_DOCUMENT_SEQUENCES --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`
Files (VERIFIED): `ORA_JG_FISCAL_DOCUMENT_SERIES.csv` (SeriesCode, SeriesDescription, FiscalDocumentModel,
DeliveryNotePrintingFormat, EnabledFlag, Attribute*), `ORA_JG_FISCAL_DOCUMENT_SEQUENCES.csv`
(`ORA_JG_FISCAL_DOCUMENT_SERIES.SeriesCode`, LegalEntityIdentifier, EtbName, EffectiveStartDate, EffectiveEndDate,
EnabledFlag, SequenceId, DocSeqName, Attribute*). Both had 0 rows in the test environment, so there is no working row
to copy.

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <SERIES>` -> no `row:` lines.

## Build rows (JSON)
`<RUN>/rows.json` (series only, disabled; no sequence row):
```json
{"ORA_JG_FISCAL_DOCUMENT_SERIES.csv": [{"SeriesCode": "<SERIES>", "SeriesDescription": "<SERIES_DESC>", "FiscalDocumentModel": "<MODEL>", "DeliveryNotePrintingFormat": "<PRINT_FMT>", "EnabledFlag": "N"}]}
```
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <SERIES> --stamp-now --max-len 12 --out <RUN>/<SERIES>.zip`
Check: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<SERIES>.zip --match <SERIES>` shows one `row:`
in the SERIES CSV and 0 rows in the SEQUENCES CSV.
A sequence row (GUESS, not tried) would need an existing legal entity, establishment and a NEW document sequence of your
own, with `EnabledFlag` `N`; only add it if the series alone is refused.

## Import
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<SERIES>.zip --project-root <PROJECT_ROOT> --task-name "Manage Localization Document Numbering" --run-dir <RUN>/import`
No typing needed. Expected (GUESS): status contains `Succeeded` (written with an icon), 1 loaded, 0 failed; keep
`fsm_process_id`. Business object name in the log: "Fiscal Document Series", detail object `FiscalDocSeries` (VERIFIED).
Never import the same ZIP twice; on a refusal read `log_messages` in `<RUN>/import/import_result.json` (a refused row
creates nothing: VERIFIED by a new export after each refusal).

## Read back
`mkdir -p <RUN>/after`, run the Export command with `--output-dir <RUN>/after`, then
`python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <SERIES>`
Expected after a successful load (GUESS): `SUMMARY added_prefix_rows=1 removed_or_changed_existing_rows=0 -> PASS`.
After the two refused tries the line was (VERIFIED): `SUMMARY added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`.

## Rules and limits
- `SeriesCode` max length: 12 characters or fewer (VERIFIED: 15 and 13 characters refused with JBO-27040). The exact
  maximum was not probed (Brazil fiscal series are usually short numbers, so it may be much shorter).
- With a test-prefix rule `FSCRT_<INITIALS>_GF_` (12 characters) no prefixed code fits, so the load is UNSAFE under that
  rule. To make it safe: agree a shorter test prefix (for example `FS<INITIALS>` plus a digit, checked first with the
  export) or get a confirmed column length that fits the prefix.
- New series only; never put an existing series row in the ZIP (merge by key = update). No sequence assignment for a test.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Try 1 `FSCRT_SS_GF_DS1` (15 chars), model `55`, format `P`, disabled -> ProcessId 4507113, Failed 0/1, JBO-27040
SeriesCode exceeds the maximum length; export after: 0 rows.
Try 2 `FSCRT_SS_GF_2` (13 chars, shortest prefixed form) -> ProcessId 4507130, Failed 0/1, same JBO-27040; export after:
0 rows. Stopped: no prefixed code fits. Compare: `added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`.
