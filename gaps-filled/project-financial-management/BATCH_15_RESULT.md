# Batch 15 result (Project Financial Management, sitting 8, AA, 2026-12-04)

## Time log
| Time | Step |
|---|---|
| 00:25 | Sign-in (waiting, not task time); tracker rebuilt from the cards (70 tested, 129 open) |
| 00:26-00:28 | Read-only exports of 16 candidate tasks (probe) |
| 00:28-00:30 | Transfer price rule lookups read by REST (rule type, calculation method, basis) |
| 00:30-00:32 | Own tests of Project Shifts, Revenue Methods (round trips) and Transfer Price Rules (row written in full) in parallel: all PASS |
| 00:32-00:33 | Workday Patterns own test (copy of a one-shift pattern pointed to the new shift FSCRT_AA_GF_SH1): PASS |
| 00:33-00:34 | Project Schedules own test (copy of a one-pattern schedule pointed to FSCRT_AA_GF_WP1, exceptions left out): PASS |
| 00:34-00:37 | 5 SKILL.md files from the sitting 7 template (now with a sitting/date field and a per-task note for the second listing) |
| 00:37-00:40 | 5 fresh F tests in parallel: all PASS, no wrong sentence |

## Tasks
| Task | Status | Own test record (ProcessId) | Fresh F (ProcessId) | Fresh R | Write / test / wait min |
|---|---|---|---|---|---|
| Manage Revenue Methods | tested | FSCRT_AA_GF_RM1 (100004743567933) | RMF (100004743572080) | not needed | 2 / 7 / 5 |
| Manage Project Shifts | tested | FSCRT_AA_GF_SH1 (100004743571230) | SHF (100004743571266) | not needed | 3 / 7 / 5 |
| Manage Project Workday Patterns | tested | FSCRT_AA_GF_WP1 (100004743568458) | WPF (100004743570259) | not needed | 3 / 8 / 5 |
| Manage Project Schedules | tested | FSCRT_AA_GF_SCH1 (100004743568510) | SCHF (100004743568586) | not needed | 3 / 8 / 5 |
| Manage Transfer Price Rules | tested | FSCRT_AA_GF_TPR1 (100004743567922) | TPRF (100004743569717) | not needed | 3 / 7 / 5 |
| **Total** | 5 tested | | | | **14 / 37 / 25** |

## Problems and findings
1. **Shift, workday pattern and schedule form a chain**: a pattern's detail row names a shift, a schedule's pattern row names a pattern. Each copy is pointed to the PREFIX record made just before it, so no shared record is referenced. The schedule's holiday exceptions are left out (`--drop-child`).
2. **Transfer price rule with method A (basis only)** needs no rate or burden schedule; B and R were not tried.
3. Revenue Methods shares its package with Invoice Methods and the two intercompany method tasks; only one test of that package ran at a time.
4. Tester suggestions only (in the CHANGELOGs): say the schedule's end date is copied from SOURCE; filter listings by PREFIX; remind testers not to paste listings that hold people's names.

## Test records (all new, nothing existing changed)
- Revenue methods `FSCRT_AA_GF_RM1`, `RMF`; shifts `SH1`, `SHF`; workday patterns `WP1`, `WPF` (on shift SH1); schedules `SCH1`, `SCHF` (on pattern WP1); transfer price rules `TPR1`, `TPRF`.

## What is left
Batch 16, then the sitting limit.
