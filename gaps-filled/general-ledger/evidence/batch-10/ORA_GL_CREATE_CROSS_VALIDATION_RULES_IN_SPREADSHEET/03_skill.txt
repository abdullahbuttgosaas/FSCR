# Create Cross Validation Rules in Spreadsheet (ORA_GL_CREATE_CROSS_VALIDATION_RULES_IN_SPREADSHEET) - no file route

## What it is and when to use
A cross-validation rule stops certain account combinations (segment value A with segment value B) from being created or
used in a chart of accounts. Oracle maintains these rules on the screen "Manage Cross-Validation Rules" or in the ADFdi
spreadsheet of this task. This skill records that **no FSM CSV route and no REST route creates a rule**. Use it to avoid
spending time on a file load; create test rules by hand on the screen or in the spreadsheet. VERIFIED (both FSM exports
and the REST checks below were run live).

Why care: an ENABLED rule blocks account combinations for every user of that chart of accounts. A test rule is only
safe when it is disabled (Enabled unchecked) or its condition can never match.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root |

## Run notes
Run every command from `<FSCR_ROOT>` with `python3` (Windows: `python`). First `mkdir -p <RUN>`. One export ZIP per folder.
The export file name holds the environment name: never share it. REST answers hold server addresses and user names:
show only status lines or counts.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login).

## Prerequisites (what was checked, read-only)
1. Task catalog: `knowledge/setup-task-catalog/release/setupTasksAll.json` lists two CSV-enabled tasks:
   `ORA_GL_CREATE_CROSS_VALIDATION_RULES_IN_SPREADSHEET` and `GL_MANAGE_CROSS-VALIDATION_RULES` (note the hyphen). VERIFIED.
2. REST: `python3 core/fusion-api/rest-api-client/scripts/fusion_rest_client.py /fscmRestApi/resources/11.13.18.05/crossValidationRules --query limit=1 --token-cache auto --no-open-browser`
   and the same for `glCrossValidationRules` and `crossValidationRulesLOV` -> HTTP 404 for all three. VERIFIED.
   No public REST resource for cross-validation rules is known (GUESS beyond the three names tried).

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_GL_CREATE_CROSS_VALIDATION_RULES_IN_SPREADSHEET --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code GL_MANAGE_CROSS-VALIDATION_RULES --token-cache auto --wait-seconds 400 --output-dir <RUN>/manage-before --no-open-browser`
Both packages hold ONLY key flexfield structure files (VERIFIED): `FND_APP_KEY_FLEXFIELD.csv`, `KEY_FLEXFIELD_STRUCTURE.csv`,
`ORA_FND_APP_KEY_FLEXFIELD_SEGMENT_LABEL.csv`, `ORA_FND_APP_KEY_FLEXFIELD_STRUCTURE_INSTANCE.csv`,
`ORA_FND_APP_KEY_FLEXFIELD_STRUCTURE_INSTANCE_SEGMENT.csv`, `ORA_FND_APP_KEY_FLEXFIELD_STRUCTURE_SEGMENT.csv`,
`ORA_FND_APP_KEY_FLEXFIELD_STRUCTURE_SEGMENT_LABEL.csv`. The spreadsheet task covers several key flexfields; the Manage
task covers the GL chart of accounts only. There is no CSV for rules, rule conditions or rule messages.
Look: `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --rows 2` (hides user names).

## Name check
Not applicable: nothing can be loaded. Never put a structure row from these exports in a ZIP: an FSM import merges by key
and would update the chart of accounts structure for everyone.

## Build rows / Import
None. Route: screen "Manage Cross-Validation Rules" (or the task's spreadsheet). For a test rule (GUESS, not run here):
name `<PREFIX>_CVR1`, Enabled unchecked, a condition filter on a segment value that does not exist, error message text
saying it is a test rule.

## Read back
None by file. On the screen, search the rule by name; Enabled must be unchecked.

## Rules and limits
- Only key flexfield structures travel in these FSM packages; a load would change chart of accounts structures: UNSAFE.
- Rules exist only on screen or in the spreadsheet. Keep any test rule disabled.
- No PATCH/DELETE; never re-send an existing row.

## Worked example
Both exports read (7 CSVs each, no rule files); 3 REST names -> 404. Result: no file route; nothing loaded.
