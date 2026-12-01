# Batch 02 - General Ledger gap fill (FSCRT_SS_GF_)

Date 26/11/2026, tester SS, test environment. Sitting 1.

## Time log
| Time | Step |
|---|---|
| 17:13 | Read-only exports of 4 candidates (encumbrance types, processing schedules, GL lookups, intercompany lookups) |
| 17:14-17:17 | Own live loads: encumbrance type and processing schedule (parallel), after-exports, REST read-back |
| 17:17-17:19 | 2 SKILL.md written; fresh tests ET1F / PS1F started |
| 17:19-17:22 | Exports of 5 more candidates. Budget scenario: CSV with the seeded parent row stopped before upload (re-sending an existing record breaks the pack rule); REST POST route used |
| 17:22-17:26 | Budget skill, fresh test BS1F, 2 wording fixes, re-test BS1R. Lookups: not in genericLookups REST, deferred |
| 17:24-17:29 | Carry forward rule: try 1 refused, try 2 succeeded; skill; fresh test CF1F |
| 17:29-17:33 | Statistical units of measure: safe way checked and impossible; skill written, not loaded |

## Tasks
| Task | Status | Working min | Waiting min | Test records (FSM ProcessId / ValueId) |
|---|---|---:|---:|---|
| ORA_GL_MANAGE_ENCUMBRANCE_TYPES | tested | 14 | 8 | FSCRT_SS_GF_ET1 (4489827), ET1F (4489869) |
| GL_MANAGE_PROCESSING_SCHEDULES | tested | 14 | 8 | FSCRT_SS_GF_PS1 (4489826), PS1F (4489870) |
| GL_DEFINE_BUDGET | tested (REST) | 16 | 6 | FSCRT_SS_GF_BS1, BS1F (454618), BS1R (454619) |
| ORA_GL_ENCUMBRANCE_CARRY_FORWARD_RULES | tested | 18 | 10 | CF1 try 1 refused (4489896, nothing created), FSCRT_SS_GF_CF1 (4489905), CF1F (4489924) |
| GL_MANAGE_STATISTICAL_UNITS_OF_MEASURE | written (unsafe to test) | 12 | 4 | none |

Minutes are approximate (tasks ran in parallel).

## Problems and findings
- Value-set based tasks (budget scenarios): the FSM CSV route needs the parent value set row in the ZIP. That re-sends an
  existing (seeded) record, which the pack's CLAUDE.md forbids; the attempt was blocked before upload. The REST
  `valueSets/{code}/child/values` POST creates only the new value and is the route in the skill.
- Encumbrance carry forward rules: `ApplicationShortName` must be `GL` (SQLGL -> JBO-27014 ChartOfAccountsId required).
- Statistical units of measure: unsafe on a shared environment (attaches to an existing shared account value; no CSV
  removal). No account value set allows a test-prefix value (the test chart allows 4 characters).
- GL and intercompany lookup values: exports empty and the lookup types are not in the genericLookups REST resource;
  next sitting tries standardLookups / commonLookups.
- Two tester "wrong sentence" reports were checked and found not true (inspect_export.py prints the rows, and hides user
  names); recorded in the CHANGELOGs, no change.

## What is left
145 tasks open (see MODULE_TRACKER.csv); the 38 "neither" tasks still need a read-only REST check before they can be
called screen-only.
