# Batch 10 result (Project Financial Management, sitting 5, AA, 2026-12-03)

## Time log
| Time | Step |
|---|---|
| 00:11-00:13 | PJR and PJT value sets own tests (run with batch 09): PJR PASS; PJT try 1 created but not in the task export |
| 00:13-00:15 | PJT diagnosis: the task export lists PJF-module value sets; try 2 with the PJF ModuleId: READBACK PASS |
| 00:16-00:34 | PJR and PJT skills, fresh F, fixes v1.0.1 and v1.0.2, re-tests (see `BATCH_09_RESULT.md`; PJT fresh tests waited for PJF: same scope) |
| 00:17-00:22 | Contract Types: tries 1 and 2 refused (set), try 3 PASS; read-back by export (REST `contractTypes` returns 0 rows) |
| 00:22-00:26 | Key Performance Indicators try 1 refused with no message; parked as open with cause and next step (see below); replaced by the two contract-type indicator tasks |
| 00:27-00:31 | Exports of the two indicator tasks (same package and scope as Manage Contract Types); `contract_type_package.py`; own tests CTIC1 and CTIP1: PASS (first run under zsh passed `--intercompany Y` as one argument: builder refused, nothing imported; rerun under bash) |
| 00:32 | 3 contract-type SKILL.md files (one template) |
| 00:33-00:42 | 3 fresh F tests one after the other (shared scope): all PASS, no wrong sentence; own read-back of all 6 contract types |

## Tasks
| Task | Status | Own test record (ProcessId) | Fresh F (ProcessId) | Re-test R | Write / test / wait min |
|---|---|---|---|---|---|
| Manage Project Resource Management Value Sets | tested | FSCRT_AA_GF_PRV1 (100004743558495) | PRVF (100004744508945) | PRVR (100004744500932) v1.0.1; PRV2R (100004744519321) v1.0.2 | 3 / 10 / 6 |
| Manage Project Management Value Sets | tested | FSCRT_AA_GF_PTV2 (100004744500855); try 1 PTV1 (100004743552141) wrong module | PTVF (100004743558859) v1.0.1 | PTV2R (100004744520415) v1.0.2 | 5 / 14 / 9 |
| Manage Contract Types | tested | FSCRT_AA_GF_CT1 (100004744520099); tries 100004744500884, 100004744508992 refused | CTF (100004744523061) | not needed | 6 / 12 / 9 |
| Manage Contract Types: Intercompany Billing Indicator | tested | FSCRT_AA_GF_CTIC1 (100004744519418) | CTICF (100004744523077) | not needed | 3 / 6 / 5 |
| Manage Contract Types: Interproject Billing Indicator | tested | FSCRT_AA_GF_CTIP1 (100004744520431) | CTIPF (100004744520483) | not needed | 3 / 6 / 5 |
| **Total** | 5 tested | | | | **20 / 48 / 34** |

## Problems and findings
1. **Manage Project Management Value Sets is scoped to the Project Foundation module**, not PJT: a value set with the PJT ModuleId is created (REST shows it) but never appears in this task's export. The skill reads the PJF lookup types. The PJF and PJT value-set exports therefore list the same rows; their tests must not overlap.
2. **Contract types need SetCode and SetNameTrans together.** No set: `JBO-27014: Attribute SetId in ContractTypeEO is required`. SetCode only: `OKC_SETUP_INVALID_SETID`. Both: accepted. The set name is read live from REST `setIdSets`.
3. **REST `contractTypes` returns 0 rows** for every query (no filter, by name), also for the new types (GUESS: business-unit data access). The export is the proof.
4. The two indicator tasks import only the Contract Type object (1 object in the log); Manage Contract Types reports 5 objects. All three list every contract type.
5. **Key Performance Indicators (PJS_MANAGE_KEY_PERFORMANCE_INDICATORS) stays open**: FSM CSV exists (PJS_PERF_KPI_RULE, _TRANSLATION, _THRESHOLD, export 0 rows), no REST resource. Try 1 `FSCRT_AA_GF_KPI1` (ProcessId 100004744520222) was refused with an empty status detail; nothing was created. Likely cause (GUESS): `MeasureCode` must be a seeded performance-measure code (table PJS_MT_MEASURES_B), which neither the export nor REST shows. Next step: get a valid measure code (Manage Performance Measures export, or Oracle's KPI import template docs), then tries 2 and 3. Not counted as failed: the failure protocol was not finished (only 1 try), and it is written in `my_gaps.csv`.

## Test records (all new, nothing existing changed)
- Value sets (V1, V2): PJR `FSCRT_AA_GF_PRV1`, `PRVF`, `PRVR`, `PRV2R`; PJT `PTV2`, `PTVF`, `PTV2R`, and `PTV1` (stored under the PJT module, outside this task's scope).
- Contract types (Intent S, class CONTRACT, set COMMON): `FSCRT_AA_GF_CT1`, `CTF`; intercompany `CTIC1`, `CTICF`; interproject `CTIP1`, `CTIPF`.
- Not created: `FSCRT_AA_GF_KPI1` (refused).

## What is left
Sitting limit reached (10 tasks). 149 open tasks; see `MODULE_RESULT.md`.
