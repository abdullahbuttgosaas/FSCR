# Batch 21 result (Project Financial Management, sitting 11, AA, 2026-12-08)

## Time log
| Time | Step |
|---|---|
| 00:20-00:29 | Probe exports (read only) of the next candidates (`probe11`) |
| 00:30-00:44 | Own tests: Capitalized Interest Rates (CIR1), Resource Pools (RP1), Region Layouts (RL1), Reporting RBS (RBS1), Action Controls (on own source application SA1) |
| 00:56-01:04 | SKILL.md files written (`scripts/gen/gen_s11_skills.py`) |
| 01:05-01:07 | First fresh tests started; **the session stopped here** (no tester finished, no card written) |
| 22:53 | Resumed session: sign-in (waiting, not task time); stopped-session state rebuilt from the WORK logs; wording slip "rate name name" fixed before testing |
| 22:54-22:58 | Fresh F tests again (names ending in 2F), in parallel: all PASS |
| 22:58-23:04 | Wrong sentences fixed (CIR, AC: v1.0.1); fresh R tests: PASS, no wrong sentence |
| 23:05-23:10 | Final read-back exports, cards, evidence |

## Tasks
| Task | Status | Own test record (ProcessId) | Fresh F (ProcessId) | Fresh R (ProcessId) | Write / test / wait min |
|---|---|---|---|---|---|
| Manage Capitalized Interest Rates | tested | FSCRT_AA_GF_CIR1 (100004744569844) | CIR2F (100004744582182) | CIR2R (100004744582358, v1.0.1) | 3 / 7 / 5 |
| Manage Action Controls | tested | on own source application FSCRT_AA_GF_SA1 (100004743605003) | AC2F (100004744583038; source code made first, 100004744582164) | AC2R (100004743616024, v1.0.1; source code 100004744582384) | 3 / 7 / 5 |
| Manage Region Layouts | tested | FSCRT_AA_GF_RL1 (100004744569949) | RL2F (100004744580884) | not needed | 3 / 6 / 4 |
| Manage Resource Pools | tested | FSCRT_AA_GF_RP1 (100004743603321) | RP2F (100004743613639) | not needed | 3 / 7 / 5 |
| Manage Reporting Resource Breakdown Structures | tested | FSCRT_AA_GF_RBS1 (100004744570401) | RBS2F (100004743613710) | not needed | 3 / 8 / 5 |
| **Total** | | | | | **15 / 35 / 24** |

## Problems and findings
1. **Stopped session.** The first session of this sitting did its own tests and wrote the skills, then stopped while its first fresh testers ran. Those testers never reported, so they are not counted; the fresh tests were run again with new names. Records the stopped testers created (CIRF, RLF, RPF, RBSF, and an action control on own source code SAF) are proven present in the final exports and listed on the cards as "stopped tester".
2. **Capitalized Interest Rates**: the tester found that the Step 2 expenditure-type check could never print its NOT FOUND branch (it read `r[0]` before testing `r`). Fixed in v1.0.1; R PASS.
3. **Action Controls** are keyed by a source application code: NAME must already exist in lookup `PJF_PM_PRODUCT_CODE` (made with the tested gap skill `manage-source-applications`). v1.0.0 said "pick a NAME that does not exist yet"; fixed in v1.0.1; R PASS.
4. **Resource Pools**: tested with no manager columns, so no person is named. This is a new pool under the seeded "All Resources" parent, which changes nothing that exists.
5. **Reporting RBS**: a round-trip copy of "Planning Resource". The one element that names a person is dropped from the copy.
6. Testers raised the same suggestions again and again: redirect `rest_call.py` output to a file, use one wait time after a dropped connection, and say that ProcessIds are not issued in order. These are in the CHANGELOGs.

## What is left
Batch 22 follows (same sitting).
