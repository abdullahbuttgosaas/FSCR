# Revenue Management, batch 05 result (AB, sitting 2)

Prefix `GAPFILL_AB_RV5_`. Rule header, assignment, template, profile and system options tasks.

## Time log (2026-12-03, PC)

| Step | Minutes |
|---|---|
| Writing and own tests (sum of the table, working) | 56 |
| Waiting (imports, exports, sub-agent runs; sign-in not counted) | 18 |

Minutes are estimates (batch shares); sign-in is never task time. Fresh tests ran as sub-agents in parallel.

## Table

| Task | Status | Route | Working min | Waiting min | Test records / ProcessIds |
|---|---|---|---:|---:|---|
| ORA_MANAGE_ADDITIONAL_SATISFACTION_EVENT_RULES | tested | FSM CSV | 11 | 3 | own GAPFILL_AB_RV5_AE1 (ProcessId 100004744538852); fresh GAPFILL_AB_RV5_AE2F (ProcessId 100004744539511) |
| ORA_VRM_MANAGE_REVENUE_PRICING_DIMENSION_ASSIGNMENTS | tested | FSM CSV | 13 | 3 | own GAPFILL_AB_RV5_DA1 (ProcessId 100004744539344); fresh GAPFILL_AB_RV5_DA2F (ProcessId 100004743567133) |
| ORA_VRM_MANAGE_PERFORMANCE_OBLIGATION_TEMPLATES | failed | FSM CSV (rows written in full) | 14 | 6 | tries: ProcessId 100004744535792 (FND_CMN_CMPLT_FLDS), 100004744540055 (JBO-26041), 100004744535806 (JBO-26041 with who columns); nothing created |
| ORA_VRM_MANAGE_REVENUE_PRICE_PROFILES | failed | FSM CSV (rows written in full) | 12 | 5 | tries: ProcessId 100004744539365, 100004744540131, 100004743566268 (all FND_CMN_ENTR_VLUE); nothing created |
| ORA_VRM_MANAGE_REVENUE_SYSTEM_OPTIONS | written (unsafe to test) | FSM CSV (one global row) | 6 | 1 | none |
| Total | 2 tested, 2 failed, 1 written | | 56 | 18 | |

Test records: all names start with the batch prefix; none can be deleted by CSV.

## Problems and findings
- Additional satisfaction event rules: header only loaded first try with an id placeholder; the seeded context is not needed.
- Pricing dimension assignments: header loaded first try (inactive; structure name of a seeded VRM structure used as the instance code).
- Performance obligation templates and standalone selling price profiles FAILED after 3 tries each (causes in their STATUS.md and SKILL.md): exports are empty so there is no row to copy, the lookups behind the coded columns cannot be read by REST, and Oracle names no column (`FND_CMN_ENTR_VLUE`, `JBO-26041`). Next step: make one record on the screen of each, export, copy the row values.
- System options: written, unsafe (one global row, permanent).

## What is left
Two failed tasks need one screen-made example each (see above).
