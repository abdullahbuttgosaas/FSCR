# Manage General Ledger Descriptive Flexfields (GL_MANAGE_GENERAL_LEDGER_DESCRIPTIVE_FLEXFIELDS) - FSM CSV

## What it is and when to use
A descriptive flexfield (DFF) adds your own fields to an Oracle page. A context is a group of fields that shows only
for one context value; a segment is one field stored in one table column (`ATTRIBUTE1`..). This task holds the DFFs
of its module. Use this skill to ADD a new context with one segment to a flexfield.

**Status: UNSAFE on a shared environment (VERIFIED).** Oracle's FSM import of this task refuses a context or segment
row unless the file also holds the flexfield's parent row (`FND_APP_DESCRIPTIVE_FLEXFIELD.csv`). That parent row is
seeded Oracle data. An FSM import merges by key, so sending it means re-sending (updating) a seeded row. This skill
therefore stops before that step. The safe ZIP (new rows only) loads with status Succeeded but creates nothing:
the log says, word for word:
`Parent row is missing in file FND_APP_DESCRIPTIVE_FLEXFIELD.csv for row 1 in file ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv. Row will be skipped.`
Do not mistake the green "Succeeded" for a load: read the log line and the compare.

What would make it safe: Oracle accepting child rows without the parent row, or a written decision by the
environment owner that re-sending the unchanged seeded parent row is allowed (then a later deployment is still
needed, see Rules). Until then, add contexts in the Manage Descriptive Flexfields page by hand.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage General Ledger Descriptive Flexfields" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<DFF>` / `<APP_ID>` | flexfield code and application id | `GL_JE_HEADERS` / `101` |
| `<CTX>` | new context code (your prefix; codes up to 30 characters, GUESS) | `MYCO_DFF_CTX1` |
| `<CTX_API>` | context API name, CamelCase, no underscores | `MycoDffCtx1` |
| `<SEG>` / `<SEG_API>` | new segment code / API name (lower camel case) | `MYCO_DFF_CTX1_S1` / `mycoDffCtx1S1` |
| `<COL>` | free character column | `ATTRIBUTE10` |
| `<VS>` | an existing character value set; a seeded format-only one is safest | `FND_FLEX_UPGRADE_FORMAT_ONLY_VARCHAR2_L30` |

## Run notes
Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>/before <RUN>/after`. One export ZIP per folder. The export file name holds
the environment name (the export command also prints it): never share either, and never print the
`ASM_SETUP_CSV_METADATA.xml` inside the ZIP.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. The flexfield: The export scope is module `GL`, mode search (VERIFIED from the export metadata, which you must not print). The export had 13 CSV files and 0 rows (VERIFIED): no General Ledger DFF is configured, so the export does not name the flexfields. The codes are GUESS from Oracle's General Ledger tables: `GL_JE_HEADERS` (journals), `GL_JE_LINES` (journal lines), `GL_JE_BATCHES` (journal batches), application id `101` (GL).
2. A free column: `ATTRIBUTE10` (GUESS): the export has no segments, so nothing is in use; `ATTRIBUTE10` was chosen because the journal tables have at least ten ATTRIBUTE columns. Confirm the column exists on the flexfield's table before a real load.
   Rule: for a context segment, a column already used by a global segment is never free; use one no segment uses.
3. The value set exists (read-only, VERIFIED for the example value set: FORMAT, VARCHAR2, max length 30):
   `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/valueSets --query "q=ValueSetCode='<VS>'" --query onlyData=true --query fields=ValueSetCode,ValidationType,ValueDataType,MaximumLength --token-cache auto --no-open-browser`
   expects `"count": 1`. Do not reuse a value set named after a person or a team; prefer an Oracle seeded one.
4. Import route: an FSCR project with an active Run Book that holds the task.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_GENERAL_LEDGER_DESCRIPTIVE_FLEXFIELDS --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Files (VERIFIED, 13 CSV + metadata): `FND_APP_DESCRIPTIVE_FLEXFIELD.csv` (parent, one row per configured flexfield),
`ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv` (contexts), `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv` (context
segments), `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_GLOBAL_SEGMENT.csv`, `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT_SEGMENT.csv`
(the context data element), plus validator, usage, page and label files. Child files name the parent with the columns
`FND_APP_DESCRIPTIVE_FLEXFIELD.DescriptiveFlexfieldCode` and `FND_APP_DESCRIPTIVE_FLEXFIELD.ApplicationId`.
This environment's export: 13 CSV files, 0 rows (VERIFIED). Only flexfields someone configured are exported.
Look at it: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --rows 5` (hides user names).

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <CTX>` prints no `row:` line:
the context code is free. Also check the column you picked appears in no `ColumnName` of the flexfield.

## Build rows (JSON)
`<RUN>/rows.json` holds ONLY the new context and its segment. Never add a row to `FND_APP_DESCRIPTIVE_FLEXFIELD.csv`.
```json
{
 "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv": [
  {"FND_APP_DESCRIPTIVE_FLEXFIELD.DescriptiveFlexfieldCode": "<DFF>", "FND_APP_DESCRIPTIVE_FLEXFIELD.ApplicationId": "<APP_ID>",
   "ContextCode": "<CTX>", "ContextIdentifier": "<CTX_API>", "Name": "<CTX>", "Description": "test context, disabled",
   "EnabledFlag": "N"}
 ],
 "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv": [
  {"FND_APP_DESCRIPTIVE_FLEXFIELD.DescriptiveFlexfieldCode": "<DFF>", "FND_APP_DESCRIPTIVE_FLEXFIELD.ApplicationId": "<APP_ID>",
   "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.ContextCode": "<CTX>", "SegmentCode": "<SEG>", "SegmentIdentifier": "<SEG_API>",
   "ColumnName": "<COL>", "Name": "<SEG>", "Description": "test segment", "Prompt": "<SEG>", "ShortPrompt": "<SEG>",
   "SequenceNumber": "10", "EnabledFlag": "N", "DisplayType": "TEXT_BOX", "RequiredFlag": "N", "ReadOnlyFlag": "N",
   "BIEnabledFlag": "N", "IndexedFlag": "N", "ShowValueDescription": "N", "ValueSetCode": "<VS>"}
 ]
}
```
The column set and flag values are copied from a working segment row of a real export (VERIFIED shape); `EnabledFlag`
`N` keeps the context and segment off. Leave `MultirowUniqueKeyFlag` blank.
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <CTX> --stamp-now --out <RUN>/dff.zip`
Check: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/dff.zip --match <CTX>` shows two `row:` lines
and `FND_APP_DESCRIPTIVE_FLEXFIELD.csv: 0 rows`.

## Import
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/dff.zip --project-root <PROJECT_ROOT> --task-name "Manage General Ledger Descriptive Flexfields" --run-dir <RUN>/import`
Result seen (VERIFIED): status contains `Succeeded` (written with an icon), 1 loaded, 0 failed, BUT the log in
`<RUN>/import/logs/` says `Status: Completed with warnings` and `Parent row is missing in file FND_APP_DESCRIPTIVE_FLEXFIELD.csv for row 1 in file ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv. Row will be skipped.` and `A total of 0 rows were processed`.
Nothing is created. Stop here (UNSAFE). Never import the same ZIP twice. Do NOT add the parent row to make it load:
that re-sends seeded Oracle data.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_GENERAL_LEDGER_DESCRIPTIVE_FLEXFIELDS --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CTX>`
   After the refused load the last line is (VERIFIED) `SUMMARY added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`.
   A load that really worked would show `SUMMARY added_prefix_rows=2 removed_or_changed_existing_rows=0 -> PASS` (GUESS).
3. Deployment state (read-only GET, VERIFIED to answer):
   `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmUI/applcoreApi/latest/flexfields/metadata/getDeploymentState/<APP_ID>/DFF/<DFF> --token-cache auto --no-open-browser`
   It only reports the last deployment request; with none it returns `deploymentStatus` `ERROR` and
   "Deployment request ... is not Submitted" (VERIFIED). It does not tell whether the flexfield needs deployment.
   Filter `links` (server address) out of anything you show.

## Rules and limits
- New contexts only. Never send an existing context, segment or the parent flexfield row: FSM merges by key (update).
- Never run a flexfield deployment (`POST .../flexfields/metadata/deploy/...`) on a shared environment: it compiles and
  publishes the flexfield for every user of every page that shows it. A new context is not visible until deployed.
- A segment column must not be used by a global segment of the same flexfield; reusing a column across contexts is
  allowed by Oracle but avoid it in tests.
- No delete through this route.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Context `FSCRT_SS_GF_DF2` (EnabledFlag N) with segment `FSCRT_SS_GF_DF2_S1` on `ATTRIBUTE10`, value set
`FND_FLEX_UPGRADE_FORMAT_ONLY_VARCHAR2_L30`, flexfield `GL_JE_HEADERS` / `101` -> data loader request UCMFA04591326,
FSM ProcessId 4509772: Succeeded 1/1 with the warning "Parent row is missing ... Row will be skipped", 0 rows processed;
compare `added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`. Result: UNSAFE, nothing created.
