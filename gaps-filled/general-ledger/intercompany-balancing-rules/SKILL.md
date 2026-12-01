# Manage Intercompany Balancing Rules (FUN_MANAGE_INTERCOMPANY_BALANCING_RULES) - FSM CSV

## What it is and when to use
An intercompany balancing rule tells General Ledger which intercompany receivable (debit) and payable (credit) accounts
to use when a journal is out of balance by legal entity or balancing segment. A rule is chosen by journal source,
journal category, chart of accounts, ledger, legal entities and transaction type. Use this skill to create a NEW rule
through the FSM setup task CSV import. It never updates an existing rule. VERIFIED (loaded and read back live).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Intercompany Balancing Rules" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<SOURCE>` / `<CATEGORY>` | journal source and category the rule applies to (must exist). For a test, use a source and category you created (journal-sources / journal-categories skills): then the rule touches only your journals | `MYCO_LEGACY_FEED` / `MYCO_ACCRUAL_ADJ` |
| `<COA>` | chart of accounts structure instance code | |
| `<DR>` / `<CR>` | receivable and payable account, one segment value per line, in segment order (the export writes each value followed by a new line, up to 30 lines) | |
| `<START>` | start date `YYYY/MM/DD` | `2026/12/01` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before/*.zip`); its name holds the
environment name, which the export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. `<SOURCE>` and `<CATEGORY>` exist: `journalSourcesLOV` / `journalCategoriesLOV` GET with `q=UserJeSourceName=...` /
   `q=UserJeCategoryName=...` returns `"count": 1` (see those skills). VERIFIED.
2. A chart of accounts with valid receivable and payable accounts. Easiest and safest: take them from a rule that already
   works in the before export (round trip, VERIFIED): its `FromStructureInstanceCode`, `DrSegments`, `CrSegments`.
   Otherwise read the chart with `ledgersLOV` + `chartOfAccountsLOV` (see the encumbrance-carry-forward-rules skill) and
   pick existing account values (GUESS for a chart without any rule).
3. Import route: an FSCR project with an active Run Book that holds the task.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code FUN_MANAGE_INTERCOMPANY_BALANCING_RULES --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
File (VERIFIED): `FUN_BALANCING_INTERCOMPANY_RULE.csv`, one row per rule. When you show rows, hide CreatedBy/LastUpdatedBy
(`inspect_export.py` does this).
Rule check (right after this export): `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <SOURCE>`
prints no `row:` line, so no rule exists yet for your source (a second rule with the same key would update the first).

## Build rows (copy a working rule, change source, category, dates)
Copy one row of the before export as `<RUN>/rows.json`, empty its who-columns (CreatedBy, CreationDate, LastUpdatedBy,
LastUpdateDate, LastUpdateLogin) and EndDate, then set `JeSourceName` = `<SOURCE>`, `JeCategoryName` = `<CATEGORY>`,
`StartDate` = `<START>`. A small script does it:
```python
import zipfile, glob, csv, io, json
z = zipfile.ZipFile(glob.glob("<RUN>/before/*.zip")[0])
rows = list(csv.DictReader(io.StringIO(z.read("FUN_BALANCING_INTERCOMPANY_RULE.csv").decode("utf-8-sig"))))
r = dict(rows[0])          # pick a row whose FromStructureInstanceCode is the chart you want
for k in ("CreatedBy", "LastUpdatedBy", "LastUpdateLogin", "CreationDate", "LastUpdateDate", "EndDate"):
    r[k] = ""
r.update(JeSourceName="<SOURCE>", JeCategoryName="<CATEGORY>", StartDate="<START>")
json.dump({"FUN_BALANCING_INTERCOMPANY_RULE.csv": [r]}, open("<RUN>/rows.json", "w"), indent=1)
```
The copied values that matter (VERIFIED in a working rule): `FromStructureInstanceCode` / `ToStructureInstanceCode` = `<COA>`,
`FromKeyFlexfieldCode` / `ToKeyFlexfieldCode` = `GL#`, `FromApplicationShortName` / `ToApplicationShortName` = `GL`,
`FromLeNameTrans` / `ToLeNameTrans` / `FromLedgerNameTrans` / `ToLedgerNameTrans` = `All Other`, `TrxTypeNameTrans` = `None`,
`DrBsv` / `CrBsv` = `OTHER1234567890123456789012345` (Oracle's code for "all other balancing values"), and `DrSegments` /
`CrSegments` with the accounts.
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <SOURCE> --stamp-now --out <RUN>/rule.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/rule.zip --match <SOURCE>` shows one `row:`.
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/rule.zip --project-root <PROJECT_ROOT> --task-name "Manage Intercompany Balancing Rules" --run-dir <RUN>/import`
No typing needed. Expected: status contains `Succeeded` (written with an icon), 1 loaded, 0 failed. Keep `fsm_process_id`.
Never import the same ZIP twice.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code FUN_MANAGE_INTERCOMPANY_BALANCING_RULES --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <SOURCE>`
   The last line must be `SUMMARY added_prefix_rows=1 removed_or_changed_existing_rows=0 -> PASS`.
No REST resource for balancing rules was found; the export is the proof.

## Rules and limits
- New rules only. A rule with `All Other` source or category, or a seeded source such as Manual, applies to other
  people's journals: on a shared environment use your own source and category.
- No delete through this route; end a test rule by giving it an EndDate only in a new load you are allowed to make (not done here).
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Copied an existing rule on a test chart; source `FSCRT_SS_GF_JS1`, category `FSCRT_SS_GF_JC1`, start 2026/12/01 ->
FSM ProcessId 4502947, Succeeded 1/1; compare PASS (`added_prefix_rows=1`, 0 changed).
