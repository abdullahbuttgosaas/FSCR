# Batch 06 result: Inventory Management (sitting 4)

## Time log (UTC, 2026-12-01)
| Time | Step |
|---|---|
| 19:13–19:19 | Sign-in (expired token; Oracle session in Chrome expired, the user signed in again) — waiting |
| 19:19–19:22 | Read-only exports of 10 candidate tasks (in parallel) — waiting |
| 19:22–19:23 | Rows and packages for 5 tasks |
| 19:23–19:26 | 5 imports (the two policy tasks one after the other) and after-exports — waiting |
| 19:26–19:29 | Compare; export noise found and proven; compare helper got `--ignore-col`; 5 SKILL.md written |
| 19:29–19:33 | Fresh tests F (4 in parallel) |
| 19:33–19:47 | Wording fixes; retests R; inspect helper fixed; retests R2/R3; re-sign-in at 19:47 (no user action) |
| 19:47–19:56 | Two older min-max skills fixed and re-tested (R2); policy retests R3 / R2 |
| 19:56–20:00 | STATUS, CHANGELOG, evidence, tracker, this report |

## Tasks
| Task | Status | Working min | Waiting min | Own test (ProcessId) | Fresh tests (ProcessId) |
|---|---|---|---|---|---|
| INV_MANAGE_ABC_ASSIGNMENT_GROUPS | tested | 16 | 9 | FSCRT_HF_GF_AAG1 (100004744491673) | F AAG1F (100004744492166), R AAG1R (100004744491765) |
| WSH_MANAGE_PICK_WAVE_RELEASE_RULES | tested | 19 | 10 | FSCRT_HF_GF_PWR1 (100004743535106) | F PWR1F (100004743535144), R PWR1R (100004743535195), R2 PWR1R2 (100004743535281) |
| INV_MANAGE_PICKING_RULE_ASSIGNMENTS | tested | 17 | 9 | rule FSCRT_HF_GF_PR1, seq 901, disabled (100004743533439) | F PR1F seq 902 (100004743533522), R PR1R seq 903 (100004744491754) |
| ORA_MANAGE_MIN_MAX_PLANNING_POLICY_PROFILE_ASSIGNMENTS | tested | 22 | 12 | MMC1 + MMP1 (100004744492041) | F MMC1F+MMP1F (100004743534801), R MMC1R+MMP1F (100004744491776), R2 MMC1+MMP1F (100004744492253), R3 MMC1F+MMP1R (100004743535484) |
| ORA_INV_POLICY_PROFILE_ASSIGNMENTS | tested | 18 | 12 | MMC1R + MMP1 (100004743535116) | F MMC1F+MMP1 (100004743533728), R MMC1R+MMP1R (100004744492301; prerequisite profile MMP1R 100004744492281), R2 MMC1+MMP1R2 (100004743533876) |

Minutes are shares of a batch run in parallel. All own and fresh records were read back by Claude with a before/after export compare (only prefix rows added, existing changed 0). No REST resource was found for these objects (names tried returned 404).

Re-opened earlier cards (fix and re-test, not counted as new):
- ORA_MANAGE_MIN_MAX_PLANNING_POLICY_PROFILES: compare fixed for export noise; R2 FSCRT_HF_GF_MMP1R2 (100004743535426) PASS.
- ORA_MANAGE_MIN_MAX_CLASSIFICATION_GROUPS: same fix; R2 FSCRT_HF_GF_MMC1R2 (100004743533806) PASS.

## Problems and findings
- Export noise in the min-max package: `ORA_MIN_MAX_PLANNING_CLASSIFICATION_CRITERIA_VALUE.csv` shows a different CategoryName for the same stored category id from one export to the next (the two before-exports, taken with no import in between, already differed). `compare_fsm_exports.py` now has `--ignore-col CSV:Column`; the four min-max skills use it for that one column.
- `inspect_export.py --grep` stopped after 3 matching rows, which could hide an existing record in a name check. Fixed: `--grep` now prints every match plus a count line (`--rows N` still limits). This also makes the name checks of the earlier skills safe; their wording ("list every row containing that text" was not in them) needs no change.
- Picking rule assignments are children of the rule: the rule's rows go in unchanged with `--keep-parent`; assignments are loaded DISABLED (EnabledFlag N) so picking in the organization does not change.
- Policy profile assignments: a classification may carry several profiles; the org row needs OrganizationId and SubinventoryId read by REST.
- Sign-in: the cloud listener needs the Oracle sign-in address in the user's Chrome; the user approved passing it to Chrome in this sitting.

## What is left
43 tasks open (see MODULE_TRACKER.csv). Next batch: account aliases (2 tasks, same package), default packing configurations, consumption rules, shipping document sequences.
