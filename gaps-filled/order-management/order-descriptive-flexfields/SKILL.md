# Manage Order Descriptive Flexfields (DOO_MANAGE_ORCHESTRATION_DESCRIPTIVE_FLEXFIELDS) - add a new, disabled context to a order management descriptive flexfield by FSM CSV

## What it is and when to use
Order Management (Orders) setup task **Manage Order Descriptive Flexfields**. A descriptive flexfield (DFF) adds extra fields to a page; a **context** is a
named group of context-sensitive segments. Use this skill to add a **new context of your own** (disabled, no segments)
to one of this task's flexfields through FSCR's task-level CSV import. It never changes the flexfield, its existing
contexts or its segments, and it does **not deploy** the flexfield.

Route: FSM CSV. No public REST resource used; the read-back is a second export.

## Placeholders
| Placeholder | Meaning | Rule |
|---|---|---|
| `<FSCR>` | FSCR repository root (run every command from here) | |
| `<RUN>` | new, empty run folder outside any git repo and outside shared folders (exports hold user names) | |
| `<PREFIX>` | your test prefix, e.g. `FSCRT_XX_GF_` | upper case |
| `<DFF>`, `<APPID>` | `DescriptiveFlexfieldCode` and `ApplicationId` of one row of `FND_APP_DESCRIPTIVE_FLEXFIELD.csv` in your export | copy exactly |
| `<CTX>` | new context code, e.g. `<PREFIX>C1` | 14 chars VERIFIED to work |
| `<CTXID>` | context identifier: letters and digits only, starting with a letter, e.g. `FscrtXxGfC1` | VERIFIED form `FscrtAkGfC1`; the rules are a GUESS from the existing identifiers |

Replace every placeholder inside `rows.json` before you build the package.

## Notes for every run (VERIFIED)
- Use separate empty `<RUN>/before/` and `<RUN>/after/` folders: the compare step expects exactly one ZIP in each.
  FSCR names its output files after the environment, so never list, print or share the file names in `<RUN>` or the
  raw logs; quote only ProcessIds, codes and counts. `inspect_export.py` hides audit (user-name) columns.
- If a sign-in is still valid (token cache), do not sign in again; sign in only on 401/403.
- `import_task.sh` prints interim lines such as "StatusCode: (unknown)": ignore them. Judge the import only by
  `read_import_log.py`: the last "Status:" line "Completed successfully" and "Total Objects Failed: 0".

## Sign-in
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`
(the person signs in in the browser; never type or print a password or token). On 401/403 sign in again.

## Prerequisites
None to create. The flexfield `<DFF>` already exists (it comes with the application); it is only re-sent unchanged as
the parent row (see Build rows).

## Export (read only)
```bash
bash gaps-filled/common-features/scripts/export_task.sh <FSCR> DOO_MANAGE_ORCHESTRATION_DESCRIPTIVE_FLEXFIELDS <RUN>/before
python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --samples 0
python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --find <CTX>
```
CSVs (VERIFIED): `FND_APP_DESCRIPTIVE_FLEXFIELD.csv` (the flexfield), `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv`
(contexts), `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv` (context segments), `..._GLOBAL_SEGMENT.csv`,
`..._CONTEXT_SEGMENT.csv` and 8 more CSVs for validators, labels, usages and pages. In the worked example the export held
one flexfield (DOO_PROCESS_DEFS_ADD_INFO); yours may hold others. List the flexfields (codes only, no other CSVs):
```bash
python3 -c "import zipfile,csv,io,glob,sys; z=zipfile.ZipFile(glob.glob(sys.argv[1])[0]); [print(r['DescriptiveFlexfieldCode'], r['ApplicationId']) for r in csv.DictReader(io.StringIO(z.read('FND_APP_DESCRIPTIVE_FLEXFIELD.csv').decode('utf-8-sig')))]" "<RUN>/before/*.zip"
```
Each line is `<DFF> <APPID>`. If there are several, pick any one (the context is disabled and only yours); use the same
one in every step. `--find <CTX>` must print 0 rows everywhere.

## Build rows
The import processes a context only when its flexfield row is in the same ZIP (hierarchical package), so the flexfield
row is copied **unchanged** from the export with `_copy_parents` (VERIFIED: after-export shows it unchanged).
Write `<RUN>/rows.json`:
```json
{"_copy_parents": [{"csv": "FND_APP_DESCRIPTIVE_FLEXFIELD.csv", "match": {"DescriptiveFlexfieldCode": "<DFF>"}}],
 "ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv": [{
   "FND_APP_DESCRIPTIVE_FLEXFIELD.DescriptiveFlexfieldCode": "<DFF>",
   "FND_APP_DESCRIPTIVE_FLEXFIELD.ApplicationId": "<APPID>", "ContextCode": "<CTX>", "ContextIdentifier": "<CTXID>",
   "Name": "<CTX> test", "Description": "<CTX> test context, disabled", "EnabledFlag": "N"}]}
```
- `EnabledFlag` N keeps the context out of use (VERIFIED accepted). Leave the other flags and audit columns empty
  (VERIFIED: the existing context rows leave MultirowFlag, AdvancedQueryFlag and TranslatableFlag empty).
- Segments in the context: not covered (GUESS: one row in `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_SEGMENT.csv` per segment,
  with a free `ColumnName` and an existing value set). Never add or change a global segment: it would appear in every
  context of everyone.

```bash
python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json \
  --prefix <PREFIX> --out <RUN>/<CTX>.zip
```
The tool must report 1 row for `FND_APP_DESCRIPTIVE_FLEXFIELD.csv` and 1 for
`ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv` (the order of the two may vary). Never
import the full export.

## Import
```bash
bash gaps-filled/common-features/scripts/import_task.sh <FSCR> DOO_MANAGE_ORCHESTRATION_DESCRIPTIVE_FLEXFIELDS <RUN>/<CTX>.zip <RUN>/import
python3 gaps-filled/common-features/scripts/read_import_log.py <RUN>/import
```
Success (VERIFIED): business object "Application Descriptive Flexfield", detail `DescriptiveFlexfieldSD.xml`
"2 rows were processed. 0 rows of them failed" (flexfield row + context), "Total Objects Failed: 0".
If the connection drops after the import started, never import again; wait 2 minutes and export to check.

## Read back
```bash
bash gaps-filled/common-features/scripts/export_task.sh <FSCR> DOO_MANAGE_ORCHESTRATION_DESCRIPTIVE_FLEXFIELDS <RUN>/after
python3 gaps-filled/common-features/scripts/compare_fsm_exports.py <RUN>/before/*.zip <RUN>/after/*.zip --prefix <PREFIX>
```
Pass: 1 new `ORA_FND_APP_DESCRIPTIVE_FLEXFIELD_CONTEXT.csv` row and `existing changed or missing 0` (this proves the
re-sent flexfield row is unchanged). If the flexfield row shows as changed, stop and report it.

## Rules and limits
- Do **not deploy** the flexfield: deploying publishes every pending change of the shared flexfield for all users. The
  context stays disabled and undeployed (GUESS: the flexfield page may then show the flexfield as edited).
- New contexts only; never change a flexfield row, an existing context or segment, or a global segment.
- Never print tokens, server addresses or user names; keep exports and logs in `<RUN>`.

## Worked example (VERIFIED live)
Flexfield `DOO_PROCESS_DEFS_ADD_INFO` (application 10008), context `FSCRT_AK_GF_C1` / `FscrtAkGfC1`, disabled: export ProcessId
100004744485687, import ProcessId 100004743527493 (2 rows, 0 failed), after-export ProcessId 100004743528107: 1 new row, 0 existing changed.
