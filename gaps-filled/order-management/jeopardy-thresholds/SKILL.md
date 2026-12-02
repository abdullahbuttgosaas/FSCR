# Manage Jeopardy Thresholds (DOO_MANAGE_JEOPARDY_THRESHOLDS) - create a new jeopardy threshold by FSM CSV

## What it is and when to use
Order Management (Orders) setup task **Manage Jeopardy Thresholds**. A jeopardy threshold says how late a task of a
given task type (optionally of one process and task) may be before the order line is in jeopardy, as delay ranges
with a jeopardy score each. Use this skill to add a **new threshold** for your own test task type through FSCR's
task-level CSV import. It never changes an existing threshold.

Route: FSM CSV. No public REST resource used; the read-back is a second export.

## Placeholders
| Placeholder | Meaning | Rule |
|---|---|---|
| `<FSCR>` | FSCR repository root (run every command from here) | |
| `<RUN>` | new, empty run folder outside any git repo and outside shared folders (exports hold user names) | |
| `<PREFIX>` | your test prefix, e.g. `FSCRT_XX_GF_` | upper case |
| `<JT>` | new threshold code, e.g. `<PREFIX>JT1` | 15 chars VERIFIED to work |
| `<TT>` | an existing task type code of your own (see Prerequisites) | must already exist |
| `<SCORE>` | jeopardy score of the range, a whole number | VERIFIED 1005; pick one inside one of your own jeopardy priority ranges (GUESS: any whole number is accepted) |

## Notes for every run (VERIFIED)
- Use separate empty `<RUN>/before/` and `<RUN>/after/` folders: the compare step expects exactly one ZIP in each.
  FSCR names its output files after the environment, so never list, print or share the file names in `<RUN>` or the
  raw logs; quote only ProcessIds, codes and counts.
- If a sign-in is still valid (token cache), do not sign in again; sign in only on 401/403.
- `import_task.sh` prints interim lines such as "StatusCode: (unknown)": ignore them. Judge the import only by
  `read_import_log.py`: "Status: Completed successfully" and "Total Objects Failed: 0". Child business objects marked
  "This object was already processed" are normal.

## Sign-in
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`
(the person signs in in the browser; never type or print a password or token). On 401/403 sign in again.

## Prerequisites
1. A task type of your own, `<TT>` (task **Manage Task Types**, skill `gaps-filled/order-management/task-types`).
   Check it exists: export `DOO_MANAGE_TASK_TYPES` to `<RUN>/tt` and run
   `python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/tt/*.zip --find <TT>` (`DOO_TASK.csv` must
   show 1 row). If it does not exist, create it with that skill first; never use someone else's task type.
2. Optional: a jeopardy priority range of your own that holds `<SCORE>` (task **Manage Jeopardy Priorities**, skill
   `gaps-filled/order-management/jeopardy-priorities`). The load itself does not need it (VERIFIED: not checked).
3. Process name and task code are optional (VERIFIED: a threshold with only a task type loads). Leave them empty;
   linking to someone else's orchestration process would make your threshold act on their orders.

## Export (read only)
```bash
bash gaps-filled/common-features/scripts/export_task.sh <FSCR> DOO_MANAGE_JEOPARDY_THRESHOLDS <RUN>/before
python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --samples 2
python3 gaps-filled/common-features/scripts/inspect_export.py <RUN>/before/*.zip --find <JT>
```
CSVs (VERIFIED): `DOO_JEOPARDY_THRESHOLD.csv` (header: code, task type, optional process/task, name),
`ORA_DOO_JEOPARDY_THRESHOLD_SETUP.csv` (delay ranges), `ORA_DOO_TRANS_ORCH_JEOPARDY_HEADERS.csv` (header translation),
`ORA_DOO_TRANS_ORCH_JEOPARDY_THRESHOLDS.csv` (range translation). `--find <JT>` must print 0 rows for every CSV.

## Build rows
Write `<RUN>/rows.json`:
```json
{
 "DOO_JEOPARDY_THRESHOLD.csv": [{"JeopardyCode": "<JT>", "OrchestrationApplicationCode": "DOO", "TaskType": "<TT>",
   "Name": "<JT> test"}],
 "ORA_DOO_JEOPARDY_THRESHOLD_SETUP.csv": [{"DOO_JEOPARDY_THRESHOLD.JeopardyCode": "<JT>",
   "DOO_JEOPARDY_THRESHOLD.OrchestrationApplicationCode": "DOO", "OrchestrationApplicationCode": "DOO",
   "SequenceNumber": "1", "MinimumDelayValue": "0", "MinimumUom": "MINUTES", "MaximumDelayValue": "2",
   "MaximumUom": "DAYS", "JeopardyScore": "<SCORE>"}],
 "ORA_DOO_TRANS_ORCH_JEOPARDY_HEADERS.csv": [{"DOO_JEOPARDY_THRESHOLD.JeopardyCode": "<JT>",
   "DOO_JEOPARDY_THRESHOLD.OrchestrationApplicationCode": "DOO", "Name": "<JT> test", "Language": "US",
   "Description": "<JT> test threshold", "SourceLang": "US"}],
 "ORA_DOO_TRANS_ORCH_JEOPARDY_THRESHOLDS.csv": [{"DOO_JEOPARDY_THRESHOLD.JeopardyCode": "<JT>",
   "DOO_JEOPARDY_THRESHOLD.OrchestrationApplicationCode": "DOO", "ORA_DOO_JEOPARDY_THRESHOLD_SETUP.SequenceNumber": "1",
   "Language": "US", "Description": "<JT> low", "SourceLang": "US"}]
}
```
- `TaskType` holds the task type **code** (the `TaskType` value in `DOO_TASK.csv`) (VERIFIED).
- Units seen in the export: `MINUTES`, `DAYS` (VERIFIED); `HOURS` is a GUESS.
- More ranges: add rows with SequenceNumber 2, 3 ... whose minimum equals the previous maximum, each with its own
  translation row (GUESS: only one range was loaded live).
- Leave CreatedBy / LastUpdatedBy empty (VERIFIED). If your base language is not US, use the Language value of the
  existing translation rows (GUESS).

```bash
python3 gaps-filled/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json \
  --prefix <PREFIX> --out <RUN>/<JT>.zip
```
Never import the full export.

## Import
```bash
bash gaps-filled/common-features/scripts/import_task.sh <FSCR> DOO_MANAGE_JEOPARDY_THRESHOLDS <RUN>/<JT>.zip <RUN>/import
python3 gaps-filled/common-features/scripts/read_import_log.py <RUN>/import
```
Keep the ProcessId. Success (VERIFIED): business object "Orchestration Jeopardy Threshold", detail
`JeopardyHeadersSetupVO` "1 rows were processed. 0 rows of them failed", "Total Objects Failed: 0" (ranges and
translations are not counted separately).
If the connection drops after the import started, never import again; wait 2 minutes and export to check.

## Read back
```bash
bash gaps-filled/common-features/scripts/export_task.sh <FSCR> DOO_MANAGE_JEOPARDY_THRESHOLDS <RUN>/after
python3 gaps-filled/common-features/scripts/compare_fsm_exports.py <RUN>/before/*.zip <RUN>/after/*.zip --prefix <PREFIX>
```
Pass: 4 new rows (one in each CSV) and `existing changed or missing 0`.

## Rules and limits
- New records only; never change or re-load an existing threshold, never use another person's task type or process.
- Never print tokens, server addresses or user names; keep exports and logs in `<RUN>`.

## Worked example (VERIFIED live)
Threshold `FSCRT_AK_GF_JT1` on task type `FSCRT_AK_GF_TT1`, one range 0 minutes - 2 days, score 1005: export
ProcessId 100004743514130, import ProcessId 100004743513593 (1 row, 0 failed), after-export ProcessId 100004743506955:
4 new rows, 0 existing changed.
