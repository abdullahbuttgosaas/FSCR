task_code: ORA_POQ_MANAGE_SUPPLIER_QUALIFICATION_MESSAGES
task_name: Manage Supplier Qualification Messages
module: Sourcing and Supplier Management
status: failed
filled_by: AB
date: 2026-11-28
minutes_to_write: 3
minutes_to_test: 0
waiting_minutes: 1
fresh_claude_pass: no (not run: nothing can be loaded)
route: MESSAGES file + scheduled process Upload Comma-Separated Values File for Import Process (job name not published); REST messages read only
depends_on: the job package and definition of Upload Comma-Separated Values File for Import Process (read once on the page); a way to upload the file (upload privilege or File Import and Export)
test_records: none
notes: Sourcing batch 06 (sitting 3). FAILED, proven cause: no FSM CSV (task export refused, flag N, 2026-11-28); REST messages is read only (describe: get only, 2026-11-28; POQ has 363 messages, ModuleType LBA, ModuleKey PrcPoqCommon); the file route (MESSAGES file + scheduled process Upload Comma-Separated Values File for Import Process) cannot be started by script because the job package and definition name are not published (Common Features 3 doc searches, 1 more web search 2026-11-28); and uploadFileToUcm is refused for the test user (HTTP 400, empty answer, 3 tries + 2 probes on two accounts in batch 05) while importBulkData cannot carry a MESSAGES file. Nothing was loaded. Same blocker as Common Features Manage Messages (batch 23). Next step: AB reads the job package and definition once on Scheduled Processes > Schedule New Process > Upload Comma-Separated Values File for Import Process (or MOS 2174930.1) and uploads the Step 2 file (a GAPFILL_AB_ POQ message) once on File Import and Export; then run skill Steps 4 and 5.
