# Receivables gap fill: module result

Module: Receivables (ERP). Initials: AM. Prefix: FSCRT_AM_GF_. Route used: FSCR task-level FSM CSV import
(`shared/setup-import/task-level-import`), read back by task-level export (`shared/setup-export/task-level-export`).

## Cumulative counts (all sittings)

| Status | Count |
|---|---:|
| tested | 10 |
| written (unsafe to test) | 0 |
| failed | 0 |
| screen-only | 0 |
| left (open) | 64 |
| **Total missing tasks** | **74** |

## Sitting 1 (30/11/2026, batches 01 and 02)

Counts this sitting: tested 10, written-unsafe 0, failed 0, screen-only 0. Left for the next sitting: 64.

| Task | Status | Working min | Waiting min | Test records |
|---|---|---:|---:|---|
| AR_MANAGE_STATEMENT_CYCLES | tested | 26 | 9 | FSCRT_AM_GF_SC1, _SCR, _S2R, _S3R |
| AR_MANAGE_REVENUE_CONTINGENCIES | tested | 13 | 4 | FSCRT_AM_GF_RC1, _RCF |
| IEX_MANAGE_AGING_METHODS | tested | 11 | 4 | FSCRT_AM_GF_AM1, _AMF |
| AR_MANAGE_INTEREST_TIERS | tested | 9 | 4 | FSCRT_AM_GF_IT1, _ITF |
| AR_MANAGE_AUTOINVOICE_LINE_ORDERING_RULES | tested | 15 | 6 | FSCRT_AM_GF_LO1, _LOF, _LOR |
| AR_MANAGE_REVENUE_SCHEDULING_RULES | tested | 9 | 4 | FSCRT_AM_GF_RS1, _RSF |
| AR_MANAGE_AUTOCASH_RULE_SETS | tested | 9 | 4 | FSCRT_AM_GF_AC1, _ACF |
| AR_MANAGE_AUTOMATCH_RULE_SETS | tested | 9 | 4 | FSCRT_AM_GF_MR1, _MRF |
| AR_MANAGE_APPLICATION_RULE_SETS | tested | 9 | 4 | FSCRT_AM_GF_AR1, _ARF |
| ORA_IEX_MANAGE_COLLECTIONS_STRATEGY_TASKS | tested | 9 | 4 | FSCRT_AM_GF_ST1, _STF |
| **Total** | | **119** | **47** | 23 records (one more try, FSCRT_AM_GF_SC1F, was refused and created nothing) |

Extra waiting time this sitting, not counted per task: sign-in about 3 minutes; read-only survey export of all 66
route-only tasks about 6 minutes (used to sort tasks by ease).

Failed tasks: none. Written (unsafe): none. Screen-only: none yet. The 8 "neither" tasks still need their REST check
(two of them, Alternate Name Mapping Rules and Salesperson Account References, have REST create resources and need a
PREFIX customer or salesperson first).

### What is left for the next sitting
64 open tasks, easiest first in `my_gaps.csv`: lookups and note types (empty exports, rows written in full), Balance
Forward Billing Cycles, Standard Messages, Collections Scoring Data Points, Dunning Configurations, then tasks with
prerequisites (note type mappings, late charge schedules, profile classes, strategies), shared settings to judge for
test-and-restore (profile options, system options, collections preferences), flexfields, country tasks (Brazil, China)
and the 8 "neither" tasks.

### Records created (all new, nothing existing changed)
Statement cycles FSCRT_AM_GF_SC1, SCR, S2R, S3R; revenue contingencies RC1, RCF; aging methods AM1, AMF; interest tiers
IT1, ITF; line ordering rules LO1, LOF, LOR; revenue scheduling rules RS1, RSF; AutoCash rule sets AC1, ACF; AutoMatch
rule sets MR1, MRF (inactive); application rule sets AR1, ARF; collections strategy tasks ST1, STF.
ProcessIds are in each task's CHANGELOG.md and in BATCH_01_RESULT.md / BATCH_02_RESULT.md.

### Helpers
`scripts/` holds the shared helpers (fsmzip.py, inspect_export.py, build_fsm_package.py, compare_fsm_exports.py,
log_summary.py, rest_read.py, tracker_set.py, write_card.py); each skill folder has its own copy of the ones it uses.
Evidence is text (.txt), because the pack's CLAUDE.md allows PNG images only from make_images.py.
