# Batch 19 result (Project Financial Management, sitting 10, AA, 2026-12-07/08)

## Time log
| Time | Step |
|---|---|
| 23:32 | Sign-in (waiting, not task time; opened in Chrome as asked); one sign-in covered the whole sitting |
| 23:35-23:50 | Read-only probe exports (WORK `probe10/`); own tests: the three project status control tasks (one after the other, same package), Milestones and Contract Interaction lookups |
| 23:59-00:02 | 5 SKILL.md files: the status tasks from the template `scripts/gen/gen_s10_skills.py` + `s10_tasks.py` (new builder `scripts/clone_multi_top.py`), the two lookups from the tested lookup skill `manage-source-applications` (`scripts/gen/gen_s10_lookups.py`) |
| 00:03-00:06 | Fresh F tests: Milestones, Interaction lookups, Asset Capitalization status: all PASS |
| 00:06 | Asset Capitalization tester: `DESC` used but not defined under Placeholders; Step 2 gave no preference among several user statuses -> the three status skills v1.0.1 |
| 00:07-00:16 | Fresh F on v1.0.1 (one after the other): Burden Transaction, Capitalized Interest: PASS; fresh R Asset Capitalization (STAR): PASS |
| 00:19-00:22 | Cards, evidence, own read-back of every record in new exports |

## Tasks
| Task | Status | Own test record (ProcessId) | Fresh F (ProcessId) | Fresh R (ProcessId) | Write / test / wait min |
|---|---|---|---|---|---|
| Manage Asset Capitalization Project Status Controls | tested | FSCRT_AA_GF_STA1 (100004744569225) | STAF (100004744569375, v1.0.0) | STAR (100004743599925, v1.0.1) | 3 / 8 / 5 |
| Manage Burden Transaction Project Status Controls | tested | FSCRT_AA_GF_STB1 (100004744569254) | STBF (100004744569437, v1.0.1) | not needed | 2 / 7 / 5 |
| Manage Capitalized Interest Project Status Controls | tested | FSCRT_AA_GF_STC1 (100004744568766) | STCF (100004743599910, v1.0.1) | not needed | 2 / 7 / 5 |
| Manage Milestones | tested | FSCRT_AA_GF_MS1 (100004744569269) | MSF (100004744569338) | not needed | 2 / 6 / 4 |
| Manage Contract Interaction Standard Lookups | tested | FSCRT_AA_GF_CI1 (100004744569287) | CIF (100004743601887) | not needed | 2 / 6 / 4 |
| **Total** | | | | | **11 / 34 / 23** |

## Problems and findings
1. The three project status control tasks export the **same** files and rows (every status with all its controls); each control task is tested by a new user status (copy of `Suspended`) with its own control enabled (`CAPITALIZE`, `GENERATE_BURDEN`, `CAPITALIZED_INTEREST`). The status is not a starting status and no next-allowable list names it, so no project can move into it.
2. Project statuses have two top files with the same key (`PJF_PROJECT_STATUSES.csv`, `PJF_STATUS_LIST.csv`); the new helper `scripts/clone_multi_top.py` copies both plus the child rows that point to the source.
3. The interaction lookup task's scope holds two lookup types (`ZMM_INTERACTION_TYPE`, `ZMM_INTERACTION_OUTCOME_CODE`); its export was empty before the first import and listed the type with all 8 codes after it (the REST read-back proves no seeded code changed).
4. The import log prints its one "rows processed" line under Project Next Allowable Status even when that file has 0 rows (testers noted it; suggestion only).

## What is left
Batch 20 (same sitting).
