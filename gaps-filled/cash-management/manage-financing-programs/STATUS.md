task_code: ORA_CE_MANAGE_FINANCING_PROGRAMS
task_name: Manage Financing Programs
module: Cash Management
status: failed
filled_by: AB
date: 2026-12-01
minutes_to_write: 5
minutes_to_test: 1
waiting_minutes: 2
fresh_claude_pass: n/a (failed: HTTP 403, nothing sent)
route: REST financingPrograms (create in describe); no FSM CSV (export flag N)
depends_on: privilege for REST financingPrograms for the signed-in user (missing); own test legal entity (GAPFILL_AB_B14_LE*)
test_records: none (no POST sent)
notes: Cash Management batch 04 (sitting 2). failed. Cause (VERIFIED 2026-11-30 and 2026-12-01): REST GET /fscmRestApi/resources/11.13.18.05/financingPrograms answers HTTP 403 for the test user (missing privilege, not a sign-in problem: other REST calls in the same minute answered 200); describe answers 200 with create, mandatory FinancingProgramCode, FinancingProgramName, FinancingOptionTypeCode, SigningLegalEntity, child financingProgramLegalEntityAssociation (LegalEntity, EffectiveStartDate). CSV export: 'CSVExportImportSupportedFlag is N', no ZIP. As instructed by AB, no attempt to get around the 403 (no POST). Oracle's public 26B/26D REST lists and role pages do not name the privilege. Next step: AB asks the environment owner for the privilege that allows financing programs for the test user (Cash Manager or a custom role), then run skill manage-financing-programs from Prerequisite 1 (new program on own legal entity).
