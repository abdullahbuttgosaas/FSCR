# Batch 09 result (Project Financial Management, sitting 5, AA, 2026-12-03)

## Time log
| Time | Step |
|---|---|
| 23:56-00:08 | Sign-in (waiting, not task time; the first browser launch did not open Chrome, the second did) |
| 00:08 | Read-only exports of 9 candidate tasks in parallel (7 value-set tasks, Contract Types, Key Performance Indicators): all 0 rows; PJC value sets HTTP 500 (no ZIP) |
| 00:09-00:10 | ModuleId per product read from standard lookup types; REST `valueSets` checked (independent sets use ValidationType `INDEP`); helper `value_set_package.py` |
| 00:10 | PJF own test: IMPORT PASS; `value_set_readback.py` written: READBACK PASS (export + REST) |
| 00:11-00:13 | Own tests of GMS, PJB, PJO, PJC (export retried: OK), PJR, PJT in parallel: all PASS except PJT read-back (see batch 10) |
| 00:16 | 7 SKILL.md files (one template, `scripts/gen/gen_value_set_skills.py`) |
| 00:16-00:19 | 6 fresh F tests in parallel (PJT waited: same scope as PJF): all PASS; testers reported wording faults (same template) |
| 00:20 | v1.0.1 |
| 00:20-00:23 | 5 re-tests R (GMS, PJB, PJO, PJC, PJR): all PASS; the GMS tester found 2 more wrong sentences |
| 00:26 | v1.0.2 |
| 00:27-00:30 | 6 re-tests R on v1.0.2 (incl. PJF): all PASS, no wrong sentence |
| 00:36 | Own read-back of every own, F and R record in a new export per task: all present, 2 values each |

## Tasks
| Task | Status | Own test record (ProcessId) | Fresh F (ProcessId) | Re-test R v1.0.1 | Re-test R v1.0.2 | Write / test / wait min |
|---|---|---|---|---|---|---|
| Manage Grants Management Value Sets | tested | FSCRT_AA_GF_GMV1 (100004743558478) | GMVF (100004744500901) | GMVR (100004743552369) | GMV2R (100004743558964) | 3 / 10 / 6 |
| Manage Project Billing Value Sets | tested | FSCRT_AA_GF_PBV1 (100004743550804) | PBVF (100004744519112) | PBVR (100004743552388) | PBV2R (100004744520292) | 3 / 10 / 6 |
| Manage Project Control Value Sets | tested | FSCRT_AA_GF_POV1 (100004744508765) | POVF (100004744519146) | POVR (100004744519272) | POV2R (100004743558947) | 3 / 10 / 6 |
| Manage Project Costing Value Sets | tested | FSCRT_AA_GF_PCV1 (100004743552191) | PCVF (100004744519129) | PCVR (100004744519289) | PCV2R (100004744519346) | 3 / 10 / 8 |
| Manage Project Foundation Value Sets | tested | FSCRT_AA_GF_PFV1 (100004744500826) | PFVF (100004743558658) | (not run: waited for PJT) | PFV2R (100004743552582) | 5 / 10 / 6 |
| **Total** | 5 tested | | | | | **17 / 50 / 32** |

Tasks ran in parallel; the wall clock for all 7 value-set tasks was about 28 minutes (00:08-00:36).

## Problems and findings
1. **All value-set exports are empty** (seeded value sets are not exported), so rows were written in full. The only independent text value set among the PJ* sets in REST showed the codes to use: ValidationType `INDEP`, ValueDataType `VARCHAR2`, ValueSubtype `TEXT`.
2. **Module scope = ModuleId**, as for attachment categories: every value set must carry the scope module's ModuleId (read live from the product's lookup types). Accepted on the first try with empty audit columns.
3. **REST `valueSets?q=ValueSetCode=...&expand=values`** shows each new set and its values: a second, independent read-back.
4. **PJC export HTTP 500** once (no ZIP); the retry worked. Written into the PJC skill.
5. Fresh testers' wrong sentences (one shared template): v1.0.1 (shared-environment counts, `hasMore=False`, row count = 1 + values, package-only counts) and v1.0.2 (the "hang" rule, the "full path" rule, RUN not created). All re-tested; no wrong sentence left.

## Test records (all new, nothing existing changed)
Independent value sets with values V1 and V2: GMS `FSCRT_AA_GF_GMV1`, `GMVF`, `GMVR`, `GMV2R`; PJB `PBV1`, `PBVF`, `PBVR`, `PBV2R`; PJO `POV1`, `POVF`, `POVR`, `POV2R`; PJC `PCV1`, `PCVF`, `PCVR`, `PCV2R`; PJF `PFV1`, `PFVF`, `PFV2R`.

## What is left
Batch 10 (PJR and PJT value sets, Contract Types and its two billing-indicator tasks), then the sitting limit.
