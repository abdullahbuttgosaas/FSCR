# Attribute Defaulting Rules (ORA_ATTRIBUTE_DEFAULTING_RULES) - FSM CSV (mapping set alone does not load)

## What it is and when to use
Attribute defaulting rules (Financials Common Module, "attribute derivation") default a target attribute of an entity,
for example the Ledger Name of an Accounting Hub transaction, from source attributes; a rule can use a mapping set
(input values -> output value). Rules are opened from the General Ledger Journals work area, task "Attribute Defaulting
Rules", by choosing an Entity (a subledger application) (Oracle docs). An ACTIVE rule changes values on real transactions.
Status: export VERIFIED; a standalone disabled mapping set does NOT load (2 live tries, below). A rule hierarchy load
(entity group -> target attribute -> rule -> mapping set) is GUESS and was not run.

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR_ROOT>` | folder that holds AGENTS.md, core/, shared/ |
| `<PROJECT_ROOT>` | FSCR project with an active, bound Run Book holding "Attribute Defaulting Rules" |
| `<RUN>` | absolute run folder OUTSIDE the FSCR root |
| `<PREFIX>` | your test prefix |
| `<MS>` | new mapping set code, starts with `<PREFIX>` (15 characters built fine; limit not checked) |

## Run notes
Run every command from `<FSCR_ROOT>` with `python3` (Windows: `python`). First `mkdir -p <RUN>`. One export ZIP per folder
(`<RUN>/before`, `<RUN>/after`). The export file name holds the environment name: never share it. The FSM log can hold
an internal service URL: never paste log lines that contain `http`.

## Sign-in
If a cached token still works (`--token-cache auto`), skip this. Otherwise:
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser` (own login).

## Prerequisites
1. Import route: `<PROJECT_ROOT>` holding "Attribute Defaulting Rules". VERIFIED.
2. A working rule to copy (round trip). On a fresh environment the export has 0 rows in every file, so there is nothing to
   copy and the entity codes (`EntityClassCode`, `EntityCode`, `EntityTypeCode`, `LevelCode`, `AttributeCode`) cannot be
   read by file or REST. Create one rule on the screen first (disabled/inactive), export, and copy it. GUESS.
3. Feature for ledger derivation on Accounting Hub import: lookup `ORA_ERP_CONTROLLED_CONFIG` code `XLA_36529795` (Oracle docs).
   Do not enable it on a shared environment for a test.

## Export (read-only)
`python3 shared/setup-export/fsm-csv-export/scripts/fsm_csv_export.py --scope task --task-code ORA_ATTRIBUTE_DEFAULTING_RULES --token-cache auto --wait-seconds 400 --output-dir <RUN>/before --no-open-browser`
10 files (VERIFIED): `ORA_ATTRIBUTE_DERIVATION_ENTITY_GROUPS.csv` (root), `ORA_ATTRIBUTE_DERIVATION_TARGET_ATTRIBUTES.csv`,
`ORA_FUN_ATTRIBUTE_DERIVATION_RULES.csv` (`RulePriority`, `RuleType`, `MappingSetCode`, `StatusCode`, `SourceObjectName`,
`SourceColumnName`), `ORA_FUN_ADM_RULE_CONDITIONS.csv`, `ORA_ATTRIBUTE_MAPPING_SET.csv` (key `AmbContextCode` +
`ApplicationShortName` + `MappingSetCode`; `EnabledFlag`, `NumInputs`, `OwnerCode`, `VersionNum`),
`ORA_FUN_ADM_MAPPING_SET_INPUTS.csv`, `ORA_FUN_ADM_MAPPING_SET_FLAVORS.csv`, `ORA_FUN_ADM_MAPPING_SET_VALUES.csv`, and two
technical batch files (`ORA_FUN_ADM_MAPSET_VAL_BATCH*.csv`, leave empty).

## Name check (right after the export)
`python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --match <PREFIX>` prints no `row:` line.

## Build rows (what was tried, both did NOT create a record)
```json
{"ORA_ATTRIBUTE_MAPPING_SET.csv": [{"AmbContextCode": "DEFAULT", "ApplicationShortName": "GL", "MappingSetCode": "<MS>",
  "Name": "<MS> test mapping set", "Description": "test mapping set, disabled, used by no rule", "EnabledFlag": "N",
  "NumInputs": "1", "OwnerCode": "C", "UpdatedFlag": "N", "VersionNum": "1"}]}
```
`python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json --prefix <PREFIX> --stamp-now --max-len 30 --out <RUN>/ad.zip`
- `ApplicationShortName` `GL`: status `Succeeded` 10/10 but every service reports "A total of 0 rows were processed";
  the after export holds no new row (the row is skipped silently). VERIFIED.
- `ApplicationShortName` `FUN`: status `Failed` 0/10, "Insufficient data received from the service" on the Attribute
  Derivation Rule object; nothing created. VERIFIED.
Conclusion: the import processes mapping sets only under the rule hierarchy (root Attribute Derivation Rule service). GUESS
for the exact reason; proven that a header-only mapping set never lands.

## Import
`python3 gaps-filled/common-features/scripts/gf_import.py --zip <RUN>/ad.zip --project-root <PROJECT_ROOT> --task-name "Attribute Defaulting Rules" --run-dir <RUN>/import`
A real success shows status containing `Succeeded` (written with an icon) AND a log line for AttributeMappingSetService
with more than 0 rows processed. `Succeeded` with 0 rows processed means nothing was loaded: always export and compare.

## Read back
Export to `<RUN>/after` (same command), then
`python3 gaps-filled/common-features/scripts/compare_fsm_exports.py --before <RUN>/before/*.zip --after <RUN>/after/*.zip --prefix <PREFIX>`
A load passes only with `SUMMARY added_prefix_rows=<n> removed_or_changed_existing_rows=0 -> PASS` (n > 0). Both tries
above gave `added_prefix_rows=0 removed_or_changed_existing_rows=0 -> CHECK`.

## Rules and limits
- Rules that would default values on real transactions are UNSAFE unless inactive; keep `EnabledFlag` `N` on mapping sets.
- Never add an entity group or rule row for an entity that exists (merge by key = update).
- No PATCH/DELETE; never import the same ZIP twice.

## Worked example
Mapping set `FSCRT_SS_GF_AD1` (app GL) -> data loader UCMFA04591316, FSM ProcessId 4509758, Succeeded 10/10, 0 rows
processed, compare `added_prefix_rows=0 ... -> CHECK`. Mapping set `FSCRT_SS_GF_AD2` (app FUN) -> UCMFA04591330, FSM
ProcessId 4509775, Failed ("Insufficient data received from the service"), compare `added_prefix_rows=0 ... -> CHECK`.
