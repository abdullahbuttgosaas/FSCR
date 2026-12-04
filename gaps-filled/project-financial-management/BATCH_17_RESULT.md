# Project Financial Management, batch 17 result (AB, sitting 7)

Prefix `GAPFILL_AB_PF17_`. The four project account-rule tasks (same package and scope: Payables, Purchasing, Receiving, Inventory) and Manage Milestones.

## Time log (2026-12-05, PC)

| Step | Minutes |
|---|---|
| Writing and own tests plus fresh tests (sum of the table, working) | 59 |
| Waiting (imports, exports, sub-agent runs; sign-in not counted) | 27 |

Minutes are estimates (batch shares); sign-in is never task time. Fresh tests ran as sub-agents.

## Table

| Task | Status | Route | Write+test min | Waiting min | Test records / ProcessIds |
|---|---|---|---:|---:|---|
| PJC_UPDATE_PAYABLES_ACCOUNT_RULES | tested | FSM CSV (XLA_ADR_RULE + DETAIL + TRANSLATION) | 13 | 6 | GAPFILL_AB_PF17_AP1; ProcessId 100004744542036 |
| PJC_MANAGE_PURCHASING_ACCOUNT_RULES | tested | FSM CSV (XLA_ADR_RULE + DETAIL + TRANSLATION) | 10 | 5 | GAPFILL_AB_PF17_PO1; ProcessId 100004743574186 |
| PJC_UPDATE_RECEIVING_ACCOUNT_RULES | tested | FSM CSV (XLA_ADR_RULE + DETAIL + TRANSLATION) | 10 | 5 | GAPFILL_AB_PF17_RC1; ProcessId 100004743573249 |
| PJC_UPDATE_INVENTORY_ACCOUNT_RULES | tested | FSM CSV (XLA_ADR_RULE + DETAIL + TRANSLATION) | 10 | 5 | GAPFILL_AB_PF17_CS1; ProcessId 100004744542126 |
| PJT_MANAGE_MILESTONES | tested | FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE) | 16 | 6 | GAPFILL_AB_PF17_MS1; ProcessId 100004743575323 |
| Total | 5 tested | | 59 | 27 | |

Test records: all names start with the batch prefix; none can be deleted by CSV.

## Problems and findings
- The four account-rule tasks export the same XLA_ADR files (25 rules of all applications). Each skill copies one simple working rule of its application as a new, disabled rule. Tests of tasks sharing a package ran one after the other.
- A ZIP built from the export of a sister task is refused with HTTP 400 before any process starts (VERIFIED three times): build from the export of the same task.
- Manage Milestones is the lookup type PJT_REQMT_MILESTONE (found in the export metadata; no lookup search by name worked): same recipe as the other standard-lookup tasks.
- Wording faults found by fresh testers were fixed and re-tested (see each CHANGELOG).

## What is left
Nothing in this batch.
