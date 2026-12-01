# Manage Transaction Account Definitions (XLA_MANAGE_TRANSACTION_ACCOUNT_DEFINITION) - FSM CSV

## What it is and when to use
A transaction account definition (TAD) tells the Transaction Account Builder which account rule (segment rule) fills each
transaction account type (for example ACCRUAL, CHARGE, VARIANCE) for one subledger application and one chart of accounts.
It is used only when it is assigned (for example in the subledger's accounting options or a business-unit setting).
Use this skill to create a NEW, unassigned definition through the FSM setup task CSV import by copying a working one
(round trip). It never updates an existing definition. VERIFIED (loaded and read back live).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Transaction Account Definitions" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<SRC>` | code of a working definition in the before export to copy | |
| `<NEW>` | new definition code, starts with your test prefix | `MYCO_TA1` |
| `<PREFIX>` | your test prefix, the start of `<NEW>` | `MYCO_` |
| `<NAME>` / `<DESC>` | new name and description | `MYCO_TA1 Test Definition` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before/`, `<RUN>/after/`); its name holds
the environment name, which the export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. A working definition to copy (`<SRC>`) for the application and chart you want: it brings valid account types and
   segment rules. Take it from the before export (below). VERIFIED.
2. The segment rules it references already exist (they do, because the copied definition uses them). The copy only
   references them; it does not change them. VERIFIED.
3. Import route: an FSCR project with an active Run Book that holds the task.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_TRANSACTION_ACCOUNT_DEFINITION --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Files (VERIFIED):
- `XLA_TAB_ACCT_DEF.csv`: one row per definition. Key `ApplicationShortName, AmbContextCode, AccountDefinitionCode,
  AccountDefinitionTypeCode`; also `Name`, `Description`, `Status`, `ChartOfAccountStrInstCode`.
- `XLA_TAB_ACCT_DEF_TRANSLATION.csv`: one row per definition and language (`Name`, `Description`, `Language`, `SourceLang`).
- `XLA_TAB_ACCT_DEF_DETAIL.csv`: one row per account type and segment (`AccountTypeCode`, `FlexfieldSegmentCode` = `ALL`
  or a segment code such as `SEGMENT1`, `SegmentRuleCode`, `SegmentRuleTypeCode`, `SegmentRuleApplicationShortName`).
The child files repeat the parent key in `XLA_TAB_ACCT_DEF.*` columns AND in their own `AccountDefinitionCode` column.
Show rows with `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --rows 20` (it hides
CreatedBy/LastUpdatedBy/LastUpdateLogin). No enabled/disabled flag exists in these files.

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <NEW>` must print no `row:` line.
A row with the same key would update that definition.

## Build rows (JSON)
Copy `<SRC>` with all its detail and translation rows; empty the who-columns; change only the code, name and description
in every column that holds them. Keep application, context, type code (`C`), chart, account types and segment rules.
```python
import zipfile, glob, csv, io, json
RUN, SRC, NEW, NAME, DESC = "<RUN>", "<SRC>", "<NEW>", "<NAME>", "<DESC>"
z = zipfile.ZipFile(glob.glob(RUN + "/before/*.zip")[0])
WHO = ("CreatedBy", "LastUpdatedBy", "LastUpdateLogin", "CreationDate", "LastUpdateDate")
out = {}
for f in ("XLA_TAB_ACCT_DEF.csv", "XLA_TAB_ACCT_DEF_TRANSLATION.csv", "XLA_TAB_ACCT_DEF_DETAIL.csv"):
    key = "AccountDefinitionCode" if f == "XLA_TAB_ACCT_DEF.csv" else "XLA_TAB_ACCT_DEF.AccountDefinitionCode"
    rows = []
    for r in csv.DictReader(io.StringIO(z.read(f).decode("utf-8-sig"))):
        if r[key] != SRC:
            continue
        for k in WHO:
            r[k] = ""
        for k in ("AccountDefinitionCode", "XLA_TAB_ACCT_DEF.AccountDefinitionCode"):
            if k in r:
                r[k] = NEW
        if "Name" in r: r["Name"] = NAME
        if "Description" in r: r["Description"] = DESC
        rows.append(r)
    out[f] = rows
json.dump(out, open(RUN + "/rows.json", "w"), indent=1)
```
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <PREFIX> --stamp-now --out <RUN>/tad.zip`
Check: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/tad.zip --match <PREFIX>` shows 1 definition
row, 1 translation row and one detail row per copied account type/segment; no row of another definition.

## Import
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/tad.zip --project-root <PROJECT_ROOT> --task-name "Manage Transaction Account Definitions" --run-dir <RUN>/import`
No typing needed. Expected (VERIFIED): status contains `Succeeded` (written with an icon), `total 2, loaded 2, failed 0`.
The counts are FSM business objects, not CSV rows: "Subledger Transaction Account Rule Set" (detail object
AccountDefinition, 1 row processed) and "Subledger Transaction Account Rule Set Assignment" ("already processed").
Keep `fsm_process_id`. Never import the same ZIP twice.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_TRANSACTION_ACCOUNT_DEFINITION --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <PREFIX>`
   Expected last line with a 5-account-type source: `SUMMARY added_prefix_rows=7 removed_or_changed_existing_rows=0 -> PASS`
   (1 definition + 1 translation + 5 detail rows; in general 2 + number of detail rows).
3. `inspect_export.py <RUN>/after/*.zip --match <NEW>` shows the definition with `Status` = `INCOMPLETE` (see below).
No REST resource for transaction account definitions was used; the export is the proof. GUESS: none exists.

## Rules and limits
- New definitions only, never re-send rows of an existing definition (the import merges by key = update).
- Status: the import stores the new definition as `INCOMPLETE` even when the copied row says `ACTIVE` (VERIFIED). It is
  then not usable until validated in the UI, which is a safe state for a test.
- More than one definition per application and chart is allowed (VERIFIED: the before export already had two for the same
  application and chart, and the third loaded).
- Do not assign the new definition (accounting options, business-unit settings): that would change which accounts other
  people's transactions get.
- No delete through this route.
- Code length: a 15-character code loaded (VERIFIED). GUESS: maximum 30 characters, like other subledger accounting codes.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Copied a working Purchasing (`PO`) definition with 5 detail rows (account types ACCRUAL, CHARGE, DEST_CHARGE,
DEST_VARIANCE, VARIANCE, segment `ALL`) as `FSCRT_SS_GF_TA1` -> FSM ProcessId 4503471, Succeeded 2/2 objects, 0 failed;
compare `SUMMARY added_prefix_rows=7 removed_or_changed_existing_rows=0 -> PASS`; stored status INCOMPLETE; not assigned.
