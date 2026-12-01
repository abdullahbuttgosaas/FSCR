# Manage Accounting and Reporting Sequences (GL_MANAGE_ACCOUNTING_AND_REPORTING_SEQUENCES) - FSM CSV

## What it is and when to use
An accounting or reporting sequence numbers journals (for example for legal reporting). Its definition has two parts:
a sequence (header + one or more versions with an initial value and a start date) and a sequencing assignment that ties it
to a ledger or legal entity, journal sources and categories. Use this skill to create a NEW sequence (header and version)
through the FSM setup task CSV import. A sequence without an assignment numbers nothing, so it changes no one's
journals. Header + version: VERIFIED (loaded and read back live). Assignment to a ledger: GUESS (not loaded; it would
change the numbering of that ledger's journals).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Accounting and Reporting Sequences" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<CODE>` | new sequence (header) name, letters/digits/underscore (15 characters loaded fine) | `MYCO_JRNL_SEQ` |
| `<VERSION>` | version name (18 characters loaded fine) | `MYCO_JRNL_SEQ_V1` |
| `<DESC>` | description | `Journal numbering for reporting` |
| `<START>` | version start date, `YYYY/MM/DD` | `2026/01/01` |
| `<INITIAL>` | first number | `1` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before/*.zip`); its file name holds the
environment name, which the export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. None for the sequence itself (header + version are stand-alone). VERIFIED.
2. Import route: an FSCR project with an active Run Book that holds the task (`runID` in
   `core/data-loader/config/env.properties`; `runbook_control.status = active` in `<PROJECT_ROOT>/state/project-state.json`).

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_ACCOUNTING_AND_REPORTING_SEQUENCES --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Files (VERIFIED): `ORA_GL_ACCOUNTING_SEQ_HDR.csv` (sequence), `ORA_GL_SEQUENCE_VERSION.csv` (versions; parent column
`ORA_GL_ACCOUNTING_SEQ_HDR.HeaderName`), and the assignment files `GL_ACCOUNTING_SEQ_OPT.csv`,
`ORA_GL_ACCOUNTING_SEQ_PARENT.csv`, `ORA_GL_SEQ_ASSIGNMENT.csv`, `ORA_GL_ACC_SEQ_ASSIGN_PARENT.csv`.
Name check (right after this export): `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <CODE>`
prints the file summaries but no `row:` line.

## Build rows
`<RUN>/rows.json` (one header, one version; leave the assignment files empty):
```json
{"ORA_GL_ACCOUNTING_SEQ_HDR.csv": [{"HeaderName": "<CODE>", "Description": "<DESC>", "ObsoleteFlag": "N"}],
 "ORA_GL_SEQUENCE_VERSION.csv": [{"ORA_GL_ACCOUNTING_SEQ_HDR.HeaderName": "<CODE>", "HeaderName": "<CODE>", "VersionName": "<VERSION>", "InitialValue": "<INITIAL>", "StartDate": "<START>"}]}
```
`GaplessFlag`: leave it out. We sent `N` and Oracle stored `G` (VERIFIED); `G` appears to be Oracle's default (GUESS:
gapless numbering). Check the stored value in the read-back.
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <CODE> --stamp-now --out <RUN>/<CODE>.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/<CODE>.zip --match <CODE>` shows one `row:`
in each of the two files.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/<CODE>.zip --project-root <PROJECT_ROOT> --task-name "Manage Accounting and Reporting Sequences" --run-dir <RUN>/import`
No typing needed. Expected: status contains `Succeeded` (written with an icon), 0 failed (Oracle counts all business
objects of the task: 6 loaded in our test). Keep `fsm_process_id`. Never import the same ZIP twice.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_ACCOUNTING_AND_REPORTING_SEQUENCES --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CODE>`
   The last line must be `SUMMARY added_prefix_rows=2 removed_or_changed_existing_rows=0 -> PASS`.
3. `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/after/*.zip --match <CODE>` shows the header
   (with its stored GaplessFlag) and the version with your start date and initial value.
No REST resource for sequences was found; the export is the proof.

## Rules and limits
- New sequences only; never put an existing sequence's row in the ZIP (merge by key = update).
- Do not load assignment rows on a shared ledger: an assignment changes how that ledger's journals are numbered.
- No delete through this route. Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
`FSCRT_SS_GF_SQ1` with version `FSCRT_SS_GF_SQ1_V1` (initial 1, start 2026/01/01) -> FSM ProcessId 4502912, Succeeded
(6 objects, 0 failed); compare PASS (`added_prefix_rows=2`, 0 changed); stored GaplessFlag `G`.
