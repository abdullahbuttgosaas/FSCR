# Batch 16 result (Project Financial Management, sitting 8, AA, 2026-12-04)

## Time log
| Time | Step |
|---|---|
| 00:38-00:40 | Own tests of Assistance Listing Numbers, Terms and Conditions (category + term) and Nonlabor Resources in parallel: first two PASS; Nonlabor Resources try 1 refused (`PJF_NLR_EXP_TYPE_NOT_USAGES`), nothing created |
| 00:40-00:42 | Prerequisite: own expenditure type with the Usages class. Try ETU1 refused (`PJF_EXPTYPE_AT_LEAST_ONE_SET`: source had no COMMON set), nothing created; ETU2 (copy of a type with a COMMON set, one class row changed to USG) created |
| 00:42-00:43 | Nonlabor Resources try 2 on FSCRT_AA_GF_ETU2: created (log reader's known false IMPORT: FAIL; export proves it) |
| 00:43-00:44 | Resource Pools judged: every pool needs a real person as manager (email); left open. Staffing status lookups read; Staffing Statuses try 1: PASS |
| 00:44-00:45 | Burden structure type lookup read; Burden Structures try 1 (own cost base CB1, a test cost code, own expenditure type ET1): PASS |
| 00:45-00:47 | 5 SKILL.md files (same template) |
| 00:47-00:51 | 5 fresh F tests in parallel: all PASS, no wrong sentence |
| 00:52 | Own read-back of every own and F record (22 records) in new exports: all present; refused tries absent |

## Tasks
| Task | Status | Own test record (ProcessId) | Fresh F (ProcessId) | Fresh R | Write / test / wait min |
|---|---|---|---|---|---|
| Manage Assistance Listing Numbers | tested | FSCRT_AA_GF_AL1 (100004743568577) | ALF (100004743570635) | not needed | 2 / 7 / 5 |
| Manage Terms and Conditions | tested | FSCRT_AA_GF_TC1 (100004743570249) | TCF (100004743568774) | not needed | 3 / 7 / 5 |
| Manage Nonlabor Resources | tested | FSCRT_AA_GF_NL2 (100004743571336); try 1 NL1 (100004743568602) refused | NLF (100004743572222) | not needed | 4 / 12 / 8 |
| Manage Project Resource Staffing Statuses | tested | FSCRT_AA_GF_SS1 (100004743570535) | SSF (100004743571381) | not needed | 3 / 7 / 5 |
| Manage Burden Structures | tested | FSCRT_AA_GF_BS1 (100004743570550) | BSF (100004743568807) | not needed | 4 / 9 / 6 |
| **Total** | 5 tested | | | | **16 / 42 / 29** |

## Problems and findings
1. **Nonlabor resources need an expenditure type with the Usages class (USG)**; none existed, so an own one was made by a round-trip copy with the class changed. An expenditure type copy needs a COMMON set row, or Oracle refuses it (`PJF_EXPTYPE_AT_LEAST_ONE_SET`).
2. **Burden structure done**: the burden chain now has a cost base (FSCRT_AA_GF_CB1) and a structure (FSCRT_AA_GF_BS1). Next for Burdening Options: a burden schedule on BS1 (`my_gaps.csv`).
3. **Staffing status**: `ObjectType = ASSIGNMENT` with a system status from `PJR_ASSIGN_STATUS` was accepted; `InitialStatusFlag = N` keeps it from becoming anybody's starting status.
4. **Resource Pools left open**: each pool row carries a manager's display name and e-mail (a real person). A test pool would name a real person as its manager, so it was not loaded this sitting; next step: check whether the manager columns can stay empty (one try), else judge it against the unsafe rule.
5. ProcessIds on this environment are not issued in order (a later run can get a lower number); the testers' doubts about the worked examples' ProcessIds were checked against the import logs.

## Test records (all new, nothing existing changed)
- Assistance listings `FSCRT_AA_GF_AL1`, `ALF`; terms categories `TC1`, `TCF` (terms `TC1_T1`, `TCF_T1`); nonlabor resources `NL2`, `NLF`; staffing statuses `SS1`, `SSF`; burden structures `BS1`, `BSF`.
- Prerequisite: expenditure type `FSCRT_AA_GF_ETU2` (class USG). Not created (refused): `NL1`, `ETU1`.

## What is left
Sitting limit reached (10 tasks). 119 open tasks; see `MODULE_RESULT.md`.
