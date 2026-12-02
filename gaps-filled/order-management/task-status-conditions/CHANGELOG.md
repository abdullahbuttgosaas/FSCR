# CHANGELOG - Manage Task Status Conditions (DOO_MANAGE_TASK_STATUS_CONDITIONS)

## 2026-12-01 (sitting 2, batch 03)
- Own test try 1: conditions for FSCRT_AK_GF_TT1 import 100004743514144: 3 rows refused, JBO-25072 'Applying List binding LOV_SourceTaskStatusCode ... leads to no matching row'; nothing created.
- Diagnosis: the source-status list comes from the task type's status list (ORA_DOO_PROCESS_TASK_STATUS in Manage Status Values); TT1 had none. Loaded it: export 100004744470901, import 100004743513644 (3 rows, 0 failed), after-export 100004743514183 (3 new, 0 changed).
- Try 2, same package unchanged: import 100004744470918 (3 rows, 0 failed); after-export 100004743506969: 3 new rows, 0 existing changed.
- Fresh test F (TTF/STF): status list import 100004743515513, conditions import 100004743514374: 3+3 new rows, 0 changed. PASS.
- Wording fixes after F: task-type existence check added (Prerequisite 1); partial status list case (GUESS); --samples 0 instead of sample rows (existing codes can hold people's names); judge by the last status line; business object named.
- Re-test R (TTR/STR): task-type export 100004743517261, status list export 100004743515844, import 100004743515885, after 100004743517303; conditions export 100004743514536, import 100004744471233, after 100004743516340: 3+3 new rows, 0 changed. PASS, no wrong sentence.
- Tester R suggestions, not applied: list all 9 columns of DOO_STATUS_DEF; run the conditions --find before Prerequisite 3; name <RUN>/tt in the Notes folder list; explain the '+' compare lines; partial-list case is still GUESS.
