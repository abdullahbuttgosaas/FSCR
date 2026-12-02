# Manage Processing Constraints (DOO_MANAGE_PROCESS_CONSTRAINTS) - create a new, inactive processing constraint by FSM CSV

## What it is and when to use
Order Management (Orders) setup task **Manage Processing Constraints**. A processing constraint stops users or
integrations from creating, updating, deleting or canceling an order entity when conditions are met. A constraint
has conditions; each condition joins a **record set** (which rows to look at) and a **validation rule set**
("validation template": which column values make the condition true). Use this skill to add a **new test constraint
with its own record set and validation rule set** through FSCR's task-level CSV import.

**Safety (VERIFIED design):** a live constraint on order lines would block other people's order changes. This skill
therefore always loads the constraint and its condition **disabled** (`EnabledFlag` N), with start date = end date
(one day), and its validation rule set matches only lines whose status is **your own test status code**, which no
real order line has. It never changes an existing constraint, record set or validation rule set.

Route: FSM CSV. No public REST resource used; the read-back is a second export.

## Placeholders
| Placeholder | Meaning | Rule |
|---|---|---|
| `<FSCR>` | FSCR repository root (run every command from here) | |
| `<RUN>` | new, empty run folder outside any git repo and outside shared folders (exports hold user names) | |
| `<PREFIX>` | your test prefix, e.g. `FSCRT_XX_GF_` | upper case |
| `<PC>` | new constraint name, e.g. `<PREFIX>PC1` | 15 chars VERIFIED |
| `<RS>` | new record set short name, e.g. `XXGFRS1` | **at most 7 characters** (VERIFIED: `DOO_CNTRS_SHRT_NAME_LENGTH`); cannot hold the prefix, so use your initials + `GF` + 3 characters |
| `<VT>` | new validation rule set short name, e.g. `XXGFVT1` | at most 7 characters (VERIFIED), same pattern |
| `<ST>` | a status code of your own (Prerequisite 1) | must exist |
| `<TODAY>` | today's date as `YYYY/MM/DD` | format VERIFIED |

Replace every placeholder inside `rows.json` before you build. The display names and descriptions carry `<PREFIX>`
so the short codes can always be traced to you.

## Notes for every run (VERIFIED)
- Use separate empty `<RUN>/before/` and `<RUN>/after/` folders: the compare step expects exactly one ZIP in each
  (a .txt file next to it is normal). FSCR names its output files after the environment, so never list, print or
  share the file names in `<RUN>` or the raw logs; quote only ProcessIds, codes and counts. Do not print sample rows
  (`--samples 0`): existing names can hold people's names.
- If a sign-in is still valid (token cache), do not sign in again; sign in only on 401/403.
- The ProcessId is the first line `read_import_log.py` prints. Judge the import by the last "Request ID ... Status:"
  line ("Completed successfully"; an earlier "In progress" is normal) and "Total Objects Failed: 0".

## Sign-in
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`
(the person signs in in the browser; never type or print a password or token). On 401/403 sign in again.

## Prerequisites
1. A status code of your own, `<ST>` (task **Manage Status Values**, skill `gaps-filled/order-management/status-values`).
   It is the value your validation rule set matches, so the constraint can never fire on a real order line. Check it:
   `bash gaps-filled/common-features/scripts/export_task.sh <FSCR> DOO_MANAGE_STATUS_VALUES <RUN>/sv` and
   `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/sv/*.zip --find <ST>` must show 1 row in
   `DOO_STATUS_CODES_DEF.csv`.
2. Nothing else: the constraint is on the seeded order-line view `DOO_ORDER_FLINES_V` (column `ORDERED_QTY`), which
   is only referenced.

## Export (read only)
```bash
bash gaps-filled/common-features/scripts/export_task.sh <FSCR> DOO_MANAGE_PROCESS_CONSTRAINTS <RUN>/before
python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --samples 0
for c in <PC> <RS> <VT>; do python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --find $c; done
```
Every `--find` must print 0 rows for every CSV; if a short name is taken, pick another one. CSVs (VERIFIED):
record sets `DOO_CHANGE_CONSTRAINT_DEF`, `ORA_DOO_CONSTRAINT_RECORD_SET_COLUMN`, `ORA_DOO_TRANS_CHANGE_CONSTRAINT_DEF`;
validation rule sets `ORA_DOO_CONSTRAINT_VALIDATION_TEMPLATE`, `..._TEMPLATE_COLUMN`,
`ORA_DOO_TRANS_CONSTRAINT_VALIDATION_TEMPLATE`; constraints `ORA_DOO_CONSTRAINT_SETUP`, `ORA_DOO_TRANS_CONSTRAINT_SETUP`,
`ORA_DOO_CONSTRAINT_CONDITION`, `ORA_DOO_TRANS_CONSTRAINT_CONDITION`; plus `ORA_DOO_CONSTRAINT_ASSIGN` and
`ORA_DOO_CONSTRAINT_EXCLUSION` (role assignments; leave empty).

## Build rows
Write `<RUN>/rows.json` (all in one package):
```json
{
 "DOO_CHANGE_CONSTRAINT_DEF.csv": [{"OrchestrationApplicationCode": "DOO", "RecordSetShortName": "<RS>",
   "DatabaseObjectName": "DOO_ORDER_FLINES_V", "PkRecordSetFlag": "N", "SystemFlag": "N", "DisplayName": "<PC> record set"}],
 "ORA_DOO_CONSTRAINT_RECORD_SET_COLUMN.csv": [{"DOO_CHANGE_CONSTRAINT_DEF.OrchestrationApplicationCode": "DOO",
   "DOO_CHANGE_CONSTRAINT_DEF.RecordSetShortName": "<RS>", "ColumnName": "LINE_ID"}],
 "ORA_DOO_TRANS_CHANGE_CONSTRAINT_DEF.csv": [{"DOO_CHANGE_CONSTRAINT_DEF.OrchestrationApplicationCode": "DOO",
   "DOO_CHANGE_CONSTRAINT_DEF.RecordSetShortName": "<RS>", "Language": "US", "Description": "<PC> test record set",
   "DisplayName": "<PC> record set", "SourceLang": "US"}],
 "ORA_DOO_CONSTRAINT_VALIDATION_TEMPLATE.csv": [{"OrchestrationApplicationCode": "DOO", "ValidationTmpltShortName": "<VT>",
   "DatabaseObjectName": "DOO_ORDER_FLINES_V", "SystemFlag": "N", "ValidationType": "TBL", "DisplayName": "<PC> rule set"}],
 "ORA_DOO_CONSTRAINT_VALIDATION_TEMPLATE_COLUMN.csv": [{"ORA_DOO_CONSTRAINT_VALIDATION_TEMPLATE.OrchestrationApplicationCode": "DOO",
   "ORA_DOO_CONSTRAINT_VALIDATION_TEMPLATE.ValidationTmpltShortName": "<VT>", "ColumnName": "STATUS_CODE",
   "ValidationOp": "=", "ValueString": "<ST>"}],
 "ORA_DOO_TRANS_CONSTRAINT_VALIDATION_TEMPLATE.csv": [{"ORA_DOO_CONSTRAINT_VALIDATION_TEMPLATE.OrchestrationApplicationCode": "DOO",
   "ORA_DOO_CONSTRAINT_VALIDATION_TEMPLATE.ValidationTmpltShortName": "<VT>", "Language": "US",
   "Description": "<PC> test rule set", "DisplayName": "<PC> rule set", "SourceLang": "US"}],
 "ORA_DOO_CONSTRAINT_SETUP.csv": [{"OrchestrationApplicationCode": "DOO", "ConstraintName": "<PC>",
   "DatabaseObjectName": "DOO_ORDER_FLINES_V", "ColumnName": "ORDERED_QTY", "ConstrainedOperation": "U",
   "CheckOnInsertFlag": "N", "EnabledFlag": "N", "HonoredByDefFlag": "N", "OnOperationAction": "0", "SystemFlag": "N",
   "ApplicableRoles": "All roles", "EffectiveStartDate": "<TODAY>", "EffectiveEndDate": "<TODAY>", "DisplayName": "<PC> test"}],
 "ORA_DOO_TRANS_CONSTRAINT_SETUP.csv": [{"ORA_DOO_CONSTRAINT_SETUP.OrchestrationApplicationCode": "DOO",
   "ORA_DOO_CONSTRAINT_SETUP.ConstraintName": "<PC>", "Language": "US", "Description": "<PC> test constraint",
   "DisplayName": "<PC> test", "SourceLang": "US"}],
 "ORA_DOO_CONSTRAINT_CONDITION.csv": [{"ORA_DOO_CONSTRAINT_SETUP.OrchestrationApplicationCode": "DOO",
   "ORA_DOO_CONSTRAINT_SETUP.ConstraintName": "<PC>", "OrchestrationApplicationCode": "DOO", "GroupNumber": "10",
   "RecordSetShortName": "<RS>", "ValidationTmpltShortName": "<VT>", "DatabaseObjectName": "DOO_ORDER_FLINES_V",
   "EnabledFlag": "N", "StartDateActive": "<TODAY>", "EndDateActive": "<TODAY>", "ModifierFlag": "N", "ScopeOp": "ANY",
   "SystemFlag": "N", "UserMessage": "<PC> test message"}],
 "ORA_DOO_TRANS_CONSTRAINT_CONDITION.csv": [{"ORA_DOO_CONSTRAINT_SETUP.OrchestrationApplicationCode": "DOO",
   "ORA_DOO_CONSTRAINT_SETUP.ConstraintName": "<PC>", "ORA_DOO_CONSTRAINT_CONDITION.OrchestrationApplicationCode": "DOO",
   "ORA_DOO_CONSTRAINT_CONDITION.GroupNumber": "10", "ORA_DOO_CONSTRAINT_CONDITION.RecordSetShortName": "<RS>",
   "ORA_DOO_CONSTRAINT_CONDITION.ValidationTmpltShortName": "<VT>", "Language": "US",
   "UserMessage": "<PC> test message", "SourceLang": "US"}]
}
```
- Never set `EnabledFlag` to Y and never use a status other than your own `<ST>` in the rule set.
- `ConstrainedOperation` U = update (VERIFIED; existing rows also use C create, D delete, X cancel).
- Leave CreatedBy / LastUpdatedBy empty (VERIFIED). If your base language is not US, use the Language value of the
  existing translation rows (GUESS).

Build. The record-set column row and the rule-set column row hold only the short codes, so name them with
`--own-code` (the builder accepts such a row only when it holds exactly one of these codes):
```bash
python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json \
  --prefix <PREFIX> --out <RUN>/<PC>.zip --max-len RecordSetShortName=7 --max-len ValidationTmpltShortName=7 \
  --own-code <RS> --own-code <VT>
```
Never import the full export.

## Import
```bash
bash gaps-filled/common-features/scripts/import_task.sh <FSCR> DOO_MANAGE_PROCESS_CONSTRAINTS <RUN>/<PC>.zip <RUN>/import
python3 gaps-filled/common-features/scripts/read_import_log.py <RUN>/import
```
Keep the ProcessId. Success (VERIFIED): details `ConstraintsSetupVO`, `RecordSetSetupVO` and `ValidationTmpltSetupVO`
each "1 rows were processed. 0 rows of them failed"; "Total Objects Failed: 0".
If a short name is longer than 7 characters, the record set / rule set rows fail with `DOO_CNTRS_SHRT_NAME_LENGTH`
while the constraint header still loads (VERIFIED). Then export, and in the next package re-send only your own header
row **unchanged**, through `"_copy_parents": [{"csv": "ORA_DOO_CONSTRAINT_SETUP.csv", "match": {"ConstraintName": "<PC>"}}]`
(built from that new export), with the fixed record set, rule set and condition rows.
If the connection drops after the import started, never import again; wait 2 minutes and export to check.

## Read back
```bash
bash gaps-filled/common-features/scripts/export_task.sh <FSCR> DOO_MANAGE_PROCESS_CONSTRAINTS <RUN>/after
python3 gaps-filled/common-features/scripts/compare_fsm_exports.py <RUN>/before/*.zip <RUN>/after/*.zip --prefix <PREFIX>
python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/after/*.zip --find <RS>
```
Pass (VERIFIED): one new row in each of the 10 CSVs you filled, and `existing changed or missing 0`. The compare counts
the record-set column row as `added_other 1` because it holds only `<RS>`; the `--find <RS>` line for
`ORA_DOO_CONSTRAINT_RECORD_SET_COLUMN.csv` (1 row) proves it is yours. `TOTAL new prefix rows` is 9.

## Rules and limits
- New, disabled records only; never change or re-load another constraint, record set or rule set.
- Never print tokens, server addresses or user names; keep exports and logs in `<RUN>`.

## Worked example (VERIFIED live)
Constraint `FSCRT_AK_GF_PC1`, record set `AKGFRS1`, rule set `AKGFVT1` (STATUS_CODE = `FSCRT_AK_GF_ST1`). Try 1 with
15-character short names: import 100004743514304, header loaded, record set / rule set refused (max 7 characters).
Try 2 with the short names and the PC1 header re-sent unchanged: import 100004743519623 (3 objects, 0 failed),
after-export 100004744475513: against the first export 9 prefix rows + 1 record-set column row added, 0 existing
changed.
