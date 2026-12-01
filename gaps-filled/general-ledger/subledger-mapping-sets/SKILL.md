# Manage Mapping Sets (XLA_MANAGE_MAPPING_SET) - FSM CSV

## What it is and when to use
A subledger accounting mapping set maps one or more input values (from a source, such as the AP invoice line
description) to an output: a segment value or a whole account. Account rules use mapping sets; a mapping set that no
account rule uses changes nothing for anyone. Use this skill to create a NEW mapping set (header, input source, value
assignment for one chart of accounts, translation and values) through the FSM setup task CSV import. It never updates
an existing mapping set. VERIFIED (loaded and read back live).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Mapping Sets" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<MS>` | new mapping set code: upper case, max 30 characters, starts with your test prefix | `MYCO_MS1` |
| `<SRC_MS>` | code of a working mapping set in the before export to copy (same output type you want) | a customer-owned (`OwnerCode` = `C`) segment mapping set |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before/*.zip`, `<RUN>/after/*.zip`); its name
holds the environment name, which the export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. A working mapping set `<SRC_MS>` in the before export with the input source, chart of accounts and segment you want
   (round trip: its subledger application, source, `CoaStrInstCode`, `FlexfieldSegmentCode` and output values are known to
   be valid). VERIFIED.
2. Import route: an FSCR project with an active Run Book that holds the task "Manage Mapping Sets". VERIFIED.
No REST resource for mapping sets was found; the FSM export is the read and the proof.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_MAPPING_SET --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Files (VERIFIED), one package shared with the task "Manage Transaction Account Types":
- `XLA_MAPPING_SET.csv` header, key `AmbContextCode` + `ApplicationShortName` + `MappingSetCode`; `FlexfieldAssignModeCode`
  `S` = segment output, `A` = account output; `NumInputs`; `OwnerCode` `C` customer / `S` Oracle seeded.
- `XLA_MAPPING_SET_TRANSLATION.csv` name/description per language.
- `ORA_XLA_MAPPING_SET_INPUT_SOURCE.csv` input source per `InputSeq` (`SourceApplicationShortName`, `SourceTypeCode`, `SourceCode`).
- `ORA_XLA_MAPPING_SET_VALUE_ASSIGNMENT.csv` chart of accounts (`CoaStrInstCode`), segment (`FlexfieldSegmentCode`), default output (`DefaultConstant`).
- `XLA_MAPPING_SET_VALUES.csv` the mappings: `InputValueConstant1..10`, `ConcatInput`, `InputHash`, `ValueConstant` (segment
  output) or `ValueCodeCombinationSegments` (account output), `FlavorStrInstanceNumber` (`SG_TYPE_<COA>` / `AC_TYPE_<COA>`), `StripeId` (one per chart of accounts, shared by many mapping sets: not a key).
- `XLA_TAB_ACCT_TYPE.csv` and `XLA_GL_LEDGER.csv`: technical pre-processing / clean-up batches (0 rows); leave empty.
Child CSVs carry the parent key in `XLA_MAPPING_SET.*` columns; with a new `<MS>` they point to your new header only.
Look: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <SRC_MS>` (hides user names).

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <MS>` prints no `row:` line.
A second row with an existing key would update that mapping set.

## Build rows (copy a working mapping set, change only code, name, description)
```python
import zipfile, glob, csv, io, json
RUN, SRC, NEW = "<RUN>", "<SRC_MS>", "<MS>"
z = zipfile.ZipFile(glob.glob(RUN + "/before/*.zip")[0])
out = {}
for n in z.namelist():
    if not n.endswith(".csv"): continue
    sel = [dict(r) for r in csv.DictReader(io.StringIO(z.read(n).decode("utf-8-sig"))) if r.get("MappingSetCode") == SRC]
    for r in sel:
        for k in ("CreatedBy", "LastUpdatedBy", "LastUpdateLogin", "CreationDate", "LastUpdateDate"):
            if k in r: r[k] = ""
        for k in ("MappingSetCode", "XLA_MAPPING_SET.MappingSetCode"):
            if k in r: r[k] = NEW
        if "Name" in r: r["Name"] = NEW + " test mapping set"
        if "Description" in r: r["Description"] = "test mapping set, used by no rule"
    if sel: out[n] = sel
json.dump(out, open(RUN + "/rows.json", "w"), indent=1)
```
Keep input values, `ConcatInput` and `InputHash` as copied (round trip; the hash belongs to the input value). VERIFIED.
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <MS> --stamp-now --max-len 30 --out <RUN>/ms.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/ms.zip --match <MS>` shows only `<MS>` rows
(1 header, 1 translation, 1 input source per input, 1 value assignment, N values).
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/ms.zip --project-root <PROJECT_ROOT> --task-name "Manage Mapping Sets" --run-dir <RUN>/import`
No typing needed. Expected (VERIFIED): status contains `Succeeded` (written with an icon), loaded = all rows, 0 failed;
log objects MappingSetBatch / MappingSet / PreProcessMSChildBatch (0 rows) / GlBulkCombinationsGT (0 rows) "Completed
successfully". Keep `fsm_process_id`. About 1 minute. Never import the same ZIP twice.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_MAPPING_SET --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <MS>`
   For 1 input and 2 values the last line must be `SUMMARY added_prefix_rows=6 removed_or_changed_existing_rows=0 -> PASS`.

## Rules and limits
- `MappingSetCode` upper case, max 30 characters (GUESS for the exact limit; 15 characters VERIFIED).
- New mapping sets only; never put an existing mapping set's row (header or child) in the ZIP: the import merges by key.
- A mapping set only has an effect when an account rule uses it; do not attach a test mapping set to a rule in use.
- Copy from a customer-owned (`OwnerCode` = `C`) mapping set; seeded (`S`) ones belong to Oracle's rules.
- No delete through this route; a test mapping set that no rule uses is harmless and can be left.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Copied a customer segment mapping set of application AP (1 input: AP source AIL_DESCRIPTION; output SEGMENT2 of one
chart; 2 values) as `FSCRT_SS_GF_MS1` -> data loader UCMFA04586587, FSM ProcessId 4503414, Succeeded 6/6;
compare `SUMMARY added_prefix_rows=6 removed_or_changed_existing_rows=0 -> PASS`.
