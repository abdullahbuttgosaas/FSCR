# Manage Accounting Methods (XLA_MANAGE_ACCOUNTING_METHOD) - FSM CSV

## What it is and when to use
A subledger accounting method (Accounting Methods Builder) is a named set of journal entry rule set assignments, one per
subledger application / event class / event type, for one chart of accounts. A ledger uses exactly one accounting
method. Use this skill to create a NEW user-defined accounting method (header + translation, no rule set assignments)
through the FSM setup task CSV import, by copying a working user-defined method header and changing only the code, name,
description and enabled flag. It never updates an existing method and never assigns the method to a ledger.
VERIFIED (loaded and read back live).

A method does nothing until a ledger uses it (Specify Ledger Options). This skill never does that, and loads the new
method disabled, so a test method changes no accounting.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Accounting Methods" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<SRC>` | `AccountingMethodCode` of a working user-defined method (`AccountingMethodTypeCode=C`) in the before export to copy | `MY_METHOD` |
| `<CODE>` | new method code, your prefix, at most 30 characters (GUESS: VARCHAR2(30) like other AMB codes; 15 characters VERIFIED) | `MYCO_AM1` |
| `<NAME>` / `<DESC>` | new name and description | `MYCO_AM1` / `MYCO test accounting method` |

## Run notes
Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python` with `PYTHONUTF8=1`). Helper scripts:
`gaps-filled/common-features/scripts/`. First create the run folder: `mkdir -p <RUN>/before <RUN>/after <RUN>/am`.
One export ZIP per folder; its file name holds the environment name, which the export command also prints: never share
either. Never print the export metadata XML.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. Import route: an FSCR project with an active Run Book that holds the task (`<PROJECT_ROOT>`).
2. A working user-defined method to copy (`<SRC>`) from the before export. Its chart of accounts
   (`AccountingCoaStrInstCode`, the chart of accounts structure instance code) must exist; copying it unchanged from a
   method Oracle exported is the proof (VERIFIED). Never invent a chart of accounts code.
3. No REST resource for accounting methods was found; the export is the only read route (GUESS: none exists).

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_ACCOUNTING_METHOD --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`

Files (VERIFIED), keyed by AccountingMethodTypeCode + AccountingMethodCode:
- `XLA_ACCOUNTING_METHOD.csv` - header: AccountingMethodCode, AccountingMethodTypeCode, Name, Description, EnabledFlag,
  TransactionCoaStrInstCode, AccountingCoaStrInstCode (+ who-columns)
- `XLA_ACCOUNTING_METHOD_TRANSLATION.csv` - name/description per language (parent key repeated with `XLA_ACCOUNTING_METHOD.` prefix)
- `ORA_XLA_SLAM_JE_RULE_SETS.csv` - journal entry rule set assignments (ApplicationShortName, EventClassCode,
  EventTypeCode, JournalRuleSetTypeCode, JournalRuleSetCode, StartDateActive, EndDateActive) - several hundred per method

Only user-defined methods (type `C`) are exported; seeded methods (type `S`) are not. Some exported methods have no rule
set assignments at all, so a header-only method is valid (VERIFIED: loaded without any assignment).

List methods: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --rows 20`
(hides CreatedBy/LastUpdatedBy/LastUpdateLogin). Show rows of one method: `... --match <SRC>`.

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <CODE>` prints no `row:` line.
A row with the same key would update an existing method.

## Build rows (JSON)
Take the header and translation rows of `<SRC>` (NOT its rule set assignments), empty the who-columns, put `<CODE>` in
every column ending in `AccountingMethodCode`, set Name/Description, and `EnabledFlag=N`.
```python
import zipfile, glob, csv, io, json
SRC, CODE, NAME, DESC = "<SRC>", "<CODE>", "<NAME>", "<DESC>"
z = zipfile.ZipFile(glob.glob("<RUN>/before/*.zip")[0])
WHO = ("CreatedBy", "LastUpdatedBy", "LastUpdateLogin", "CreationDate", "LastUpdateDate")
res = {}
for n in ("XLA_ACCOUNTING_METHOD.csv", "XLA_ACCOUNTING_METHOD_TRANSLATION.csv"):
    out = []
    for r in csv.DictReader(io.StringIO(z.read(n).decode("utf-8-sig"))):
        if r["AccountingMethodCode"] != SRC:
            continue
        for k in r:
            if k in WHO: r[k] = ""
            if k.endswith("AccountingMethodCode"): r[k] = CODE
        r["Name"], r["Description"] = NAME, DESC
        if "EnabledFlag" in r: r["EnabledFlag"] = "N"
        out.append(r)
    res[n] = out
json.dump(res, open("<RUN>/rows.json", "w"), indent=1)
print({n: len(v) for n, v in res.items()})   # expect 1 and 1 (one per installed language)
```
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <CODE> --stamp-now --max-len 30 --out <RUN>/am/am.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/am/am.zip --rows 10` - 2 `row:` lines,
both hold `<CODE>`, none holds `<SRC>`; `ORA_XLA_SLAM_JE_RULE_SETS.csv: 0 rows`.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/am/am.zip --project-root <PROJECT_ROOT> --task-name "Manage Accounting Methods" --run-dir <RUN>/import`
No typing needed. Expected (VERIFIED): status contains `Succeeded` (written with an icon), total 2, loaded 2, failed 0;
the log says object `AcctgMethod` with "A total of 1 rows were processed". Keep `fsm_process_id`. Never import the
same ZIP twice; if the run stops after the upload, use `gf_import.py ... --resume-id <UCMFA id>` or check with a new export.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_ACCOUNTING_METHOD --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser > <RUN>/after.log 2>&1`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CODE>`
   The last line must be `SUMMARY added_prefix_rows=2 removed_or_changed_existing_rows=0 -> PASS` (VERIFIED).
3. `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/after/*.zip --match <CODE>` shows the header with `EnabledFlag` `N` and the US translation.

## Rules and limits
- New methods only. Never re-send an existing method's header, translation or assignment rows (FSM merges by key = update).
- Do not copy the source's rule set assignments: they are not needed (VERIFIED) and every one is a reference into
  seeded/shared rule sets. If ever needed, add at most one assignment row, keyed to your `<CODE>`.
- Keep the new method disabled (`EnabledFlag=N`, accepted VERIFIED) and never assign it to a ledger.
- AccountingMethodTypeCode `C` = user defined (VERIFIED); `S` = seeded, never loaded.
- No delete through this route. A test method stays; it is harmless while disabled and unassigned.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Copied header + US translation of a user-defined method (chart of accounts copied unchanged, no rule set assignments) to
`FSCRT_SS_GF_AM1`, `EnabledFlag=N` -> FSM ProcessId 4507108 (request UCMFA04589319), Succeeded 2/2, 0 failed, about
1 minute; compare `SUMMARY added_prefix_rows=2 removed_or_changed_existing_rows=0 -> PASS`.
