task_code: IEX_MANAGE_COLLECTIONS_TASK_STANDARD_LOOKUPS
task_name: Manage Collections Task Standard Lookups
module: Receivables
status: tested
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 12
minutes_to_test: 10
waiting_minutes: 14
fresh_claude_pass: yes (F passed; it found that Step 1 printed the ZIP name, which holds the environment name: fixed; R passed with no wrong sentence)
route: FSM CSV task import (generic lookup type + code + translations); read back by REST standardLookups (the task export never lists new types)
depends_on: Collections module id read live by REST descriptiveFlexfields (IEX_BANKRUPTCIES_FLEX)
test_records: GAPFILL_AB_AR10_TL3, GAPFILL_AB_AR10_TL4F, GAPFILL_AB_AR10_TL5R (code C1 disabled each); GAPFILL_AB_AR10_TL2 (component module id, not used further); TL1 refused, nothing created
notes: ModuleId is required (JBO-27014) and ModuleKey IEX does not fill it. No Collections lookup type is visible by REST; the id is read from IEX_BANKRUPTCIES_FLEX, the only Collections flexfield with an application-level id (same kind as the Receivables lookup module id). GUESS: that the Collections lookup page filters on this id. ProcessIds 100004743592390 (refused), 100004744562927 (TL2), 100004744564188 (own PASS), 100004744564205 (F), 100004743594947 (R). This also gives a next step for the failed Manage Collections Lookups card (same ModuleId problem); that card is left unchanged.
