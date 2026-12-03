# Receivables gap fill: module result

Module: Receivables (ERP). Initials: AM. Prefix: FSCRT_AM_GF_. Route used: FSCR task-level FSM CSV import
(`shared/setup-import/task-level-import`), read back by task-level export (`shared/setup-export/task-level-export`).

## Cumulative counts (all sittings)

| Status | Count |
|---|---:|
| tested | 28 |
| written (unsafe to test) | 0 |
| failed | 2 |
| screen-only | 0 |
| left (open) | 44 |
| **Total missing tasks** | **74** |

## Sitting 3 (03/12/2026, batches 05 and 06)

Counts this sitting: tested 8, written-unsafe 0, failed 2, screen-only 0. Left for the next sitting: 44.

| Task | Status | Working min | Waiting min | Test records |
|---|---|---:|---:|---|
| AR_MANAGE_BALANCE_FORWARD_BILLING_CYCLES | tested | 12 | 4 | FSCRT_AM_GF_BF1, _BFF |
| ORA_IEX_MANAGE_COLLECTIONS_SCORING | tested | 15 | 4 | FSCRT_AM_GF_CS1, _CSF |
| AR_MANAGE_RECEIVABLES_LOOKUPS | tested | 21 | 8 | FSCRT_AM_GF_RL1, _RLF, _RLR (read back by REST) |
| IEX_MANAGE_COLLECTORS | failed | 19 | 12 | none created (3 tries refused) |
| IEX_MANAGE_COLLECTIONS_LOOKUPS | failed | 11 | 4 | none created (1 try refused) |
| AR_MANAGE_STANDARD_MESSAGES | tested | 11 | 4 | FSCRT_AM_GF_MS1, _MSF |
| AR_MANAGE_LATE_CHARGE_SCHEDULES | tested | 13 | 4 | FSCRT_AM_GF_LC1, _LCF |
| ORA_AR_MANAGE_CREDIT_CASE_FOLDER_TEMPLATES | tested | 11 | 4 | FSCRT_AM_GF_CF1, _CFF |
| ORA_AR_MANAGE_CREDIT_SCORING_MODELS | tested | 12 | 4 | FSCRT_AM_GF_SM1, _SMF |
| AR_MANAGE_RECEIVABLES_DISTRIBUTION_SETS | tested | 17 | 8 | FSCRT_AM_GF_DS1, _DSR |
| **Total** | | **142** | **56** | 18 records |

Extra waiting time this sitting, not counted per task: sign-in about 3 minutes.
Failed tasks:
- Collectors: every import was refused with EMP_GROUP_REQUIRED ("You must enter an employee name"); the CSV has no
  employee-name column and PersonNumber is not used. Next: a Collections REST resource or the screen.
- Collections Lookups: a new lookup type needs a ModuleId, and no Advanced Collections lookup type is visible by REST
  to read it from. Next: find the module ID from a REST resource that lists modules.
Written (unsafe): none. Screen-only: none yet.
Totals over all three sittings: working 366 minutes, waiting 145 minutes per task (plus sign-ins and the first
sitting's survey export).

### What is left for the next sitting
44 open tasks in `my_gaps.csv`: Collections Task Standard Lookups (same ModuleId problem as Collections Lookups);
Receivables and Collections Note Types and their mappings (empty exports of standard lookups; a new code needs its
parent type in the ZIP); Scoring and Strategy Assignments; Collections Task Template; Receivables Activities; Lockbox;
Paying Relationship Assignments; Reversal Reasons; Approval Limits; Revenue Contingency Assignment Rules; Funds
Capture Process Profiles; Internal Payees; PUID sequences; Document Sequences; shared settings to judge for
test-and-restore (Revenue Policies, Collections Methods and Preferences, Bill Management System Options, profile
options); flexfields; country tasks (Brazil, China); and the 8 "neither" tasks (REST checks).

### Records created this sitting (all new, nothing existing changed)
Billing cycles FSCRT_AM_GF_BF1, BFF; scores CS1, CSF (disabled); Receivables lookup types RL1, RLF, RLR (code C1
each); standard messages MS1, MSF; late charge schedules LC1, LCF; case folder templates CF1, CFF (disabled);
scoring models SM1, SMF (disabled); distribution sets DS1, DSR (inactive). Refused tries created nothing.
ProcessIds are in each CHANGELOG.md and in BATCH_05_RESULT.md / BATCH_06_RESULT.md.

### Changes to helpers this sitting
`rest_read.py` hides the server address before cutting the error text (all copies); the card tool refuses evidence
with e-mail addresses (collector rows are shown as column names only).

## Sitting 2 (02/12/2026, batches 03 and 04)

Counts this sitting: tested 10, written-unsafe 0, failed 0, screen-only 0. Left for the next sitting: 54.

| Task | Status | Working min | Waiting min | Test records |
|---|---|---:|---:|---|
| AR_MANAGE_STANDARD_MEMO_LINES | tested | 10 | 4 | FSCRT_AM_GF_ML1, _MLF |
| ORA_IEX_MANAGE_COLLECTIONS_SCORING_DATA_POINTS | tested | 10 | 4 | FSCRT_AM_GF_DP1, _DPF |
| IBY_MANAGE_LOOKUPS:_FUNDS_CAPTURE | tested | 10 | 6 | FSCRT_AM_GF_FL2, _FLF (FL1 refused, nothing created) |
| IEX_MANAGE_DUNNING_CONFIGURATIONS | tested | 10 | 4 | FSCRT_AM_GF_DN1, _DNF |
| AR_MANAGE_RECEIVABLES_CUSTOMER_PROFILE_CLASSES | tested | 10 | 4 | FSCRT_AM_GF_PC1, _PCF |
| IBY_MANAGE_ACCEPTED_CREDIT_CARD_BRANDS | tested | 11 | 4 | FSCRT_AM_GF_CB1, _CBF |
| AR_MANAGE_RECEIPT_APPLICATION_EXCEPTION_RULES | tested | 11 | 4 | FSCRT_AM_GF_EX1, _EXF |
| AR_MANAGE_TRANSMISSION_FORMATS_FOR_LOCKBOX | tested | 11 | 4 | FSCRT_AM_GF_TF1, _TFF |
| IBY_MANAGE_FUNDS_CAPTURE_PAYMENT_METHODS | tested | 11 | 4 | FSCRT_AM_GF_PM1, _PMF |
| ORA_IEX_MANAGE_COLLECTIONS_STRATEGIES | tested | 11 | 4 | FSCRT_AM_GF_SG1, _SGF |
| **Total** | | **105** | **42** | 20 records (one more try, FSCRT_AM_GF_FL1, was refused and created nothing) |

Extra waiting time this sitting, not counted per task: sign-in about 4 minutes.
Failed tasks: none. Written (unsafe): none. Screen-only: none yet.
Totals over both sittings: working 224 minutes, waiting 89 minutes per task (plus sign-ins and the first sitting's
6-minute survey export).

### What is left for the next sitting
54 open tasks in `my_gaps.csv`: Balance Forward Billing Cycles; lookups and note types with empty exports (Receivables
Lookups, Collections Lookups, Collections Task Standard Lookups, Receivables/Collections Note Types and their
mappings: rows written in full, following the funds-capture lookup skill's ChangeSinceLastRefresh finding); Standard
Messages; Collections Scoring, Scoring and Strategy Assignments, Task Template; Collectors; Credit Case Folder
Templates and Credit Scoring Models; Late Charge Schedules, Distribution Sets, Receivables Activities, Lockbox,
Paying Relationship Assignments, Reversal Reasons, Approval Limits, Revenue Contingency Assignment Rules, Funds
Capture Process Profiles, Internal Payees, PUID sequences, Document Sequences; shared settings to judge for
test-and-restore (Revenue Policies, Collections Methods and Preferences, Bill Management System Options, profile
options); flexfields; country tasks (Brazil, China); and the 8 "neither" tasks (REST checks).

### Records created this sitting (all new, nothing existing changed)
Memo lines FSCRT_AM_GF_ML1, MLF; scoring data points DP1, DPF; funds capture lookup codes FL2, FLF; dunning
configurations DN1, DNF (disabled); profile classes PC1, PCF; credit card brands CB1, CBF (not accepted); exception
rules EX1, EXF (inactive); transmission formats TF1, TFF; payment methods PM1, PMF; strategies SG1, SGF (disabled).
ProcessIds are in each CHANGELOG.md and in BATCH_03_RESULT.md / BATCH_04_RESULT.md.

### Changes to helpers this sitting
`rest_read.py` now hides the whole server address in error text (all copies); new `copy_record_rows.py`; live tests
take a fresh before-export per task.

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
