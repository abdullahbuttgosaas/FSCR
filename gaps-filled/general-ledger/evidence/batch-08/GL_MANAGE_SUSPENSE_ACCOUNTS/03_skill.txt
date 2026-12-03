# Manage Suspense Accounts (GL_MANAGE_SUSPENSE_ACCOUNTS) - FSM CSV

## What it is and when to use
A suspense account rule tells General Ledger which account balances an unbalanced journal, per ledger, journal source
and journal category. The row with source `Other` and category `Other` is the ledger's default suspense account; more
specific rows (one source + one category) override it for those journals only. Use this skill to add a NEW suspense
rule for a ledger through the FSM setup task CSV import. It never updates an existing rule. VERIFIED (loaded and read
back live).

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Suspense Accounts" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<LEDGER>` | ledger name (must already have suspense rows, i.e. suspense is allowed for it) | |
| `<SOURCE>` / `<CATEGORY>` | journal source and category KEYS (JeSourceName / JeCategoryName). For a test, use a source and category you created (journal-sources / journal-categories skills): then the rule touches only your journals | `MYCO_LEGACY_FEED` / `MYCO_ACCRUAL_ADJ` |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder (`<RUN>/before/*.zip`, `<RUN>/after/*.zip`);
its name holds the environment name, which the export command also prints: never share either.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. `<SOURCE>` and `<CATEGORY>` exist and you have their keys (the CSV uses the key, not the display name). VERIFIED:
   `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/journalSourcesLOV --query "q=UserJeSourceName=<SOURCE>" --token-cache auto --no-open-browser`
   `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/journalCategoriesLOV --query "q=UserJeCategoryName=<CATEGORY>" --token-cache auto --no-open-browser`
   Each returns `"count": 1`; use `JeSourceName` / `JeCategoryName` from the item. The default row uses the key `Other`
   for both. Filter out `links` (they hold the server address) when you show the output.
2. `<LEDGER>` with a valid suspense account: take both from a row that already exists for that ledger in the before
   export (round trip, VERIFIED): `Name`, `ChartOfAccountsId`, `CcidSegments`. A ledger with no row yet may first need
   "Enable suspense" on the ledger (GUESS, not tried).
3. Import route: an FSCR project with an active Run Book that holds the task.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_SUSPENSE_ACCOUNTS --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
File (VERIFIED): `GL_SUSPENSE_ACCOUNT.csv`, one row per ledger + source + category. Columns: `Name` (ledger name),
`JeSourceKey`, `JeCategoryKey`, who-columns, `Attribute1-5`, `AttributeCategory`, `ChartOfAccountsIdTrans` (empty),
`ChartOfAccountsId`, `CcidSegments` (the account, one segment value per line, followed by new lines up to 30 new-line characters in total).
Show rows with `inspect_export.py <zip> --rows 5` or `--match <TEXT>` (without one of them it prints only counts and
columns; it hides CreatedBy/LastUpdatedBy/LastUpdateLogin).

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <SOURCE>` prints no `row:` line with `JeSourceKey` exactly `<SOURCE>` (`--match` is a substring match: rows of a longer key
that contains `<SOURCE>` may appear and do not count).
If a row for `<LEDGER>` + `<SOURCE>` + `<CATEGORY>` exists, stop: a second load with the same key updates it.

## Build rows (copy a working row, change only source and category)
Copy the `<LEDGER>` default row (source and category `Other`) of the before export as `<RUN>/rows.json`, empty its who-columns, set the source and category keys:
```python
import zipfile, glob, csv, io, json
z = zipfile.ZipFile(glob.glob("<RUN>/before/*.zip")[0])
rows = list(csv.DictReader(io.StringIO(z.read("GL_SUSPENSE_ACCOUNT.csv").decode("utf-8-sig"))))
r = dict([x for x in rows if x["Name"] == "<LEDGER>" and x["JeSourceKey"] == "Other" and x["JeCategoryKey"] == "Other"][0])
for k in ("CreatedBy", "LastUpdatedBy", "LastUpdateLogin", "CreationDate", "LastUpdateDate"):
    r[k] = ""
r.update(JeSourceKey="<SOURCE>", JeCategoryKey="<CATEGORY>")
json.dump({"GL_SUSPENSE_ACCOUNT.csv": [r]}, open("<RUN>/rows.json", "w"), indent=1)
```
Keep `CcidSegments` exactly as exported (with its new lines). Never leave `JeSourceKey` / `JeCategoryKey` at the copied row's values (`Other`): the row would then
update the ledger's existing default rule.
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <SOURCE> --stamp-now --out <RUN>/suspense.zip`

## Import
Check the ZIP: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/suspense.zip --match <SOURCE>` shows one `row:`.
Before importing, check `<RUN>/import/` holds no `upload.txt` / `import_result.json` (that ZIP was already sent).
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/suspense.zip --project-root <PROJECT_ROOT> --task-name "Manage Suspense Accounts" --run-dir <RUN>/import`
No typing needed. Expected (VERIFIED): status contains `Succeeded` (written with an icon), total 1, loaded 1, failed 0;
log object `SuspenseAccount`, "Completed successfully". About 2 minutes. Keep `fsm_process_id`. Never import the same ZIP twice.

## Read back
1. `python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_SUSPENSE_ACCOUNTS --token-cache auto --wait-seconds 400 --output-dir <RUN>/after --no-open-browser`
2. `python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <SOURCE>`
   The last line must be `SUMMARY added_prefix_rows=1 removed_or_changed_existing_rows=0 -> PASS`.
No REST resource for suspense accounts was used; the export is the proof.

## Rules and limits
- New rules only. The `Other` / `Other` row is the ledger default: never re-send, change or copy it unchanged.
- A rule with a seeded source (e.g. Manual) or `Other` affects other people's journals: on a shared environment use your
  own source and category.
- Key = ledger + source key + category key. Source and category are referenced, not created here (their own code limits apply).
- No delete through this route; a test rule stays. It affects only journals with your source and category.
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Copied an existing ledger's default row; source `FSCRT_SS_GF_JS1`, category `FSCRT_SS_GF_JC1` -> FSM ProcessId 4504073
(request UCMFA04586988), Succeeded 1/1; compare PASS (`added_prefix_rows=1`, 0 changed; 4 rows before, 5 after).
Fresh test: source `FSCRT_SS_GF_JS1F`, category `FSCRT_SS_GF_JC1F` -> FSM ProcessId 4507101, Succeeded 1/1; compare PASS
(`added_prefix_rows=1`, 0 changed; 5 before, 6 after: a ledger may already hold earlier test rows, so counts vary).
