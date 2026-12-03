task_code: DOO_MANAGE_ORCHESTRATION_PROCESS_DEFINITIONS
task_name: Manage Orchestration Process Definitions
module: Order Management
status: tested
filled_by: AK
date: 2026-12-03
minutes_to_write: 10
minutes_to_test: 12
waiting_minutes: 9
fresh_claude_pass: yes (F pass; wording fixed; R pass)
route: FSM CSV (task-level export/import; read back by duplicate-name probe import)
depends_on: an existing released process to copy steps from (read only); draft status code from lookup DOO_PROCESS_RELEASE_STATUS_CD
test_records: draft processes FSCRT_AK_GF_OP1 (dictionary FSCRT_AK_GF_OP1D), FSCRT_AK_GF_OPF (OPFD), FSCRT_AK_GF_OPR (OPRD); status NEW, never released or deployed
notes: Creates a new draft process (header, translation, steps, own rule dictionary). Limits (VERIFIED, 3 tries): step dependencies and status conditions are refused for a process that is not released ("You must provide a valid value for the ProcessName attribute", imports 100004744537668 and 100004744539279), so they are left to the page; the task export lists only released processes, so the read back is a probe import that Oracle refuses with DOO_ORCHD_UNIQUE_PROCESSNAME (creates nothing). 0 existing records changed in every after-export. retest_after_wording_fix: done
