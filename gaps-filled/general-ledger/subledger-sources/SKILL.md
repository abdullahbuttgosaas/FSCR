# Manage Sources (XLA_MANAGE_SOURCES) - FSM CSV

## What it is and when to use
A subledger accounting source is a named piece of transaction data (header or line attribute) that an application
registers so accounting rules (account rules, description rules, mapping sets, supporting references) can use it.
The task "Manage Sources" lists these registered (standard) sources. Use this skill to add a NEW standard source row
through the FSM setup task CSV import, for example to test the import route. It never updates an existing source.
VERIFIED (loaded and read back live).

Important: the sources in this export are application-registered sources (`SourceTypeCode` = `S`), mostly seeded by
Oracle applications such as `CST` (Cost Management; Revenue Management sources are registered under it). Sources loaded through this task (for example earlier
test sources) look exactly like seeded ones (also type `S`), so never assume a row is Oracle-seeded: recognise your own
by its prefix, and never copy or re-send any row except as the template described below. Custom sources
built from other sources are a different task (custom sources). A new source added here is only a catalog entry: it
does nothing until an event class and an accounting rule use it, and it does not change accounting.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Sources" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<PREFIX>` | your test prefix | `MYCO_` |
| `<CODE>` | new source code, starts with `<PREFIX>`, upper case, at most 30 characters (GUESS for the limit; 15 used) | `MYCO_SRC1` |
| `<NAME>` / `<DESC>` | display name and description | `MYCO_SRC1 test source` |
| `<TEMPLATE>` | `SourceCode` of an existing source of the wanted data type to copy | `LINE_SRC_ATTRIBUTE_CHAR41` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before/*.zip`, `<RUN>/after/*.zip`); its
name holds the environment name, which the export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. A template row: an existing source in the before export with the data type you want (`DatatypeCode` `C` text,
   `N` number, `D` date) and no column mapping (`SourceColumnName`, `SourceTableName`, `PlsqlFunctionName` empty).
   VERIFIED: the `CST` extensible attribute sources (`LINE_SRC_ATTRIBUTE_CHAR41` and similar) work as templates.
2. Import route: an FSCR project with an active Run Book that holds the task "Manage Sources". VERIFIED.
3. No REST resource was checked for sources; the export is the proof (GUESS that none is needed).

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_SOURCES --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Files (VERIFIED): `XLA_STANDARD_SOURCE.csv` (one row per source; key `ApplicationShortName` + `SourceCode` +
`SourceTypeCode`) and `XLA_STANDARD_SOURCE_TRANSLATION.csv` (one row per source and language, parent key columns
prefixed `XLA_STANDARD_SOURCE.`). Show rows only with `inspect_export.py` (it hides CreatedBy/LastUpdatedBy).

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <CODE>`
must print no `row:` line. A row with the same key would be updated, not added.

## Build rows (copy a template source, change only code, name, description; disable it)
```python
import zipfile, glob, csv, io, json
z = zipfile.ZipFile(glob.glob("<RUN>/before/*.zip")[0])
def rows(n): return list(csv.DictReader(io.StringIO(z.read(n).decode("utf-8-sig"))))
s = [r for r in rows("XLA_STANDARD_SOURCE.csv") if r["SourceCode"] == "<TEMPLATE>"][0]
t = [r for r in rows("XLA_STANDARD_SOURCE_TRANSLATION.csv") if r["SourceCode"] == "<TEMPLATE>"][0]
for r in (s, t):
    for k in ("CreatedBy", "LastUpdatedBy", "LastUpdateLogin", "CreationDate", "LastUpdateDate"):
        r[k] = ""
s.update(SourceCode="<CODE>", Name="<NAME>", Description="<DESC>", EnabledFlag="N")
t.update({"XLA_STANDARD_SOURCE.SourceCode": "<CODE>", "SourceCode": "<CODE>", "Name": "<NAME>", "Description": "<DESC>"})
json.dump({"XLA_STANDARD_SOURCE.csv": [s], "XLA_STANDARD_SOURCE_TRANSLATION.csv": [t]}, open("<RUN>/rows.json", "w"), indent=1)
```
Values kept from the template (VERIFIED): `ApplicationShortName` `CST`, `SourceTypeCode` `S`, `DatatypeCode` `C`,
`KeyFlexfieldFlag` `N`, `SumFlag` / `TranslatedFlag` / `EntityStateTrans` `false`, `VisibleFlag` `true`, translation
`Language` / `SourceLang` `US`. `EnabledFlag` `N` was accepted (VERIFIED).
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <PREFIX> --stamp-now --out <RUN>/source.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/source.zip --match <CODE>` shows one
`row:` per CSV (2 in total).
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/source.zip --project-root <PROJECT_ROOT> --task-name "Manage Sources" --run-dir <RUN>/import`
No typing needed. Expected (VERIFIED): status contains `Succeeded` (written with an icon), total 1, loaded 1, failed 0
(the two CSVs count as one business object "Source"); about 2 minutes. Keep `fsm_process_id`.
Never import the same ZIP twice; if `<RUN>/import/` already holds `upload.txt` or `import_result.json`, do not upload
again (use `--resume-id` to read the result).

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_SOURCES --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <PREFIX>`
   The last line must be `SUMMARY added_prefix_rows=2 removed_or_changed_existing_rows=0 -> PASS` (one row in each CSV).
3. `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/after/*.zip --match <CODE>` shows the source with `EnabledFlag` `N`.

## Rules and limits
- New sources only; never put an existing source row in the ZIP (an FSM import merges by key = update of a seeded source).
- The new source is registered under the template's application (`CST` in the test) and appears in that application's
  source lists; it has no event class assignment and no column mapping, so no rule uses it and accounting is unchanged.
- There is no delete through this route; leave the test source disabled.
- Do not copy a source with `SourceColumnName` / `PlsqlFunctionName` values unless you know the mapping (GUESS: not tested).
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Template `LINE_SRC_ATTRIBUTE_CHAR41` (CST, text); new source `FSCRT_SS_GF_SO1`, disabled -> data loader request
UCMFA04586989, FSM ProcessId 4504074, Succeeded 1/1; compare PASS (`added_prefix_rows=2`, 0 changed).
