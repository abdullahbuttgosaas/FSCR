# Maintenance, batch 01 result (AB, sitting 1, 2026-12-02)

## Time log

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Sign-in set-up on the Linux laptop (trust file, first sign-in) | 15:30 | 15:36 | waiting, not counted |
| 10 read-only exports, REST probes, my_gaps.csv and tracker | 15:36 | 15:40 | 4 (waiting about 2) |
| Own tests, 5 imports in parallel, after-exports, compares, REST | 15:40 | 15:43 | 3 (waiting about 2) |
| Skills v1.0.0 (generator), fresh F tests (5 in parallel) | 15:43 | 15:47 | 4 |
| Wording fix v1.0.1, R re-tests (5 in parallel) | 15:47 | 15:51 | 4 |
| Sign-in sentence fix v1.0.2, R2 re-test (one agent, 5 tasks) | 15:55 | 16:03 | 8 (run beside batch 02) |

Per task: about 4 working minutes to write and own-test, 5 for the three fresh rounds, 3 waiting (shares of parallel runs).

## Table

| Task | Status | Own test (ProcessId) | Fresh F | R (v1.0.1) | R2 (v1.0.2) |
|---|---|---|---|---|---|
| ORA_MNT_MANAGE_FAILURE_SETS | tested | GAPFILL_AB_M1_FS1 (100004744494209) | FS2F (100004744493598) PASS | FS3R (100004744494309) PASS | FS4R (100004744495309) PASS |
| ORA_CSE_MANAGE_ASSET_GROUP_RULES | tested | GAPFILL_AB_M1_AG1 (100004744492614) | AG2F (100004744494260) PASS | AG3R (100004743537388) PASS | AG4R (100004744495377) PASS |
| ORA_MNT_MANAGE_MAINTENANCE_WORK_AREAS | tested | GAPFILL_AB_M1_WA1 (100004743537149) | WA2F (100004744492665) PASS | WA3R (100004744495142) PASS | WA4R (100004743537552) PASS |
| ORA_MNT_MANAGE_MAINTENANCE_RESOURCES | tested | GAPFILL_AB_M1_RS1 (100004744495034) | RS2F (100004743537255) PASS | RS3R (100004744495155) PASS | RS4R (100004744495423) PASS |
| ORA_MNT_MANAGE_MAINTENANCE_LOOKUPS | tested | GAPFILL_AB_M1_LK1, disabled (100004744493428) | LK2F (100004744495077) PASS | LK3R (100004744493771) PASS | LK4R (100004743538048) PASS |

Every compare: `RESULT: PASS (only prefix rows added, existing changed 0)`; REST read-back count 1 each.

## Problems and findings

- All five own tests passed on the first try. The Maintenance objects take the minimum rows the export shows (code, organization, name, translation in US).
- Lookups: the task covers ORA_MNT_WO_TYPE (system level, no new codes) and ORA_MNT_WO_SUB_TYPE (user level). The export is empty until a first code is imported; after that it lists the whole type (cases (a) and (b) in the skill).
- Testers found unclear sentences (what a clean `--grep` result looks like; `--grep <ORG>` matches partial codes; "flags on every command"). Fixed in v1.0.1 and v1.0.2 and re-tested twice; R2 reported no wrong sentence.
- Organization choice is read live (first active maintenance-enabled organization with ManufacturingPlantFlag False); no code is hard-coded in the skills.

## What is left

Nothing in this batch. All 5 tasks are tested.
