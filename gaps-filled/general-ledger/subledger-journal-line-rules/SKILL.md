# Manage Journal Line Rules (XLA_MANAGE_JOURNAL_LINE_RULE) - FSM CSV

## What it is and when to use
A subledger accounting journal line rule says how one line of a subledger journal entry is built for one event class
of one subledger application (for example AP, event class `INVOICES`): its accounting class (for example `LIABILITY`),
natural side (debit or credit), merge and transfer options, optional conditions, and the accounting attribute
assignments (which source gives the entered amount, currency, party and so on). Use this skill to create a NEW journal
line rule through the FSM setup task CSV import, by copying a working rule with all its accounting attribute rows and
changing only its code, name and description. It never updates an existing rule. VERIFIED (loaded and read back live).

A new journal line rule that no journal entry rule set uses changes nothing for anyone (it is not used in accounting
until you add it to a journal entry rule set and activate the subledger accounting method).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Journal Line Rules" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<SRC_RULE>` | code (`JournalLineRuleCode`) of a working rule in the before export to copy | `MY_CREDIT` |
| `<APP>` | its application short name (`ApplicationShortName`) | `AP` |
| `<CODE>` | new rule code: upper case, no spaces, max 30 characters | `MYCO_JL1` |
| `<NAME>` | new rule name, NEW and unique (it is part of the import key), max 30 characters: check the length (`<CODE> Test Rule` fits for a 16-character code) | `FSCRT_XX_GF_JL1 Test Rule` |
| `<DESC>` | new rule description | `Test journal line rule` |

## Run notes
Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>/before <RUN>/after`. One export ZIP per folder. The export file name holds
the environment name, which the export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. A working journal line rule for `<APP>` in the before export (round trip; its event class, accounting class and
   accounting attribute sources are already valid for that application's event model). VERIFIED. Prefer a rule with
   no condition rows: `XLA_JOURNAL_LINE_TYPE_COND.csv` has no `JournalLineRuleCode` column, so look for the rule's NAME
   in its `XLA_JOURNAL_LINE_RULE.Name` column (with the same application): no row there = no conditions. VERIFIED
   (two rules on the test environment have condition rows). Condition rows add about 50 columns.
2. Import route: an FSCR project with an active Run Book that holds the task "Manage Journal Line Rules". VERIFIED.
3. No other prerequisite: application, entity, event class, accounting class, AMB context (`DEFAULT`) and the
   accounting attribute sources are copied from the working rule.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_JOURNAL_LINE_RULE --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`

Files (VERIFIED). The parent key is `ApplicationShortName` + `EntityCode` + `EventClassCode` +
`JournalLineRuleTypeCode` + `Name` + `AmbContextCode` (note: the NAME, not the code, is in the key); child files repeat
it in `XLA_JOURNAL_LINE_RULE.*` columns; `ORA_XLA_JLT_ACCT_ATTRS.csv` also carries `JournalLineRuleCode`, the
condition file does not (it is keyed by the `XLA_JOURNAL_LINE_RULE.*` columns, including the Name):
| CSV | One row per |
|---|---|
| `XLA_JOURNAL_LINE_RULE.csv` | rule (`JournalLineRuleCode`, `Name`, `Description`, `JournalLineRuleTypeCode` `C` = user rule, `AccountingClassCode`, `NaturalSideCode` `C`/`D`, `EnabledFlag`, ...) |
| `XLA_JOURNAL_LINE_RULE_TRANSLATION.csv` | rule and language (`Language`/`SourceLang` = `US`, `Name`, `Description`) |
| `ORA_XLA_JLT_ACCT_ATTRS.csv` | accounting attribute assignment (`AccountingAttributeCode`, `SourceCode`, `SourceTypeCode`, `SourceApplicationShortName`, `EventClassDefaultFlag`); for example 24 for one AP invoice liability rule (the number varies by rule) |
| `XLA_JOURNAL_LINE_TYPE_COND.csv` | condition line of a rule (optional) |

When you show rows, hide CreatedBy/LastUpdatedBy/LastUpdateLogin (`inspect_export.py` does this):
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --rows 3`

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <CODE>` prints no `row:` line,
and the same for `--match "<NAME>"`, so code and name are free. A row with an existing name would update that rule.

## Build rows (JSON)
Copy the rule row, its translation row and ALL its `ORA_XLA_JLT_ACCT_ATTRS.csv` rows (not COND unless the rule has
conditions), empty the who-columns, replace the code in `JournalLineRuleCode`, the name in `Name` and
`XLA_JOURNAL_LINE_RULE.Name`, the description in `Description`, and set `EnabledFlag` = `N` (disabled test rule;
VERIFIED it loads and stays `N`). Keep application, entity, event class and accounting class.
```python
import zipfile, glob, csv, io, json
SRC, APP, CODE, NAME, DESC = "<SRC_RULE>", "<APP>", "<CODE>", "<NAME>", "<DESC>"
z = zipfile.ZipFile(glob.glob("<RUN>/before/*.zip")[0])
WHO = ("CreatedBy", "LastUpdatedBy", "LastUpdateLogin", "CreationDate", "LastUpdateDate")
res = {}
for n in ("XLA_JOURNAL_LINE_RULE.csv", "XLA_JOURNAL_LINE_RULE_TRANSLATION.csv", "ORA_XLA_JLT_ACCT_ATTRS.csv"):
    rows = list(csv.DictReader(io.StringIO(z.read(n).decode("utf-8-sig"))))
    if n == "XLA_JOURNAL_LINE_RULE.csv":
        sel = [dict(r) for r in rows if r["JournalLineRuleCode"] == SRC and r["ApplicationShortName"] == APP]
        src_name = sel[0]["Name"]
    else:
        sel = [dict(r) for r in rows if r["XLA_JOURNAL_LINE_RULE.Name"] == src_name
               and r["XLA_JOURNAL_LINE_RULE.ApplicationShortName"] == APP and r["JournalLineRuleCode"] == SRC]
    for r in sel:
        for k in WHO:
            if k in r: r[k] = ""
        for k in r:
            if k.endswith("JournalLineRuleCode") and r[k] == SRC: r[k] = CODE
            if k in ("Name", "XLA_JOURNAL_LINE_RULE.Name"): r[k] = NAME
            if k == "Description": r[k] = DESC
            if k == "EnabledFlag": r[k] = "N"
    res[n] = sel
json.dump(res, open("<RUN>/rows.json", "w"), indent=1)
print({k: len(v) for k, v in res.items()})
```
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <CODE> --stamp-now --max-len 30 --out <RUN>/rule.zip`
(The ZIP also holds a header-only `XLA_JOURNAL_LINE_TYPE_COND.csv`; that loaded fine. VERIFIED.)

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/rule.zip --match <CODE>` shows one
`row:` per copied row (1 + 1 + attribute rows), and `--match <SRC_RULE>` (and the source rule's name) shows none
(never re-send the source rule's rows).
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/rule.zip --project-root <PROJECT_ROOT> --task-name "Manage Journal Line Rules" --run-dir <RUN>/import`
No typing needed. Expected (VERIFIED): status contains `Succeeded` (written with an icon), `failed` 0; the log says
"Detail Object: JournalLineRule ... A total of 1 rows were processed. 0 rows of them failed" (FSM counts the rule as
1 row; the `total`/`loaded` figures count objects, 3 in the test, not CSV rows). Keep `fsm_process_id`. About 2 minutes.
Never import the same ZIP twice.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_JOURNAL_LINE_RULE --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser > <RUN>/after.log 2>&1`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CODE>`
   The last line must be `SUMMARY added_prefix_rows=<N> removed_or_changed_existing_rows=0 -> PASS`, where `<N>` is the
   number of rows in the ZIP (26 for a rule with 24 attribute rows: 1+1+24).
3. `inspect_export.py <RUN>/after/*.zip --match <CODE>` shows `EnabledFlag` `N`, the copied accounting class and the
   24 attribute assignments.
No REST resource for journal line rules was used (GUESS: none is published); the export is the proof.

## Rules and limits
- New rules only, with your own code AND your own name (the name is part of the import key). Never put an existing
  rule's rows in the ZIP: the import merges by key and would update it.
- Code: upper case, no spaces, max 30 characters (subledger accounting code limit; `--max-len 30` enforces it on codes).
  GUESS for the exact limit; a 15-character code and a 30-character name loaded fine (VERIFIED).
- Keep the copied rule's application, entity, event class, accounting class and attribute sources; sources must belong
  to that application's event model. Changing them is GUESS.
- Send ALL the source rule's `ORA_XLA_JLT_ACCT_ATTRS.csv` rows; leaving out required attributes is GUESS (likely refused
  or an invalid rule).
- A disabled rule (`EnabledFlag` `N`) that no journal entry rule set uses affects no accounting.
- No delete through this route. To retire a test rule, leave it disabled.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Copied an AP `INVOICES` `LIABILITY` rule with no conditions and 24 attribute rows as `FSCRT_SS_GF_JL1`, disabled ->
FSM ProcessId 4503461 (data loader request UCMFA04586610), Succeeded, total 3 / loaded 3 / failed 0 (first try);
compare `SUMMARY added_prefix_rows=26 removed_or_changed_existing_rows=0 -> PASS`.
