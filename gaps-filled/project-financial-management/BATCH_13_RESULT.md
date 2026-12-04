# Batch 13 result (Project Financial Management, sitting 7, AA, 2026-12-03)

## Time log
| Time | Step |
|---|---|
| 19:31 | Sign-in (waiting, not task time) |
| 19:32-19:34 | Read-only exports of 14 candidate tasks (probe) |
| 19:34-19:36 | Own tests of Spread Curves, Funding Sources, Product Families (round trip) and Releases (rows written in full) in parallel: all IMPORT PASS, RESULT PASS |
| 19:36-23:40 | Project Note Type own test stopped before the import: the REST lookup read failed (DNS lookup error, then a hang). Cause: the sign-in had expired and the REST client waited for a new login. Nothing was imported. Signed in again at 23:40 (waiting, not task time) |
| 23:41-23:43 | Project Note Type own test: IMPORT PASS, REST READBACK PASS, RESULT PASS |
| 23:43-23:46 | 4 SKILL.md files from one template (`scripts/gen/gen_s7_skills.py`); Project Note Type built from the tested Manage Contract Note Types skill (same lookup type) |
| 23:46-23:49 | 5 fresh F tests in parallel: all PASS; Product Families tester reported wrong sentences (audit-column sentence, unused DESC/START placeholders) |
| 23:49-23:51 | Template fixed (v1.0.1); later v1.0.2 for Releases (description line) |
| 23:51-00:00 | Fresh R tests: SCR, FSR, PFR, RLR on v1.0.1 and RL2R on v1.0.2: all PASS, no wrong sentence |
| 00:00 | Own read-back of every own, F and R record in new exports: all present |

## Tasks
| Task | Status | Own test record (ProcessId) | Fresh F (ProcessId) | Fresh R (ProcessId) | Write / test / wait min |
|---|---|---|---|---|---|
| Manage Spread Curves | tested | FSCRT_AA_GF_SC1 (100004743566941) | SCF (100004744539934) | SCR (100004744540892) | 3 / 8 / 5 |
| Manage Funding Sources | tested | FSCRT_AA_GF_FS1 (100004744541291) | FSF (100004744540653) | FSR (100004743568127) | 3 / 8 / 5 |
| Manage Product Families | tested | FSCRT_AA_GF_PF1 (100004744539827) | PFF (100004744540662) | PFR (100004743569062) | 3 / 8 / 5 |
| Manage Releases | tested | FSCRT_AA_GF_RL1 (100004744540628) | RLF (100004743568029) | RLR (100004744540882), RL2R (100004743567605) | 3 / 10 / 6 |
| Manage Project Note Type | tested | FSCRT_AA_GF_PNT1 (100004744541314) | PNTF (100004743568049) | not needed (no wrong sentence) | 2 / 8 / 6 |
| **Total** | 5 tested | | | | **14 / 42 / 27** |

## Problems and findings
1. **Expired sign-in looks like a network error**: the first REST call failed with a DNS lookup error, the retry hung while FSCR's REST client waited on port 8765 for a new login. Killing that listener and signing in again fixed it. Nothing was imported before the fix.
2. **Wrong template sentence found by a tester**: "the audit columns are left empty (VERIFIED: Oracle accepts them empty)". None of these exports has audit columns. Fixed in v1.0.1 and re-tested; the same sentence was in the 10 sitting 6 skills, fixed there too and every one re-tested (see `BATCH_14_RESULT.md`).
3. **Project Note Type** uses the same lookup type `ZMM_NOTE_TYPE` as Manage Contract Note Types (another task code); the type row goes in unchanged and the import log counts 2 rows (type + code).
4. Two F testers had an after-export that returned no ZIP (rc 1, `no result yet` / connection reset); the retry into a new folder worked, as the skills say. Step 5 now names that retry folder.

## Test records (all new, nothing existing changed)
- Spread curves `FSCRT_AA_GF_SC1`, `SCF`, `SCR` (copies of `Prorated Even`, new code = name).
- Funding sources `FSCRT_AA_GF_FS1`, `FSF`, `FSR` (copies of `Internal`, start 2026/01/01).
- Product families `FSCRT_AA_GF_PF1`, `PFF`, `PFR` (code = name).
- Releases `FSCRT_AA_GF_RL1`, `RLF`, `RLR`, `RL2R` (release number = name).
- Note type codes `FSCRT_AA_GF_PNT1`, `PNTF` in `ZMM_NOTE_TYPE`.

## What is left
Batch 14 (Products, Sprints, Labor Costing Multipliers, Transfer Price Schedules, Invoice Methods), then the sitting limit.
