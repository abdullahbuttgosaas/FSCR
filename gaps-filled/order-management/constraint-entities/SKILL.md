# Manage Constraint Entities (DOO_MANAGE_CONSTRAINT_OBJECTS) - create a new constraint entity by FSM CSV

## What it is and when to use
Order Management (Orders) setup task **Manage Constraint Entities**. A constraint entity is an object that
processing constraints can be written against; a custom entity of type "process task" (`PRTSK`) points at one
orchestration process, task and service. Use this skill to add a **new custom constraint entity** through FSCR's
task-level CSV import. An entity on its own constrains nothing (constraints are a separate task, Manage Processing
Constraints). It never changes an existing entity, process, task or service; it only refers to them.

Route: FSM CSV. No public REST resource used; the read-back is a second export.

## Placeholders
| Placeholder | Meaning | Rule |
|---|---|---|
| `<FSCR>` | FSCR repository root (run every command from here) | |
| `<RUN>` | new, empty run folder outside any git repo and outside shared folders (exports hold user names) | |
| `<PREFIX>` | your test prefix, e.g. `FSCRT_XX_GF_` | upper case |
| `<CE>` | new entity name and code, e.g. `<PREFIX>CE1` | 15 chars VERIFIED to work (tested length, not a known limit) |
| `<PROCESS>`, `<TASK>`, `<SERVICE>` | an orchestration process name, one of its task codes and one of that task's service codes | read from the export (Build rows); only referenced |

Replace every placeholder inside `rows.json` before you build the package.

## Notes for every run (VERIFIED)
- Use separate empty `<RUN>/before/` and `<RUN>/after/` folders: the compare step expects exactly one ZIP in each.
  FSCR names its output files after the environment, so never list, print or share the file names in `<RUN>` or the
  raw logs; quote only ProcessIds, codes and counts. `inspect_export.py` hides audit (user-name) columns.
- If a sign-in is still valid (token cache), do not sign in again; sign in only on 401/403.
- `import_task.sh` prints interim lines such as "StatusCode: (unknown)": ignore them. Judge the import only by
  `read_import_log.py`: "Status: Completed successfully" and "Total Objects Failed: 0". Detail objects with
  "0 rows were processed" and child objects marked "This object was already processed" are normal.

## Sign-in
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`
(the person signs in in the browser; never type or print a password or token). On 401/403 sign in again.

## Prerequisites
1. None to create. The entity refers to an existing orchestration process, task and service (`<PROCESS>`, `<TASK>`,
   `<SERVICE>`); a seeded one is fine because it is only referenced, never changed. The worked example uses the seeded
   bill-only process `DOO_BillOnlyGenericProcess`, task `DOO_Invoice`, service `DOO_Create_Billing_Lines` (VERIFIED
   accepted). If your environment has no custom entity to copy them from, use these seeded values.

## Export (read only)
```bash
bash gaps-filled/common-features/scripts/export_task.sh <FSCR> DOO_MANAGE_CONSTRAINT_OBJECTS <RUN>/before
python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --samples 3
python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --find <CE>
```
CSVs (VERIFIED): `DOO_CHANGE_CONSTRAINT_OBJECTS.csv` (custom entities), `ORA_DOO_TRANS_CHANGE_CONSTRAINT_OBJECTS.csv`
(their translations) and 7 attribute/key CSVs that are empty in the export (`ORA_DOO_OBJECT_ATTRIBUTE_SETUP`,
`ORA_DOO_TRANS_OBJECT_ATTRIBUTE_SETUP`, `ORA_DOO_CHANGE_ATTRIBUTE`, `ORA_DOO_CHANGE_FK`, `ORA_DOO_CHANGE_FK_COLUMN`,
`ORA_DOO_UNIQUE_KEY`, `ORA_DOO_UNIQUE_KEY_COLUMN`). `--find <CE>` must print 0 rows for every CSV. Existing custom
entities show the `ProcessName`, `TaskCode` and `ServiceCode` values in use.

## Build rows
Write `<RUN>/rows.json`:
```json
{
 "DOO_CHANGE_CONSTRAINT_OBJECTS.csv": [{"OrchestrationApplicationCode": "DOO", "DatabaseObjectName": "<CE>",
   "DatabaseObjectCode": "<CE>", "DatabaseObjectType": "PRTSK", "EntityCode": "PRTSK", "ConstraintsEnabledFlag": "Y",
   "SystemFlag": "N", "ProcessName": "<PROCESS>", "TaskCode": "<TASK>", "ServiceCode": "<SERVICE>"}],
 "ORA_DOO_TRANS_CHANGE_CONSTRAINT_OBJECTS.csv": [{"DOO_CHANGE_CONSTRAINT_OBJECTS.OrchestrationApplicationCode": "DOO",
   "DOO_CHANGE_CONSTRAINT_OBJECTS.DatabaseObjectName": "<CE>", "Language": "US", "Description": "<CE> test entity",
   "DisplayName": "<CE> test", "SourceLang": "US"}]
}
```
- `DatabaseObjectType` / `EntityCode` `PRTSK` (process task) is the type every custom entity uses (VERIFIED).
- `ConstraintsEnabledFlag` Y matches the existing custom entities (VERIFIED); it lets constraints be written against
  the entity, it constrains nothing by itself.
- Leave CreatedBy / LastUpdatedBy empty (VERIFIED). If your base language is not US, use the Language value of the
  existing translation rows (GUESS).

```bash
python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json \
  --prefix <PREFIX> --out <RUN>/<CE>.zip
```
Never import the full export.

## Import
```bash
bash gaps-filled/common-features/scripts/import_task.sh <FSCR> DOO_MANAGE_CONSTRAINT_OBJECTS <RUN>/<CE>.zip <RUN>/import
python3 gaps-filled/common-features/scripts/read_import_log.py <RUN>/import
```
Keep the ProcessId. Success (VERIFIED): detail `ObjectSetupVO` "1 rows were processed. 0 rows of them failed",
"Total Objects Failed: 0".
If the connection drops after the import started, never import again; wait 2 minutes and export to check.

## Read back
```bash
bash gaps-filled/common-features/scripts/export_task.sh <FSCR> DOO_MANAGE_CONSTRAINT_OBJECTS <RUN>/after
python3 gaps-filled/common-features/scripts/compare_fsm_exports.py <RUN>/before/*.zip <RUN>/after/*.zip --prefix <PREFIX>
```
Pass: 2 new rows (entity and translation) and `existing changed or missing 0`.

## Rules and limits
- New records only; never change or re-load an existing entity. Do not write constraints against someone else's
  entity.
- Never print tokens, server addresses or user names; keep exports and logs in `<RUN>`.

## Worked example (VERIFIED live)
Entity `FSCRT_AK_GF_CE1` (PRTSK, seeded bill-only process/task/service): export ProcessId 100004743506919, import
ProcessId 100004743516077 (1 row, 0 failed), after-export ProcessId 100004743517112: 2 new rows, 0 existing changed.
