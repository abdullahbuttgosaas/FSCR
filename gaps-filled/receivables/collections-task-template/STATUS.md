task_code: ORA_IEX_MANAGE_COLLECTIONS_TASK_TEMPLATE
task_name: Manage Collections Task Template
module: Receivables
status: tested
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 12
minutes_to_test: 12
waiting_minutes: 16
fresh_claude_pass: yes (F passed first try; notes only added after, no re-test needed)
route: FSM CSV task import (ZMM_TASK_TEMPLATE.csv header); read back by export and REST crmRestApi activityTemplates
depends_on: none (source object SALES_PARTY from lookup ZMM_ACTIVITY_SOURCE_CD, read live)
test_records: templates GAPFILL_AB_AR10_TT2, GAPFILL_AB_AR10_TT3, GAPFILL_AB_AR10_TT5F (inactive, no tasks); TT1 refused, nothing created
notes: Header only. Task rows (ORA_ACTIVITY.csv) are dropped without a message (twice: lead time 0 and 1); a REST POST of a task to the template was refused HTTP 400 'You must enter a positive number' (nothing created). Next step for tasks inside a template: find the missing task value with one screen-made template exported (then copy its ORA_ACTIVITY row). ConflictId 0 is required on the header (JBO-27014). ProcessIds 100004743594874 (refused), 100004743592460 (TT2), 100004744564218 (TT3), 100004743593896 (fresh F).
