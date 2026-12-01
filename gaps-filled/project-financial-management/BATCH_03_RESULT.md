# Project Financial Management, batch 03 result (AB, sitting 2)

5 Enterprise Contracts (OKC) tasks: 4 standard lookups and 1 small stand-alone table. Prefix `GAPFILL_AB_PF3_`. All 5 tested.

## Time log (batches 03 and 04 ran side by side; each step covers both)

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Read CONTEXT, CHANGELOG, sitting-1 folder; pick the 10 tasks | 18:58 | 19:05 | 7 |
| Sign-in (waiting, not task time) | 19:05 | 19:05 | 0.5 |
| Read-only exports, 10 tasks (first try lost: run folders missing, re-run) | 19:05 | 19:06 | 1 |
| REST type and code reads (8 lookups) | 19:06 | 19:07 | 1 |
| Own imports + REST read-back + after-export + compare (8 lookups in parallel) | 19:07 | 19:09 | 2 |
| Own imports + after-export + compare (2 tables) | 19:09 | 19:11 | 2 |
| REST probes for the 2 tables (all HTTP 404) | 19:11 | 19:11 | 0.5 |
| Skills written (8 from the tested lookup template, 2 table skills) | 19:11 | 19:14 | 3 |
| Fresh F tests (10 agents in parallel) | 19:14 | 19:18 | 4 |
| Own read-back of the 10 tester records (REST + 2 exports) | 19:18 | 19:19 | 1 |
| Cards, evidence, tracker, reports | 19:19 | 19:24 | 5 |

## Table

| Task | Status | Route | Own test (ProcessId) | Fresh F (ProcessId) | Write / test / wait min |
|---|---|---|---|---|---|
| OKC_MANAGE_CONTRACTS_CONTACT_ROLES | tested | FSM CSV standard lookup OKC_PARTY_CONTACT_ROLE + REST read | GAPFILL_AB_PF3_CT1 (100004744484500) | CT2F (100004743527287) PASS | 2 / 4 / 4 |
| OKC_MANAGE_CONTRACTS_NOTE_TYPES | tested | FSM CSV standard lookup ZMM_NOTE_TYPE + REST read | GAPFILL_AB_PF3_NT1 (100004744483639) | NT2F (100004744484583) PASS | 2 / 4 / 4 |
| OKC_MANAGE_CONTRACTS_PARTY_ROLES | tested | FSM CSV standard lookup OKC_PARTY_ROLE + REST read | GAPFILL_AB_PF3_PR1 (100004744483654) | PR2F (100004743527302) PASS | 2 / 4 / 4 |
| OKC_MANAGE_CONTRACTS_RELATIONSHIP_TYPES | tested | FSM CSV standard lookup OKC_RELATIONSHIP_TYPE + REST read | GAPFILL_AB_PF3_RT1 (100004744485271) | RT2F (100004743527317) PASS | 2 / 4 / 4 |
| OKC_MANAGE_CONTRACTS_RISKS | tested | FSM CSV OKC_RISK_EVENT (export compare) | GAPFILL_AB_PF3_RK1 (100004744483748) | RK2F (100004744482592) PASS | 4 / 4 / 4 |

No R re-tests were needed: every fresh tester passed and reported suggestions only, no wrong sentence. Suggestions are listed on each card and CHANGELOG (not applied).

## Problems and findings

- **Contract lookups are standard, not set-enabled:** unlike the batch-01 contract reasons, these 4 OKC tasks export `FND_APP_STANDARD_LOOKUP`. Read `scope_lookup_types.py` and the export file names before choosing the template.
- **Contract Note Types = `ZMM_NOTE_TYPE`**, the common note type list shared by many applications (65 seeded codes). A new code is still a new record, so not unsafe; the skill says it can show in other applications' note lists.
- **Contract Risks** (`OKC_RISK_EVENT`, columns Name, Description, StartDate, EndDate) imported on the first try with a start date. No REST resource found (`contractRisks`, `contractRiskEvents`, `riskEvents`: HTTP 404); the export compare is the read-back.
- The first export run failed only because the run folders did not exist yet (shell redirect); re-run into the made folders worked. Not an Oracle problem.

## What is left

Nothing in this batch. All 5 tasks are tested.
