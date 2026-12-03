task_code: PJF_MANAGE_CAPITALIZATION_OPTIONS_ON_PROJECT_TYPES
task_name: Manage Project Types: Capitalization Options
module: Project Financial Management
status: tested
filled_by: AA
date: 2026-12-03
minutes_to_write: 5
minutes_to_test: 15
waiting_minutes: 10
fresh_claude_pass: yes (fresh F on v1.0.1 FAILED: cost type B refused, a wrong sentence; fixed in v1.0.2; fresh R PASS v1.0.2, no wrong sentence)
route: FSM CSV (PJF_PROJECT_TYPE + TRANSLATION), round-trip copy of a plain COMMON project type with EnableCapitalizationFlag=Y, CipGroupingMethodCode and CapitalCostTypeCode read live; read-back by second export
depends_on: a plain project type in set COMMON; lookups PJC_CIP_GROUPING_METHOD and PJC_CAPITAL_COST_TYPE
test_records: FSCRT_AA_GF_PTC1 (100004744522723, try 1: PJF_SETUP_GRP_METHOD_MISSING, nothing created); FSCRT_AA_GF_PTC2 (100004744523292, try 2: PJF_SETUP_COST_TYPE_MISS, nothing created); FSCRT_AA_GF_PTC3 (100004744523321, own test); FSCRT_AA_GF_PTCF (100004744521430, fresh F (v1.0.1)); FSCRT_AA_GF_PTCR (100004744521450, re-test R (v1.0.1))
notes: PFM batch 11 (sitting 6, AA). Earlier tries refused (see test_records); cause proven by the Oracle message and fixed one column at a time. Own test: IMPORT PASS; second export: only the new rows added, removed 0, changed 0 (RESULT PASS); row_check: EnableCapitalizationFlag Y, grouping ALL, cost type R. First fresh test PTCF on v1.0.1 (after the Billing task, same scope): FAIL. The tester chose COSTTYPE B, which the skill allowed; Oracle refused it with an empty message code: 'The option to create burdened cost accounting journals must be enabled when the capitalization option construction in progress cost type is burdened'. Nothing was created (export compare added 0). read_import_log.py did not print messages with an empty code: fixed (pattern now accepts an empty code). Skill v1.0.2: COSTTYPE must be R, B refusal listed under Prerequisites. Fresh R PTCR on v1.0.2: PASS, no wrong sentence. Own read-back of all records in a new export: all present.
