# Manage Account Rules (XLA_MANAGE_ACCOUNT_RULE) - FSM CSV

## What it is and when to use
An account rule (Subledger Accounting, also called an account derivation rule) tells a subledger application (AP, PO,
CST, CJM ...) which account combination or segment value to put on a journal line: from a source (for example the
invoice distribution account), a constant, a mapping set or another account rule, optionally under conditions.
Use this skill to create a NEW account rule through the FSM setup task CSV import, by copying a working rule (round
trip). It never updates an existing rule. A new account rule that no journal entry rule set uses changes no accounting.
VERIFIED (loaded and read back live).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Account Rules" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<SRC_CODE>` | SegmentRuleCode of a working rule in the before export (copy source): no conditions, one detail row | `EXP_ACCOUNT` |
| `<NEW_CODE>` | your new rule code: upper case, letters/digits/underscore, at most 30 characters | `MYCO_AR1` |

## Run notes
Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before/*.zip`, `<RUN>/after/*.zip`); its
file name holds the environment name, which the export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. A working account rule to copy, in the before export (next section), that has NO rows in `XLA_ADR_RULE_COND.csv`
   and exactly ONE row in `XLA_ADR_RULE_DETAIL.csv`. Its application (`ApplicationShortName`), chart of accounts
   (`StructureInstanceCode`), source (`ValueSourceCode`) or mapping set / constant already exist and are valid, so the
   copy needs no new IDs. Keep them unchanged. VERIFIED.
2. Import route: an FSCR project with an active Run Book that holds the task "Manage Account Rules".
No REST resource for account rules was used; the export is the read path. GUESS (not searched exhaustively).

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_ACCOUNT_RULE --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser > <RUN>/before.log 2>&1`
Files (VERIFIED), all keyed by `AmbContextCode` + `ApplicationShortName` + `SegmentRuleCode` + `SegmentRuleTypeCode`:
| CSV | One row per | Key columns |
|---|---|---|
| `XLA_ADR_RULE.csv` | rule (type of value, chart `StructureInstanceCode`, segment `FlexfieldSegmentCode`, `EnabledFlag`) | `AmbContextCode`, `ApplicationShortName`, `SegmentRuleCode`, `SegmentRuleTypeCode` |
| `XLA_ADR_RULE_TRANSLATION.csv` | rule and language (Name, Description) | `XLA_ADR_RULE.*` + `Language` |
| `XLA_ADR_RULE_DETAIL.csv` | priority line (`UserSequence`): value type, source / constant / mapping set / rule | `XLA_ADR_RULE.*` + `UserSequence` |
| `XLA_ADR_RULE_COND.csv` | condition line of a priority | `XLA_ADR_RULE.*` + `XLA_ADR_RULE_DETAIL.*` + `UserSequence` |
Show rows with `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --rows 3` (hides CreatedBy/LastUpdatedBy/LastUpdateLogin).
Seen values (VERIFIED): `AmbContextCode` = `DEFAULT`; `SegmentRuleTypeCode` = `C` (customer); `FlexfieldAssignModeCode`
`A` (whole account) or `S` (one segment, with `FlexfieldSegmentCode`); detail `ValueTypeCode` `S` source, `C` constant,
`M` mapping set, `A` account rule. In the detail CSV the child `ApplicationShortName` is empty; the parent column holds it.

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <NEW_CODE>` prints no `row:` line.
If it prints one, the code is taken: pick another (a second row with the same key would UPDATE that rule).

## Build rows (copy a working rule, rename it)
Copy the rows of `<SRC_CODE>` from all CSVs, empty the who-columns, change only the rule code (in every parent-key and
own-key `SegmentRuleCode` column, never `ValueSegmentRuleCode`), Name and Description, and set `EnabledFlag` = `N`.
```python
import zipfile, glob, csv, io, json
R, OLD, NEW = "<RUN>", "<SRC_CODE>", "<NEW_CODE>"
z = zipfile.ZipFile(glob.glob(R + "/before/*.zip")[0])
def rd(n): return list(csv.DictReader(io.StringIO(z.read(n).decode("utf-8-sig"))))
WHO = ("CreatedBy", "LastUpdatedBy", "LastUpdateLogin", "CreationDate", "LastUpdateDate")
out = {}
for n in ("XLA_ADR_RULE.csv", "XLA_ADR_RULE_TRANSLATION.csv", "XLA_ADR_RULE_DETAIL.csv", "XLA_ADR_RULE_COND.csv"):
    out[n] = []
    for r in rd(n):
        if r.get("XLA_ADR_RULE.SegmentRuleCode", r["SegmentRuleCode"]) != OLD:
            continue
        r = dict(r)
        for k in WHO: r[k] = ""
        for k in r:
            if k.endswith("SegmentRuleCode") and not k.startswith("Value") and r[k] == OLD:
                r[k] = NEW
        if "Name" in r: r["Name"] = NEW
        if "Description" in r: r["Description"] = NEW + " test account rule, not used by any rule set"
        out[n].append(r)
out["XLA_ADR_RULE.csv"][0]["EnabledFlag"] = "N"
json.dump(out, open(R + "/rows.json", "w"), indent=1)
```
Check: 1 rule, 1 translation, 1 detail, 0 condition rows. If the source application has several rules with the same
code (different `ApplicationShortName`), also filter on the application.
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <NEW_CODE> --stamp-now --max-len 30 --out <RUN>/acctrule.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/acctrule.zip --rows 5` shows only rows
with `<NEW_CODE>` (`XLA_ADR_RULE_COND.csv: 0 rows`).
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/acctrule.zip --project-root <PROJECT_ROOT> --task-name "Manage Account Rules" --run-dir <RUN>/import`
No typing needed. Expected (VERIFIED): status contains `Succeeded` (written with an icon), failed `0`; the log says
"Detail Object: AccountRule ... A total of 1 rows were processed. 0 rows of them failed" (the rule is counted once, child
rows load with it; `total`/`loaded` showed 3 objects, not CSV rows). About 100 seconds. Keep `fsm_process_id`.
Never import the same ZIP twice.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code XLA_MANAGE_ACCOUNT_RULE --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser > <RUN>/after.log 2>&1`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <NEW_CODE>`
   The last line must be `SUMMARY added_prefix_rows=3 removed_or_changed_existing_rows=0 -> PASS` (VERIFIED: 1 rule +
   1 translation + 1 detail; more if you copied a rule with more detail or condition rows).
3. `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/after/*.zip --match <NEW_CODE>` shows the rows;
   `EnabledFlag` is `N` (VERIFIED: the import keeps the disabled flag).

## Rules and limits
- New rules only. Never put an existing rule's rows in the ZIP (the import merges by key = update).
- Code: upper case, at most 30 characters (Subledger Accounting code limit; `--max-len 30` enforces it). A 15-character
  code loaded fine (VERIFIED); longer codes are GUESS.
- Keep `EnabledFlag` = `N` and do not add the rule to a journal entry rule set or journal line rule: then it changes no
  accounting. Enabling it is a later step, outside this skill.
- Only a copy of a rule without conditions and with one detail line was tested. Rules with conditions
  (`XLA_ADR_RULE_COND.csv`, which repeats the parent key and the detail key) or several priorities are GUESS.
- No delete through this route. Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Copied AP account rule `AAEXP_ACC` (whole account, value type source `AID_DIST_CCID`, no conditions, one detail row)
as `FSCRT_SS_GF_AR1` with `EnabledFlag` = `N` -> FSM ProcessId 4503463, Succeeded, 0 failed (total/loaded 3); compare
PASS (`added_prefix_rows=3`, 0 changed). VERIFIED.
