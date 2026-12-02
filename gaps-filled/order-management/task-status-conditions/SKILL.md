# Manage Task Status Conditions (DOO_MANAGE_TASK_STATUS_CONDITIONS) - add status conditions to your own task type by FSM CSV

## What it is and when to use
Order Management (Orders) setup task **Manage Task Status Conditions**. For a task type it lists which status codes
the task can have, which one is the default (start) status and which ones mean the task is complete. Use this skill
to add status conditions to **your own test task type** through FSCR's task-level CSV import. It never changes the
conditions of an existing or seeded task type.

Route: FSM CSV. No public REST resource used; the read-back is a second export.

## Placeholders
| Placeholder | Meaning | Rule |
|---|---|---|
| `<FSCR>` | FSCR repository root (run every command from here) | |
| `<RUN>` | new, empty run folder outside any git repo and outside shared folders (exports hold user names) | |
| `<PREFIX>` | your test prefix, e.g. `FSCRT_XX_GF_` | upper case |
| `<TT>` | task type code of your own (Prerequisite 1) | must have no rows in `DOO_STATUS_DEF.csv` yet |
| `<ST>` | status code of your own (Prerequisite 2) | must exist |

## Notes for every run (VERIFIED)
- Use separate empty folders for every export (`<RUN>/before`, `<RUN>/after`, `<RUN>/sv-before`, `<RUN>/sv-after`):
  the compare step expects exactly one ZIP in each. FSCR names its output files after the environment, so never list,
  print or share the file names in `<RUN>` or the raw logs; quote only ProcessIds, codes and counts.
- If a sign-in is still valid (token cache), do not sign in again; sign in only on 401/403.
- `import_task.sh` prints interim lines such as "StatusCode: (unknown)": ignore them. Judge each import only by
  `read_import_log.py`: "Status: Completed successfully" and "Total Objects Failed: 0". Detail objects with
  "0 rows were processed" and child objects marked "This object was already processed" are normal.

## Sign-in
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`
(the person signs in in the browser; never type or print a password or token). On 401/403 sign in again.

## Prerequisites
1. Your own task type `<TT>` (task **Manage Task Types**, skill `gaps-filled/order-management/task-types`). Check it
   exists (the status values export below cannot tell):
   `bash gaps-filled/common-features/scripts/export_task.sh <FSCR> DOO_MANAGE_TASK_TYPES <RUN>/tt` then
   `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/tt/*.zip --find <TT>` must show 1 row in
   `DOO_TASK.csv`. If it shows 0, create the task type with that skill first.
2. Your own status code `<ST>` (task **Manage Status Values**, skill `gaps-filled/order-management/status-values`).
3. **The task type's status list** (VERIFIED required): every status you use below must first be in
   `ORA_DOO_PROCESS_TASK_STATUS.csv` of task **Manage Status Values** for `<TT>`. Without it every row is refused with
   `JBO-25072: Applying List binding LOV_SourceTaskStatusCode ... leads to no matching row`. Load it so:
   ```bash
   bash gaps-filled/common-features/scripts/export_task.sh <FSCR> DOO_MANAGE_STATUS_VALUES <RUN>/sv-before
   python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/sv-before/*.zip --find <TT>
   python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/sv-before/*.zip --find <ST>
   ```
   `--find <TT>` must show 0 rows in `ORA_DOO_PROCESS_TASK_STATUS.csv`. If it already has rows for `<TT>`: when
   NOT_STARTED, `<ST>` and COMPLETED are all among them, skip the rest of this step; when only some are, put only the
   missing ones in `sv_rows.json` (GUESS: not seen live; never re-send an existing row). `--find <ST>` must show 1 row in
   `DOO_STATUS_CODES_DEF.csv` (Prerequisite 2). Write `<RUN>/sv_rows.json`:
   ```json
   {"ORA_DOO_PROCESS_TASK_STATUS.csv": [
     {"OrchestrationApplicationCode": "DOO", "StatusCode": "NOT_STARTED", "TaskType": "<TT>", "SplitPriority": "20"},
     {"OrchestrationApplicationCode": "DOO", "StatusCode": "<ST>", "TaskType": "<TT>", "SplitPriority": "30"},
     {"OrchestrationApplicationCode": "DOO", "StatusCode": "COMPLETED", "TaskType": "<TT>", "SplitPriority": "990"}]}
   ```
   ```bash
   python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/sv-before/*.zip \
     --rows <RUN>/sv_rows.json --prefix <PREFIX> --out <RUN>/sv_<TT>.zip
   bash gaps-filled/common-features/scripts/import_task.sh <FSCR> DOO_MANAGE_STATUS_VALUES <RUN>/sv_<TT>.zip <RUN>/sv-import
   python3 gaps-filled/common-features/scripts/read_import_log.py <RUN>/sv-import
   bash gaps-filled/common-features/scripts/export_task.sh <FSCR> DOO_MANAGE_STATUS_VALUES <RUN>/sv-after
   python3 gaps-filled/common-features/scripts/compare_fsm_exports.py <RUN>/sv-before/*.zip <RUN>/sv-after/*.zip --prefix <PREFIX>
   ```
   Judge by the last status line (an earlier "In progress" line is normal). Pass (VERIFIED): business object
   "Orchestration Status Code", detail `TaskStatusSetupVO` "3 rows were processed. 0 rows of them failed"; the compare shows 3 new
   `ORA_DOO_PROCESS_TASK_STATUS.csv` rows and `existing changed or missing 0`. NOT_STARTED and COMPLETED are seeded
   status codes; they are only referenced, not changed. SplitPriority values are the ones existing task types use
   (VERIFIED in the export).

## Export (read only)
```bash
bash gaps-filled/common-features/scripts/export_task.sh <FSCR> DOO_MANAGE_TASK_STATUS_CONDITIONS <RUN>/before
python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --samples 0
python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --find <TT>
```
`--samples 0` lists only the CSV names, row counts and columns: existing codes can hold people's names, so do not
print sample rows. One CSV (VERIFIED): `DOO_STATUS_DEF.csv` (TaskType, SourceTaskStatusCode, TargetTaskStatusCode, StatusCode,
CompleteFlag, DefaultFlag). `--find <TT>` must print 0 rows.

## Build rows
Write `<RUN>/rows.json` (one row per status of the list; exactly one `DefaultFlag` Y):
```json
{"DOO_STATUS_DEF.csv": [
 {"OrchestrationApplicationCode": "DOO", "TaskType": "<TT>", "SourceTaskStatusCode": "NOT_STARTED",
  "TargetTaskStatusCode": "NOT_STARTED", "StatusCode": "NOT_STARTED", "CompleteFlag": "N", "DefaultFlag": "Y"},
 {"OrchestrationApplicationCode": "DOO", "TaskType": "<TT>", "SourceTaskStatusCode": "<ST>",
  "TargetTaskStatusCode": "<ST>", "StatusCode": "<ST>", "CompleteFlag": "N", "DefaultFlag": "N"},
 {"OrchestrationApplicationCode": "DOO", "TaskType": "<TT>", "SourceTaskStatusCode": "COMPLETED",
  "TargetTaskStatusCode": "COMPLETED", "StatusCode": "COMPLETED", "CompleteFlag": "Y", "DefaultFlag": "N"}]}
```
- `TaskType` is the task type **code** (VERIFIED). Source, target and status code are the same value on every row of
  the existing task types (VERIFIED in the export).
- Leave CreatedBy / LastUpdatedBy empty (VERIFIED).

```bash
python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json \
  --prefix <PREFIX> --out <RUN>/sc_<TT>.zip
```
Never import the full export.

## Import
```bash
bash gaps-filled/common-features/scripts/import_task.sh <FSCR> DOO_MANAGE_TASK_STATUS_CONDITIONS <RUN>/sc_<TT>.zip <RUN>/import
python3 gaps-filled/common-features/scripts/read_import_log.py <RUN>/import
```
Keep the ProcessId. Success (VERIFIED): business object "Orchestration Status", detail `SourceTargetStatusSetupVO`
"3 rows were processed. 0 rows of them failed". A refused row creates nothing.
If the connection drops after the import started, never import again; wait 2 minutes and export to check.

## Read back
```bash
bash gaps-filled/common-features/scripts/export_task.sh <FSCR> DOO_MANAGE_TASK_STATUS_CONDITIONS <RUN>/after
python3 gaps-filled/common-features/scripts/compare_fsm_exports.py <RUN>/before/*.zip <RUN>/after/*.zip --prefix <PREFIX>
```
Pass: 3 new `DOO_STATUS_DEF.csv` rows for `<TT>` and `existing changed or missing 0`.

## Rules and limits
- Only your own task type: never add, change or re-load conditions of a seeded or another person's task type.
- Never print tokens, server addresses or user names; keep exports and logs in `<RUN>`.

## Worked example (VERIFIED live)
Task type `FSCRT_AK_GF_TT1`, status `FSCRT_AK_GF_ST1`. Try 1 without the status list: import 100004743514144, 3 rows
refused (JBO-25072 LOV_SourceTaskStatusCode), nothing created. Status list: export 100004744470901, import
100004743513644 (3 rows, 0 failed), after-export 100004743514183 (3 new rows, 0 changed). Conditions: export
100004743515033, import 100004744470918 (3 rows, 0 failed), after-export 100004743506969: 3 new rows, 0 changed.
Fresh test F (`FSCRT_AK_GF_TTF` / `FSCRT_AK_GF_STF`): status list import 100004743515513, conditions import
100004743514374: 3 + 3 new rows, 0 changed.
