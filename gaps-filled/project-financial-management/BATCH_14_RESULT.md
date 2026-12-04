# Batch 14 result (Project Financial Management, sitting 7, AA, 2026-12-03)

## Time log
| Time | Step |
|---|---|
| 23:49-23:51 | Own tests of Products (needs a product family: own `FSCRT_AA_GF_PF1`), Sprints, Labor Costing Multipliers, Transfer Price Schedules (header only) in parallel: all created, RESULT PASS |
| 23:51-23:52 | Invoice Methods own test (round trip, IntercompanyMethod N): IMPORT PASS, RESULT PASS |
| 23:52-23:53 | 5 SKILL.md files from the fixed template (v1.0.1) |
| 23:53-23:58 | 5 fresh F tests in parallel: all PASS; Products tester: description line said "lookup codes read live by REST" (no lookup is read); Transfer Price Schedules tester: worked example said IMPORT: PASS |
| 23:58 | Template fixed (v1.0.2) for every rows-written skill without lookups |
| 23:58-00:04 | Fresh R tests PRR, SPR, LMR, TPSR (v1.0.2): all PASS, no wrong sentence |
| 23:52-00:06 | Re-tests of the 10 sitting 6 skills after the audit-sentence fix (names ending 2R / 4R): all PASS, no wrong sentence |
| 00:00 | Own read-back of every own, F and R record in new exports: all present |

## Tasks
| Task | Status | Own test record (ProcessId) | Fresh F (ProcessId) | Fresh R (ProcessId) | Write / test / wait min |
|---|---|---|---|---|---|
| Manage Products | tested | FSCRT_AA_GF_PR1 (100004743568020) | PRF (100004743567532) | PRR (100004743569492) | 3 / 8 / 6 |
| Manage Sprints | tested | FSCRT_AA_GF_SP1 (100004744539913) | SPF (100004744541557) | SPR (100004743567614) | 3 / 8 / 6 |
| Manage Labor Costing Multipliers | tested | FSCRT_AA_GF_LM1 (100004743567431) | LMF (100004743569085) | LMR (100004743569348) | 2 / 7 / 5 |
| Manage Transfer Price Schedules | tested | FSCRT_AA_GF_TPS1 (100004743567441) | TPSF (100004743569096) | TPSR (100004743567624) | 3 / 8 / 6 |
| Manage Invoice Methods | tested | FSCRT_AA_GF_IM1 (100004744539985) | IMF (100004744540903) | not needed (no wrong sentence) | 2 / 7 / 5 |
| **Total** | 5 tested | | | | **13 / 38 / 28** |

Sitting 6 re-tests (not new tasks, not on the sitting limit): IMI2R 100004743568168, RMI2R 100004743568217, PP2R 100004744541809, PTB2R 100004743568195, PTC4R 100004743569553, ETP2R 100004743567583, TS2R 100004743569281, CB2R 100004743567565, WTB2R 100004743567574, BC2R 100004743568204. About 10 working and 15 waiting minutes, not on the cards.

## Problems and findings
1. **Transfer price schedule header without lines is accepted**; `read_import_log.py` prints a false `IMPORT: FAIL` (second "0 rows" line for the empty line file), as seen before for attachment categories. The skill says to judge by `Total Objects Failed: 0` and the export.
2. **Products need a product family code**; the skill reads it from a read-only export of Manage Product Families (no REST).
3. Shared package: Invoice Methods and the two intercompany method tasks use one package; their tests ran one after the other. One read-only export of invoice methods (own read-back) overlapped the revenue-method re-test; exports are read only, so nothing changed.
4. Tester suggestions not applied (all in the CHANGELOGs): column order as in the export header, an extra row_check column, a note that shared environments already list earlier test rows.

## Test records (all new, nothing existing changed)
- Products `FSCRT_AA_GF_PR1`, `PRF`, `PRR` (families PF1, PFF, PFR).
- Sprints `FSCRT_AA_GF_SP1`, `SPF`, `SPR` (December 2026 dates).
- Labor costing multipliers `FSCRT_AA_GF_LM1`, `LMF`, `LMR` (factor 1.5).
- Transfer price schedules `FSCRT_AA_GF_TPS1`, `TPSF`, `TPSR` (no lines).
- Invoice methods `FSCRT_AA_GF_IM1`, `IMF` (IntercompanyMethod N).
- Sitting 6 re-test records: `FSCRT_AA_GF_IMI2R`, `RMI2R`, `PP2R`, `PTB2R`, `PTC4R`, `ETP2R`, `TS2R`, `CB2R`, `WTB2R`, `BC2R`.

## What is left
Sitting limit reached (10 tasks). 129 open tasks; see `MODULE_RESULT.md`.
