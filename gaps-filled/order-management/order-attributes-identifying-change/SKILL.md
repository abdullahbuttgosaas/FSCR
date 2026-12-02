# Manage Order Attributes That Identify Change (DOO_MANAGE_ORDER_ATTRIBUTES_IDENTIFYING_CHANGE) - add a change-identifying attribute to your own task type by FSM CSV

## What it is and when to use
Order Management (Orders) setup task **Manage Order Attributes That Identify Change**. For a task type it lists the
order header or fulfillment line attributes whose change on a revised order counts as a change (and starts change
processing) for tasks of that type. Use this skill to add such an attribute row for **your own test task type**
through FSCR's task-level CSV import. It never changes rows of a seeded or another person's task type.

Route: FSM CSV. No public REST resource used; the read-back is a second export.

## Placeholders
| Placeholder | Meaning | Rule |
|---|---|---|
| `<FSCR>` | FSCR repository root (run every command from here) | |
| `<RUN>` | new, empty run folder outside any git repo and outside shared folders (exports hold user names) | |
| `<PREFIX>` | your test prefix, e.g. `FSCRT_XX_GF_` | upper case |
| `<TT>` | task type code of your own (Prerequisites) | must exist |
| `<VIEW>` | `DOO_ORDER_HEADERS_V` (order header) or `DOO_ORDER_FLINES_V` (fulfillment line) | VERIFIED: both are used by existing rows; header VERIFIED to load |
| `<ATTR>` | attribute code of that view, e.g. `PartialShipAllowedFlag` (VERIFIED on the header) or `CarrierId` (seen on the header in existing rows) | copy a code from an existing row; other codes are a GUESS |

## Notes for every run (VERIFIED)
- Use separate empty folders for every export (`<RUN>/tt` for the task type check, `<RUN>/before/`, `<RUN>/after/`;
  all inside the one new `<RUN>`): the compare step expects exactly one ZIP in each.
  FSCR names its output files after the environment, so never list, print or share the file names in `<RUN>` or the
  raw logs; quote only ProcessIds, codes and counts.
- If a sign-in is still valid (token cache), do not sign in again; sign in only on 401/403.
- `import_task.sh` prints interim lines such as "StatusCode: (unknown)": ignore them. Judge the import only by
  `read_import_log.py`: the last "Status:" line "Completed successfully" and "Total Objects Failed: 0".

## Sign-in
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`
(the person signs in in the browser; never type or print a password or token). On 401/403 sign in again.

## Prerequisites
1. Your own task type `<TT>` (task **Manage Task Types**, skill `gaps-filled/order-management/task-types`). Check it
   exists: `bash gaps-filled/common-features/scripts/export_task.sh <FSCR> DOO_MANAGE_TASK_TYPES <RUN>/tt` then
   `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/tt/*.zip --find <TT>` must show 1 row in
   `DOO_TASK.csv`. If not, create it with that skill first; never use someone else's task type.

## Export (read only)
```bash
bash gaps-filled/common-features/scripts/export_task.sh <FSCR> DOO_MANAGE_ORDER_ATTRIBUTES_IDENTIFYING_CHANGE <RUN>/before
python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --samples 0
python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --find <TT>
```
`--samples 0` prints only CSV names, row counts and columns: existing task type codes can hold people's names, so do
not print sample rows. One CSV (VERIFIED): `DOO_CHANGE_DELTA_ATTRIB.csv` (TaskType, OrchestrationApplicationCode,
DatabaseObjectName, AttributeCode, EnabledFlag, SeededFlag, plus the audit columns CreatedBy and LastUpdatedBy). `--find <TT>` must print 0 rows; if your task type already
has the same `<VIEW>` + `<ATTR>` row, pick another attribute (never re-send an existing row).

## Build rows
Write `<RUN>/rows.json`:
```json
{"DOO_CHANGE_DELTA_ATTRIB.csv": [{"TaskType": "<TT>", "OrchestrationApplicationCode": "DOO",
  "DatabaseObjectName": "<VIEW>", "AttributeCode": "<ATTR>", "EnabledFlag": "Y", "SeededFlag": "N"}]}
```
- `TaskType` is the task type **code** (the `TaskType` value of `DOO_TASK.csv`) (VERIFIED).
- `SeededFlag` N (VERIFIED: every existing row has N). Leave CreatedBy / LastUpdatedBy out (VERIFIED).
- More attributes: one row each (GUESS: only one row per load was tested).

```bash
python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json \
  --prefix <PREFIX> --out <RUN>/oa_<TT>.zip
```
Never import the full export.

## Import
```bash
bash gaps-filled/common-features/scripts/import_task.sh <FSCR> DOO_MANAGE_ORDER_ATTRIBUTES_IDENTIFYING_CHANGE <RUN>/oa_<TT>.zip <RUN>/import
python3 gaps-filled/common-features/scripts/read_import_log.py <RUN>/import
```
Keep the ProcessId. Success (VERIFIED): business object "Orchestration Delta Attribute", detail
`TlsAttributeDetailSetupVO` "1 rows were processed. 0 rows of them failed", "Total Objects Failed: 0".
If the connection drops after the import started, never import again; wait 2 minutes and export to check.

## Read back
```bash
bash gaps-filled/common-features/scripts/export_task.sh <FSCR> DOO_MANAGE_ORDER_ATTRIBUTES_IDENTIFYING_CHANGE <RUN>/after
python3 gaps-filled/common-features/scripts/compare_fsm_exports.py <RUN>/before/*.zip <RUN>/after/*.zip --prefix <PREFIX>
```
Pass: 1 new `DOO_CHANGE_DELTA_ATTRIB.csv` row for `<TT>` and `existing changed or missing 0`.

## Rules and limits
- Only your own task type: never add, change or re-load rows of a seeded or another person's task type (that would
  change how their revised orders are processed).
- Never print tokens, server addresses or user names; keep exports and logs in `<RUN>`.

## Worked example (VERIFIED live)
Task type `FSCRT_AK_GF_TT1`, `DOO_ORDER_HEADERS_V` / `PartialShipAllowedFlag`: export ProcessId 100004743527407, import
ProcessId 100004743528074 (1 row, 0 failed), after-export ProcessId 100004744484659: 1 new row, 0 existing changed.
