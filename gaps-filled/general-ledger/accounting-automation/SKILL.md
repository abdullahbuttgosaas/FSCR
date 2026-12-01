# Manage Accounting Automation (ORA_GL_MANAGE_ACCOUNTING_AUTOMATION) - FSM CSV

## What it is and when to use
Accounting automation runs subledger accounting, journal import and posting on a schedule. Its setup is one record per
environment (the "Automate Accounting Setup": default user and role to notify, submission time, notification preference)
with child lists: excluded ledgers, excluded journal sources, and notification rules per ledger/source.
Use this skill to add an exclusion or notification rule through the FSM setup task CSV import.
Status: WRITTEN, NOT LOADED as a change (unsafe to test on a shared environment, see "Rules and limits"). File names,
columns and the parent-child behaviour are VERIFIED live; the load with the parent row is GUESS.

## Placeholders
| Placeholder | Meaning | Example |
|---|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ | `.` |
| `<PROJECT_ROOT>` | absolute path of an FSCR project with an active, bound Run Book that holds the task "Manage Accounting Automation" | |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root | |
| `<SOURCE>` | user journal source name to exclude (must exist; read it live) | `MYCO_LEGACY_FEED` |
| `<LEDGER>` | ledger name to exclude (must exist) | |

Run every command from `<FSCR_ROOT>` with `python3` (on Windows: `python`). Helper scripts: `gaps-filled/common-features/scripts/`.
First create the run folder: `mkdir -p <RUN>`. One export ZIP per folder; its file name holds the environment name: never share it.
The setup row holds a user name (default user to notify): never print that column.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login; about one hour).

## Prerequisites
1. The journal source exists (journalSourcesLOV, see the journal-sources skill) or the ledger exists (ledgersLOV). VERIFIED reads.
2. Import route: an FSCR project with an active Run Book that holds the task.
3. You own the environment's accounting automation setup (it is ONE shared record). On a shared environment you do not:
   stop here (see Rules and limits).

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_GL_MANAGE_ACCOUNTING_AUTOMATION --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
Files (VERIFIED): `ORA_GL_AUTOMATE_ACCOUNTING_SETUP.csv` (1 row: the setup), `ORA_GL_AUTOMATE_ACCOUNTING_EXCLUSIONS.csv`
(UserJeSourceName per excluded source), `ORA_ACCOUNTING_AUTOMATION_LEDGER_EXCLUSION.csv` (LedgerName),
`ORA_GL_AUTOMATE_ACCOUNTING_NOTIFICATIONS.csv` and `ORA_GL_AUTOMATE_ACCOUNTING_NOTIFICATION_USERS.csv`.

## Build rows
An exclusion row alone, for example
```json
{"ORA_GL_AUTOMATE_ACCOUNTING_EXCLUSIONS.csv": [{"UserJeSourceName": "<SOURCE>"}]}
```
is accepted but NOT processed: the import says "Succeeded" and the log says the object "was already processed ... listed
under the Accounting Automation Notification Setup business object"; the after-export shows no new row (VERIFIED,
ProcessId 4502911). The children are processed only together with the setup row (the parent). So the ZIP must also hold the
existing `ORA_GL_AUTOMATE_ACCOUNTING_SETUP.csv` row copied UNCHANGED from the before export (GUESS: the usual FSM
parent-child rule; not loaded).
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <SOURCE> --allow-unprefixed ORA_GL_AUTOMATE_ACCOUNTING_SETUP.csv --stamp-now --out <RUN>/automation.zip`

## Import
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/automation.zip --project-root <PROJECT_ROOT> --task-name "Manage Accounting Automation" --run-dir <RUN>/import`
Expected (GUESS): status contains `Succeeded`, 0 failed. Keep `fsm_process_id`. Never import twice.

## Read back
Export to `<RUN>/after`, then
`python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <SOURCE>`
must end with `-> PASS`, and the setup row must show 0 changes.

## Rules and limits
- Unsafe on a shared environment: the only way to load a child row is to re-send the environment's single accounting
  automation setup row. Re-sending an existing record is an update; our test rules forbid editing existing data, and
  that row drives everyone's automated accounting (notify user, role, schedule).
- Excluding a source or ledger changes what the automation processes for everyone using it; exclude only your own.
- What would make it safe: an environment where you own the automation setup, or a REST resource that adds an exclusion
  without the setup row (none found).
- Keep `<RUN>` private; never print tokens, server addresses or user names.

## Worked example
Exclusion row for the test source `FSCRT_SS_GF_JS1` alone -> ProcessId 4502911, Succeeded, but "already processed" under
the setup object and no row added (compare `added_prefix_rows=0`, 0 changed). Not loaded with the setup row.
