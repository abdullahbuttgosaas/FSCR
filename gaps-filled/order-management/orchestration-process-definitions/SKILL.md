# Manage Orchestration Process Definitions (DOO_MANAGE_ORCHESTRATION_PROCESS_DEFINITIONS) - create a new draft orchestration process by FSM CSV

## What it is and when to use
Order Management setup task **Manage Orchestration Process Definitions**. An orchestration process is the list of
fulfillment steps (schedule, reserve, ship, invoice ...) that an order line runs through. Use this skill to create a
**new draft process of your own** (status New, never deployed or released) by copying the steps of an existing process
from a read-only export, through FSCR's task-level CSV import. It never changes an existing process. A draft process
is not used by any order until someone releases it and assigns it with process assignment rules.

Route: FSM CSV. No public REST resource exists for process definitions (VERIFIED: several resource names return 404).

## Placeholders
| Placeholder | Meaning | Rule |
|---|---|---|
| `<FSCR>` | FSCR repository root (run every command from here) | |
| `<RUN>` | new, empty run folder outside any git repo and outside shared folders (exports hold user names) | |
| `<PREFIX>` | your test prefix, e.g. `FSCRT_XX_GF_` | upper case |
| `<NAME>` | new process name, `<PREFIX>` + about 3 characters, e.g. `FSCRT_XX_GF_OP1` | must not exist yet |
| `<DICT>` | name of the new process's own rule dictionary: `<NAME>` + `D` | |
| `<SOURCE>` | an existing process name in the export to copy the steps from | read from the export |
| `<TODAY>` | today's date as `YYYY/MM/DD` | |
| `<GF>` | `gaps-filled` | |

## Notes for every run (VERIFIED)
- Use a separate empty folder for every export and import (`<RUN>/before`, `<RUN>/import`, `<RUN>/probe`,
  `<RUN>/after`); create `<RUN>` yourself, the scripts create the sub-folders. FSCR names
  its output files after the environment: never list, print or share the file names in `<RUN>` or the raw logs; quote
  only ProcessIds, codes and counts.
- `import_task.sh` prints interim lines such as "StatusCode: (unknown)" and "ProcessCompletedFlag: False/True;
  StatusCode: (no result yet); ResultCount: 0": ignore them. Judge each import only by `log_lines.py`. Never print a
  raw log or export output in full; read it only through `log_lines.py` or `grep` for `ProcessId` and `zip ok`.
- If a read-only **export** fails (for example "Connection reset by peer", "no zip"), run it again into a new empty
  folder; that is safe. The "never import again" rule is only for imports.
- **The task export lists only released processes.** Your new draft process never appears in it, so the read-back is
  Oracle's own duplicate-name check (see Read back), not an export compare.
- If a sign-in is still valid (token cache), do not sign in again; sign in only on 401/403.

## Sign-in
`python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser`
(the person signs in in the browser; never type or print a password or token).

## Prerequisites
1. At least one existing (released) process in the environment to copy the steps from. It is only read, never
   changed. Its steps use seeded task types and services, so no other record is needed.
2. The draft status code: read it live (VERIFIED: `NEW` means draft; `RELEASED` is the released one):
   ```bash
   python3 <GF>/common-features/scripts/rest_read.py /fscmRestApi/resources/11.13.18.05/standardLookups/DOO_PROCESS_RELEASE_STATUS_CD/child/lookupCodes --fields LookupCode,Meaning
   ```
   Use the code whose Meaning is "New".

## Export (read only)
```bash
bash <GF>/common-features/scripts/export_task.sh <FSCR> DOO_MANAGE_ORCHESTRATION_PROCESS_DEFINITIONS <RUN>/before
python3 <GF>/common-features/scripts/inspect_export.py <RUN>/before/*.zip --samples 0
```
13 CSVs (VERIFIED). The ones used here: `DOO_ORCHESTRATION_PROCESS.csv` (one row per process: ProcessName,
DooProcessVersion, ProcessReleaseStatusCode, RuleDictionaryName ...), `ORA_DOO_ORCHESTRATION_PROCESS_TRANS.csv`
(display name, description), `ORA_DOO_ORCHESTRATION_PROCESS_STEP_DEFINITION.csv` and
`ORA_DOO_TRANS_ORCH_PROCC_STEP_DEF.csv` (steps and their names), `ORA_DOO_ORCHESTRATION_PROCESS_RULE_DICTIONARY.csv`
(each process's own rule dictionary, XML in one cell). Choose `<SOURCE>`: print the process names and step counts:
```bash
python3 -c "import zipfile,csv,io,glob,collections;csv.field_size_limit(2**31-1);z=zipfile.ZipFile(glob.glob('<RUN>/before/*.zip')[0]);r=lambda n:list(csv.DictReader(io.StringIO(z.read(n).decode('utf-8-sig'))));print([p['ProcessName'] for p in r('DOO_ORCHESTRATION_PROCESS.csv')]);print(collections.Counter(s['DOO_ORCHESTRATION_PROCESS.ProcessName'] for s in r('ORA_DOO_ORCHESTRATION_PROCESS_STEP_DEFINITION.csv')))"
```
Take the process with the fewest steps. `<NAME>` must not be in the list.

## Build rows
```bash
python3 <GF>/order-management/orchestration-process-definitions/scripts/copy_process.py --export <RUN>/before/*.zip \
  --source <SOURCE> --name <NAME> --dict <DICT> --start <TODAY> --status NEW --out <RUN>/rows.json
python3 <GF>/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/rows.json \
  --prefix <PREFIX> --out <RUN>/op.zip
```
`copy_process.py` copies the process row, its translation, its steps and step names, and its rule dictionary under the
new name `<DICT>`, unchanged except: ProcessName `<NAME>`, RuleDictionaryName `<DICT>`, status NEW, no deployed BPEL
version or composite, start date `<TODAY>`, display name `<NAME>`. CreatedBy / LastUpdatedBy get the export's
SubmittedBy at build time (never printed). Never import the full export.

**Not in the package (VERIFIED refused):** step dependencies (`ORA_DOO_ORCHESTRATION_STEP_DEPENDENCY.csv`) and status
conditions (`ORA_DOO_ORCHESTRATION_PROCESS_STATUS_COND.csv`). Oracle refuses every such row for a process that is not
released, with "You must provide a valid value for the ProcessName attribute for the
OrchestrationSetupAMImpl.importStepDependency service" (and `StatusConditionSetupAMImpl.importProcessStatusCondition`),
both in the same import as the new process and in a later import on their own. If they are in the package, the
process row is still created but the log ends "Completed with errors" and those rows are lost (VERIFIED). So keep
them out. Add dependencies and status
conditions on the page (task Manage Orchestration Process Definitions) before you release the process.

## Import
```bash
bash <GF>/common-features/scripts/import_task.sh <FSCR> DOO_MANAGE_ORCHESTRATION_PROCESS_DEFINITIONS <RUN>/op.zip <RUN>/import
python3 <GF>/common-features/scripts/log_lines.py <RUN>/import
```
Keep the ProcessId. Success: detail objects `ProcessDefinitionSetupVO` and `RuleDictionarySetupVO` "1 rows were
processed. 0 rows of them failed" and "Total Objects Failed: 0" (VERIFIED: Processed 14, Succeeded 14, Failed 0). The step rows belong to `ProcessDefinitionSetupVO` (hierarchical; counted as 1 row).
If the connection drops after the import started, never import again; wait 2 minutes and do the read back.

## Read back
The export does not show draft processes (VERIFIED), and there is no REST resource. Read it back by sending **only the
process row** again: Oracle refuses an existing name and creates nothing (VERIFIED):
```bash
python3 <GF>/order-management/orchestration-process-definitions/scripts/copy_process.py --export <RUN>/before/*.zip \
  --source <SOURCE> --name <NAME> --dict <DICT> --start <TODAY> --status NEW --probe --out <RUN>/probe.json
python3 <GF>/common-features/scripts/build_fsm_package.py --export <RUN>/before/*.zip --rows <RUN>/probe.json \
  --prefix <PREFIX> --out <RUN>/probe.zip
bash <GF>/common-features/scripts/import_task.sh <FSCR> DOO_MANAGE_ORCHESTRATION_PROCESS_DEFINITIONS <RUN>/probe.zip <RUN>/probe
python3 <GF>/common-features/scripts/log_lines.py <RUN>/probe
```
Pass: a line starting `Message Code: DOO_ORCHD_UNIQUE_PROCESSNAME. Message Text: Process name <NAME> already exists
in the orchestration process definition.` (the text continues " Enter a unique process name."; match the code, not
the whole text). That proves the process exists. In a passing probe the other lines look like a failure, and that is
expected: `ProcessDefinitionSetupVO` "Completed with errors ... 1 rows of them failed" and "Total Objects Failed: 14". (If instead `ProcessDefinitionSetupVO` shows
"0 rows of them failed", the process did NOT exist before and the probe has just created it: the main import failed.)
Then prove nothing existing changed: export again into `<RUN>/after` and
```bash
python3 <GF>/common-features/scripts/compare_fsm_exports.py <RUN>/before/*.zip <RUN>/after/*.zip --prefix <PREFIX>
```
must show `existing changed or missing 0` (it shows 0 new rows too, because the draft is not exported).

## Rules and limits
- Only new processes with your prefix; never re-import an existing process (it would update it).
- Never set the status to RELEASED and never deploy: a released process can be picked by process assignment rules
  for real orders.
- The draft keeps its steps but has no step dependencies or status conditions (see Build rows); add them on the page.
- The process name length: `<PREFIX>` + 3-4 characters works (VERIFIED, 15 characters).
- Draft processes cannot be deleted by CSV; leave your test process in place (it is never used by orders).

## Worked example (VERIFIED live, codes and ProcessIds only)
- Export 100004744537446: 2 released processes. Source: the one with 6 steps.
- Import 100004744537668 (with dependency and status-condition rows): process row and dictionary processed, 6
  dependency and 12 status-condition rows refused (ProcessName not valid); the process FSCRT_AK_GF_OP1 was created.
- Import 100004744537902 (process row sent again): refused DOO_ORCHD_UNIQUE_PROCESSNAME "Process name
  FSCRT_AK_GF_OP1 already exists" = read back. After-exports 100004744538811, 100004744538938: 0 existing changed.
- Import 100004744539279 (dependency and status-condition rows alone, process existing): all 18 refused, same message.
- Fresh test (FSCRT_AK_GF_OPF): export 100004744535872, import 100004743567050 (0 failed), probe 100004743566333
  (DOO_ORCHD_UNIQUE_PROCESSNAME), after-export 100004743566571 (0 changed). ProcessIds do not rise in order.
