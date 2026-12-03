# Batch 11 result (Project Financial Management, sitting 6, AA, 2026-12-03)

## Time log
| Time | Step |
|---|---|
| 01:10-01:12 | Sign-in in Chrome (waiting, not task time) |
| 01:12 | Read-only exports of 12 candidate tasks in parallel |
| 01:13-01:16 | Own tests (round-trip copies): invoice and revenue methods, period profile, project type billing: all PASS |
| 01:17-01:22 | Project type burdening try 1 refused (no burden schedule exists): back to open; capitalization tries 1-2 refused (grouping method, cost type), try 3 PASS |
| 01:33-01:36 | `row_check.py` and 10 SKILL.md files (one generator, `scripts/gen/gen_s6_skills.py`) |
| 01:36-01:39 | Fresh F tests (invoice methods, project type billing, period profile) in parallel: PASS; template wording faults reported |
| 01:40 | v1.0.1 |
| 01:40-01:44 | Re-tests R: PASS, no wrong sentence; revenue methods F (after invoice methods): PASS; capitalization F (after billing): FAIL (cost type B) |
| 01:45-01:47 | Log reader fixed for empty message codes; capitalization v1.0.2 (R only); re-test R: PASS |
| 01:48 | Own read-back of every record in new exports: all present |

## Tasks
| Task | Status | Own test record (ProcessId) | Fresh F (ProcessId) | Re-test R (ProcessId) | Write / test / wait min |
|---|---|---|---|---|---|
| Manage Invoice Methods: Intercompany Billing Indicator | tested | FSCRT_AA_GF_IMI1 (100004744520786) | IMIF (100004744519586) v1.0.0 | IMIR (100004744521394) v1.0.1 | 3 / 8 / 5 |
| Manage Revenue Methods: Intercompany Billing Indicator | tested | FSCRT_AA_GF_RMI1 (100004744523190) | RMIF (100004744524403) v1.0.1 | not needed | 3 / 7 / 5 |
| Manage Period Profiles | tested | FSCRT_AA_GF_PP1 (100004744519491) | PPF (100004744521332) v1.0.0 | PPR (100004744523622) v1.0.1 | 3 / 8 / 5 |
| Manage Project Types: Billing Indicator | tested | FSCRT_AA_GF_PTB1 (100004744523171) | PTBF (100004744524116) v1.0.0 | PTBR (100004744523632) v1.0.1 | 3 / 8 / 5 |
| Manage Project Types: Capitalization Options | tested | FSCRT_AA_GF_PTC3 (100004744523321); tries PTC1 (100004744522723), PTC2 (100004744523292) refused | PTCF (100004744521430) v1.0.1 FAIL | PTCR (100004744521450) v1.0.2 | 5 / 15 / 10 |
| **Total** | 5 tested | | | | **17 / 46 / 30** |

## Problems and findings
1. **Round trip works for billing methods, period profiles and project types**: copy one working record under a PREFIX name with `clone_record_package.py`, change only the indicator (and description, start date, predefined flag); child rows follow automatically.
2. **Invoice and revenue methods share one package** (ORA_PJB_BILLING_METHOD); each task's export lists only its own class (`I` or `R`). The copied method keeps its billing-extension assignment (the extension is only referenced).
3. **Capitalization options need two more columns**: `CipGroupingMethodCode` (lookup PJC_CIP_GROUPING_METHOD; `PJF_SETUP_GRP_METHOD_MISSING`) and `CapitalCostTypeCode` (lookup PJC_CAPITAL_COST_TYPE; `PJF_SETUP_COST_TYPE_MISS`). Cost type **B is refused** on a plain type (burdened cost journals must be on); R works. Found by the fresh tester: the skill allowed B (fixed in v1.0.2).
4. **`read_import_log.py` hid messages with an empty code** (the B refusal has none): fixed; it now prints `Message Code: . Message Text: ...`.
5. **Manage Project Types: Burdening Options stays open**: try 1 `FSCRT_AA_GF_PTU1` (ProcessId 100004744520898) refused with `PJF_SETUP_BURDEN_SCH_MISSING: Select a burden schedule`; the environment has no burden schedule (export 0 rows). Next step: cost base (done in batch 12) → Manage Burden Structures → Manage Burden Schedules, then retry. Not counted as failed (a missing prerequisite that can be built), written in `my_gaps.csv`.
6. Template wording faults found by the F testers (fixed in v1.0.1, re-tested): "first command" with one command, "(see Prerequisites)" with no message listed, "every row_check line ends with CHECK: PASS", unquoted row_check values, first-export counts.

## Test records (all new, nothing existing changed)
- Invoice methods (IntercompanyMethod Y): `FSCRT_AA_GF_IMI1`, `IMIF`, `IMIR`; revenue methods: `RMI1`, `RMIF`.
- Period profiles (copy of Accounting Period, PreDefinedFlag N): `FSCRT_AA_GF_PP1`, `PPF`, `PPR`.
- Project types (set COMMON): billing `FSCRT_AA_GF_PTB1`, `PTBF`, `PTBR`; capitalization (grouping ALL, cost type R) `PTC3`, `PTCR`.
- Not created (refused): `PTC1`, `PTC2`, `PTCF`, `PTU1`.

## What is left
Batch 12 (done in the same sitting), then the sitting limit.
