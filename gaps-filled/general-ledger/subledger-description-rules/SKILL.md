# Manage Description Rules (XLA_MANAGE_DESCRIPTION_RULE) - FSM CSV

## What it is and when to use
A subledger accounting description rule builds the header or line description of a subledger journal entry from
literals and sources (for example "Supplier" + supplier name + ", Invoice Number" + invoice number). A rule belongs to
one subledger application (for example AP) and is used only when a journal entry rule set or journal line rule points
to it. Use this skill to create a NEW description rule through the FSM setup task CSV import, by copying a working rule
and changing only its code, name and description. It never updates an existing rule. VERIFIED (loaded and read back live).

A new rule that no journal entry rule set uses changes nothing for anyone (it is not used in accounting until you
attach it and activate the subledger accounting method).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Description Rules" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<SRC_RULE>` | code of a working rule in the before export to copy | `MY_INV_DESC` |
| `<APP>` | its application short name (`ApplicationShortName`) | `AP` |
| `<CODE>` | new rule code: upper case, no spaces, max 30 characters | `MYCO_DR1` |
| `<NAME>` | new rule name | `MYCO_DR1 Invoice Description` |
| `<DESC>` | new rule description | `Test description rule` |

## Run notes
Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>/before <RUN>/after`. One export ZIP per folder. The export file name holds
the environment name, which the export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. A working description rule for `<APP>` in the before export (round trip; its sources and literals are already valid
   for that application). VERIFIED. Prefer a rule with one priority row and no condition rows
   (`XLA_DESCRIPTION_COND.csv` empty for it): the condition rows add many more columns.
2. Import route: an FSCR project with an active Run Book that holds the task "Manage Description Rules". VERIFIED.
3. No other prerequisite: application, sources and the AMB context (`DEFAULT`) are copied from the working rule.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_DESCRIPTION_RULE --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`

Files (VERIFIED), all keyed by `AmbContextCode` + `DescriptionRuleCode` + `ApplicationShortName`; child files repeat the
parent key in `XLA_DESCRIPTION.*` columns:
| CSV | One row per |
|---|---|
| `XLA_DESCRIPTION.csv` | rule (`Name`, `Description`, `DescriptionRuleTypeCode` = `C` user rule, `EnabledFlag`) |
| `XLA_DESCRIPTION_TRANSLATION.csv` | rule and language (`Language`/`SourceLang` = `US`, `Name`, `Description`) |
| `ORA_XLA_DESCRIPTION_RULE_PRIORITY.csv` | priority of a rule (`UserSequence` 1, 2 ...) |
| `XLA_DESCRIPTION_DETAIL.csv` | piece of the description inside a priority: `ValueTypeCode` `L` = literal (`Literal`), `S` = source (`SourceCode`, `SourceTypeCode` `S`, `SourceApplicationShortName`) |
| `XLA_DESCRIPTION_DETAIL_TRANSLATION.csv` | detail and language (`Literal` for literal pieces, empty for sources) |
| `XLA_DESCRIPTION_COND.csv` | condition line of a priority (optional) |

When you show rows, hide CreatedBy/LastUpdatedBy/LastUpdateLogin (`inspect_export.py` does this):
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --rows 3`

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <CODE>` prints no `row:` line,
so the code is free. A row with an existing code would update that rule.

## Build rows (JSON)
Copy every row of `<SRC_RULE>` from the five files (not COND unless the rule has conditions), empty the who-columns,
replace the code in `DescriptionRuleCode` and in every `*.DescriptionRuleCode` parent column, set the new name in `Name`
and `XLA_DESCRIPTION.Name`, the new description, and `EnabledFlag` = `N` (disabled test rule; VERIFIED it loads and stays `N`).
```python
import zipfile, glob, csv, io, json
SRC, APP, CODE, NAME, DESC = "<SRC_RULE>", "<APP>", "<CODE>", "<NAME>", "<DESC>"
z = zipfile.ZipFile(glob.glob("<RUN>/before/*.zip")[0])
WHO = ("CreatedBy", "LastUpdatedBy", "LastUpdateLogin", "CreationDate", "LastUpdateDate")
res = {}
for n in ("XLA_DESCRIPTION.csv", "XLA_DESCRIPTION_TRANSLATION.csv", "ORA_XLA_DESCRIPTION_RULE_PRIORITY.csv",
          "XLA_DESCRIPTION_DETAIL.csv", "XLA_DESCRIPTION_DETAIL_TRANSLATION.csv"):
    rows = list(csv.DictReader(io.StringIO(z.read(n).decode("utf-8-sig"))))
    key, app = ("DescriptionRuleCode", "ApplicationShortName") if n == "XLA_DESCRIPTION.csv" else \
               ("XLA_DESCRIPTION.DescriptionRuleCode", "XLA_DESCRIPTION.ApplicationShortName")
    sel = [dict(r) for r in rows if r[key] == SRC and r[app] == APP]
    for r in sel:
        for k in WHO:
            if k in r: r[k] = ""
        for k in r:
            if k.endswith("DescriptionRuleCode") and r[k] == SRC: r[k] = CODE
            if k in ("Name", "XLA_DESCRIPTION.Name"): r[k] = NAME
            if k == "Description": r[k] = DESC
            if k == "EnabledFlag": r[k] = "N"
    res[n] = sel
json.dump(res, open("<RUN>/rows.json", "w"), indent=1)
print({k: len(v) for k, v in res.items()})
```
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <CODE> --stamp-now --max-len 30 --out <RUN>/rule.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/rule.zip --match <CODE>` shows one
`row:` per copied row (1 + 1 + 1 + details + detail translations), and
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/rule.zip --match <SRC_RULE>` shows none
(never re-send the source rule's rows).
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/rule.zip --project-root <PROJECT_ROOT> --task-name "Manage Description Rules" --run-dir <RUN>/import`
No typing needed. Expected (VERIFIED): status contains `Succeeded` (written with an icon), `failed` 0; the log says
"Detail Object: DescriptionRule ... A total of 1 rows were processed. 0 rows of them failed" (FSM counts the rule as
1 row; the `total`/`loaded` figures count objects, 4 in the test). Keep `fsm_process_id`. Never import the same ZIP twice.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_DESCRIPTION_RULE --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser > <RUN>/after.log 2>&1`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CODE>`
   The last line must be `SUMMARY added_prefix_rows=<N> removed_or_changed_existing_rows=0 -> PASS`, where `<N>` is the
   number of rows in the ZIP (15 for a rule with one priority and 6 details: 1+1+1+6+6).
3. `inspect_export.py <RUN>/after/*.zip --match <CODE>` shows `EnabledFlag` `N` and the copied sources/literals.
No REST resource for description rules was used (GUESS: none is published); the export is the proof.

## Rules and limits
- New rules only, with your own code. Never put an existing rule's rows in the ZIP: the import merges by key and would
  update it.
- Code: upper case, no spaces, max 30 characters (subledger accounting code limit; `--max-len 30` enforces it). GUESS
  for the exact limit; a 15-character code loaded fine (VERIFIED).
- Keep the copied rule's application, AMB context and sources; sources must belong to that application's event model.
  Changing sources is GUESS.
- A disabled rule (`EnabledFlag` `N`) that no journal entry rule set uses affects no accounting.
- No delete through this route. To retire a test rule, leave it disabled.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Copied an AP rule with 1 priority and 6 details (3 literals, 3 sources) as `FSCRT_SS_GF_DR1`, disabled ->
FSM ProcessId 4503409, Succeeded, 0 failed (first try); compare `SUMMARY added_prefix_rows=15 removed_or_changed_existing_rows=0 -> PASS`.
