# Manage Subledger Journal Entry Rule Sets (XLA_MANAGE_SUBLEDGER_JOURNAL_ENTRY_RULE_SET) - FSM CSV

## What it is and when to use
A subledger journal entry rule set (Accounting Methods Builder) says, for one subledger application, event class and
event type, which header accounting attributes (for example GL date), journal line rules, account rules, description
rules and supporting references make up the journal entry. Use this skill to create a NEW rule set through the FSM setup
task CSV import, by copying a working rule set with all its child rows and changing only the rule set code, name and
description. It never updates an existing rule set. VERIFIED (loaded and read back live).

A rule set does nothing until an accounting method uses it (Manage Accounting Methods). This skill never assigns it to a
method, so a test rule set changes no accounting.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Subledger Journal Entry Rule Sets" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<SRC>` | `JournalRuleSetCode` of a working rule set in the before export to copy (prefer a small one: few child rows) | `MIS_001` |
| `<CODE>` | new rule set code, your prefix, at most 30 characters (GUESS: column is VARCHAR2(30) like other AMB codes; 15 characters VERIFIED) | `MYCO_JE1` |
| `<NAME>` / `<DESC>` | new name and description | `MYCO_JE1` / `MYCO test rule set` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python` with `PYTHONUTF8=1`). Helper scripts:
`gaps-filled/common-features/scripts/`. First create the run folder: `mkdir -p <RUN>/before <RUN>/after`. One export ZIP
per folder; its file name holds the environment name, which the export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. Import route: an FSCR project with an active Run Book that holds the task (`<PROJECT_ROOT>`).
2. A working rule set to copy (`<SRC>`), from the before export. Its application, event class/type, chart of accounts
   (`AccountingCoaStrInstCode`), journal line rules and account rules must already exist; copying them unchanged from a
   rule set that Oracle exported is the proof (VERIFIED). Never invent codes.
3. No REST resource for rule sets was found; the export is the only read route.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_SUBLEDGER_JOURNAL_ENTRY_RULE_SET --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`

Files (VERIFIED), all keyed by AmbContextCode + ApplicationShortName + EventClassCode + EventTypeCode +
JournalRuleSetTypeCode + JournalRuleSetCode; child files repeat the parent key with `XLA_JOURNAL_TEMPLATE.` (and
`ORA_XLA_JERS_JLR_ASSIGNS.`) prefixes:
- `XLA_JOURNAL_TEMPLATE.csv` - the rule set header (Name, Description, StatusCode, CompileStatusCode,
  AccountingCoaStrInstCode, DescriptionRuleCode, LockingStatusFlag ...)
- `XLA_JOURNAL_TEMPLATE_TRANSLATION.csv` - name/description per language
- `ORA_XLA_JERS_HDR_ACCTS.csv` - header accounting attribute assignments (for example GL_DATE)
- `ORA_XLA_JERS_JLR_ASSIGNS.csv` - journal line rule assignments
- `ORA_XLA_JERS_JLR_SEG_RULES.csv` - account rule per journal line rule
- `ORA_XLA_JERS_JLR_SREFS.csv` - supporting references per journal line rule

List the rule sets and their sizes: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --rows 20`
(hides CreatedBy/LastUpdatedBy/LastUpdateLogin). Show rows of one rule set: `... --match <SRC>`.

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <CODE>` prints no `row:` line.
A row with the same key would update an existing rule set.

## Build rows (copy a working rule set with all its child rows)
Take every row whose `JournalRuleSetCode` = `<SRC>` from every CSV, empty the who-columns, put `<CODE>` in every column
that ends in `JournalRuleSetCode` (including the `XLA_JOURNAL_TEMPLATE.` and `ORA_XLA_JERS_JLR_ASSIGNS.` parent-key
columns), set Name/Description, and set `StatusCode=INCOMPLETE`, `CompileStatusCode=N`. Keep everything else
(application, event class/type, journal line rules, account rules, chart of accounts). Note: a source rule set can exist
for more than one event class with the same code; if so, also filter on EventClassCode/EventTypeCode.
```python
import zipfile, glob, csv, io, json
SRC, CODE, NAME, DESC = "<SRC>", "<CODE>", "<NAME>", "<DESC>"
z = zipfile.ZipFile(glob.glob("<RUN>/before/*.zip")[0])
WHO = ("CreatedBy", "LastUpdatedBy", "LastUpdateLogin", "CreationDate", "LastUpdateDate")
res = {}
for n in z.namelist():
    if not n.endswith(".csv"):
        continue
    out = []
    for r in csv.DictReader(io.StringIO(z.read(n).decode("utf-8-sig"))):
        if r["JournalRuleSetCode"] != SRC:
            continue
        for k in r:
            if k in WHO: r[k] = ""
            if k.endswith("JournalRuleSetCode"): r[k] = CODE
        if "Name" in r: r["Name"] = NAME
        if "Description" in r: r["Description"] = DESC
        if "StatusCode" in r: r.update(StatusCode="INCOMPLETE", CompileStatusCode="N")
        out.append(r)
    if out:
        res[n] = out
json.dump(res, open("<RUN>/rows.json", "w"), indent=1)
print({n: len(v) for n, v in res.items()})
```
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <CODE> --stamp-now --max-len 30 --out <RUN>/jers.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/jers.zip --rows 100` - every `row:`
holds `<CODE>`, none holds `<SRC>`.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/jers.zip --project-root <PROJECT_ROOT> --task-name "Manage Subledger Journal Entry Rule Sets" --run-dir <RUN>/import`
No typing needed. Expected (VERIFIED): status contains `Succeeded` (written with an icon), total = loaded = number of
rows in the ZIP, failed 0; the log says object `JournalEntryRuleSet` with "A total of 1 rows were processed" (one rule
set). Keep `fsm_process_id`. Never import the same ZIP twice; if the run stops after the upload, use
`gf_import.py ... --resume-id <UCMFA id>` or check with a new export.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_SUBLEDGER_JOURNAL_ENTRY_RULE_SET --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser > <RUN>/after.log 2>&1`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <CODE>`
   The last line must be `SUMMARY added_prefix_rows=<rows in ZIP> removed_or_changed_existing_rows=0 -> PASS`
   (5 for a rule set with one line rule and no supporting references).
3. `inspect_export.py <RUN>/after/*.zip --match <CODE>` shows the header with `StatusCode` `INCOMPLETE`, `CompileStatusCode` `N`.

## Rules and limits
- New rule sets only. Never re-send an existing rule set's rows (FSM merges by key = update). Rule sets with
  `LockingStatusFlag=Y` or seeded type `S` are not to be copied over.
- Keep the new rule set INCOMPLETE and never assign it to an accounting method: then it changes no accounting. Activating
  it (Validate in the UI) or assigning it is outside this skill.
- StatusCode values seen: ACTIVE, INCOMPLETE, INERROR; CompileStatusCode Y / N / E. JournalRuleSetTypeCode `C` = user
  defined. VERIFIED.
- No delete through this route. A test rule set stays; it is harmless while unassigned.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Copied rule set `MIS_001` (CST, event class MISCELLANEOUS_TRANSACTION, type MISCELLANEOUS_RECEIPT; 1 header attribute,
1 journal line rule, 1 account rule, 1 translation) to `FSCRT_SS_GF_JE1`, INCOMPLETE -> FSM ProcessId 4503502
(request UCMFA04586634), Succeeded 5/5, 0 failed; compare `SUMMARY added_prefix_rows=5 removed_or_changed_existing_rows=0 -> PASS`.
