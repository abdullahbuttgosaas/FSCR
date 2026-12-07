# Batch 20 result (Project Financial Management, sitting 10, AA, 2026-12-07/08)

## Time log
| Time | Step |
|---|---|
| 23:50-23:58 | Own tests: Burdening Options on project types (own schedule BSC3), Note Type Mapping, Party Role Sources (own party role code PR1 made first), Capitalized Interest Rate Schedules, Default Interest Rate Schedule (own capital type PTI1 made first) |
| 23:59-00:02 | 5 SKILL.md files (template `scripts/gen/gen_s10_skills.py` + `s10_tasks.py`) |
| 00:03-00:08 | Fresh F tests in parallel (different packages): Burdening Options, Note Type Mapping, Party Role Sources, Interest Rate Schedules: all PASS, no wrong sentence |
| 00:07-00:12 | Default Interest Rate Schedule fresh F: PASS, but 3 wrong sentences (export lists every project type, not only capital ones; counts as fixed facts; "NAME free" / "NEW name" copied from the create template) -> v1.0.1 with a capital-flag check in Step 2 |
| 00:13-00:19 | Fresh R on v1.0.1 (PTIR): PASS, no wrong sentence |
| 00:19-00:22 | Cards, evidence, own read-back |

## Tasks
| Task | Status | Own test record (ProcessId) | Fresh F (ProcessId) | Fresh R (ProcessId) | Write / test / wait min |
|---|---|---|---|---|---|
| Manage Project Types: Burdening Options | tested | FSCRT_AA_GF_PTBO1 (100004744568795) | PTBOF (100004743601965) | not needed | 2 / 7 / 5 |
| Manage Project Note Type Mapping | tested | FSCRT_AA_GF_OB1 (100004743598810) | OBF (100004744568974) | not needed | 3 / 8 / 5 |
| Manage Contract Party Role and Contact Sources | tested | source for own role FSCRT_AA_GF_PR1 (100004743601696; role code made first, 100004744568829) | source for PRF (100004744570016; role 100004744568989) | not needed | 3 / 9 / 6 |
| Manage Capitalized Interest Rate Schedules | tested | FSCRT_AA_GF_CIS1 (100004744568913) | CISF (100004743603003) | not needed | 3 / 8 / 5 |
| Manage Default Interest Rate Schedule on Project Types | tested | schedule CIS1 on own type FSCRT_AA_GF_PTI1 (100004744569318; type made first, 100004743598835) | on PTIF (100004744570097, v1.0.0; type 100004743599883) | on PTIR (100004743603160, v1.0.1; type 100004743602274) | 3 / 9 / 6 |
| **Total** | | | | | **14 / 41 / 27** |

## Problems and findings
1. **Burdening Options** (open with a cause since sitting 9) is now tested on the own burden chain: a new type with BurdenCostFlag Y and schedule `FSCRT_AA_GF_BSC3`.
2. **Note type mapping objects** carry one ModuleId, the same on every object row; none of the ZMM lookup types has that id. The skill reads it from the export and never prints it.
3. **Party role sources** need a party role code first; a new own code (lookup `OKC_PARTY_ROLE`) was made with the tested gap skill `manage-contract-party-roles`, never a seeded role.
4. **Capitalized interest rate schedules** take the same organization hierarchy values as burden schedules (read only from the BU options export); accepted at the first try.
5. **Default Interest Rate Schedule** has no records of its own: each import updates a project type. It was tested only on own capital types made for the test (PTI1, PTIF, PTIR); the compare shows `changed 1` (only that type) and prints RESULT FAIL by design; the row check is the proof.
6. ProcessIds are not issued in order on this environment (two testers took this for a typo).

## What is left
Sitting limit reached (10 tasks tested). 99 open tasks; see `MODULE_RESULT.md`.
