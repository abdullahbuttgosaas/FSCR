# Receivables gap fill: module result

Module: Receivables (ERP). Initials: AM (sittings 1-3), AB (sittings 4-7). Prefix: FSCRT_AM_GF_ (AM), GAPFILL_AB_ (AB). Route used: FSCR task-level FSM CSV import
(`shared/setup-import/task-level-import`), read back by task-level export (`shared/setup-export/task-level-export`).

## Cumulative counts after sitting 7 (by STATUS.md cards, 2026-12-07)

| Status | Count |
|---|---:|
| tested | 54 |
| written (unsafe or blocked, not tested) | 11 |
| failed | 7 |
| screen-only | 2 |
| left (open) | 0 |
| **Total missing tasks** | **74** |

## Sitting 7 (07/12/2026, batches 14, 15 and 16, AB, prefix GAPFILL_AB_)

Counts this sitting: tested 4, written 6, failed 3, screen-only 2. Left: 0 (module finished).
Run unattended overnight (the owner asleep); no question was asked.

| Task | Status | Working min | Waiting min | Test records |
|---|---|---:|---:|---|
| AR_CREATE_CUSTOMER | tested (REST) | 14 | 6 | GAPFILL_AB_AR14_CUST1 (party 133379), _CUST2F (133380) |
| AR_MANAGE_CUSTOMERS | tested (REST) | 12 | 5 | Comments on _CUST1 and _CUST2F |
| AR_MANAGE_REVENUE_POLICIES | written (unsafe to test) | 6 | 3 | none |
| AR_MANAGE_SALESPERSON_ACCOUNT_REFERENCES | written (unsafe to test) | 6 | 3 | none |
| AR_MANAGE_RECEIVABLES_SPECIALIST_ASSIGNMENT_RULES | screen-only | 3 | 3 | none |
| HZ_IMPORT_PARTNERS | written (file reference step open) | 8 | 4 | none |
| ORA_ARB_SETUP_BILL_MANAGEMENT_REGISTRATION | written (unsafe to test) | 6 | 3 | none |
| ORA_MANAGE_USER_DEFINED_RULES_FOR_RECEIVABLES | screen-only | 3 | 3 | none |
| JA_CN_MANAGE_GOLDEN_TAX_SYSTEM_OPTIONS | failed (export gives no CSV) | 7 | 6 | none |
| JA_CN_MANAGE_GOLDEN_TAX_TRANSFER_RULES | failed (export gives no CSV) | 7 | 6 | none |
| ORA_JL_MANAGE_BANK_COLLECTION_DOCUMENT_UPDATE_CODES_FOR_BRAZIL | tested | 15 | 10 | bank GAPFILL_AB_AR16_BRBK1; codes 91, 95 |
| ORA_JL_MANAGE_LOCAL_HOLIDAYS_FOR_BRAZIL | tested | 13 | 10 | SP/SAO PAULO, RJ/RIO DE JANEIRO |
| ORA_JL_MANAGE_BANK_INSTRUCTIONS_FOR_BRAZIL | failed (3 tries) | 20 | 15 | none created |
| ORA_JL_MANAGE_GLOBAL_RECEIPT_MEHOTDS_FOR_BRAZIL | written (needs Brazilian receipt method) | 7 | 4 | none |
| ORA_JL_MANAGE_COLLECTIONS_REMITTANCE_BATCH_TEMPLATES_FOR_BRAZIL | written (needs Brazilian receipt method) | 7 | 4 | none |
| **Total** | | **134** | **85** | |

Totals over all seven sittings: working 857 minutes, waiting 445 minutes per task (plus sign-ins and the first sitting's survey export).
Main findings: customers have no FSM CSV; REST `crmRestApi accounts` makes and changes the party and address, but customer accounts and sites have no REST (404). The test environment had no Brazilian bank: one own test bank was made by REST `cashBanks` (HTTP 201) for the Brazil bank tasks. China Golden Tax exports end with errors and no CSV (likely the localization is not set up). Bank Instructions failed 3 times (JBO-27020, then JBO-26041 twice); nothing created.
Fresh tests: 4 F tests passed (create customer, manage customers, update codes, local holidays); manage customers had one wrong sentence, fixed and re-tested R: passed. The update codes F lost the import status poll to a connection timeout; the read-back proved the row and the skill now covers that case. ProcessIds: each card's CHANGELOG.md and BATCH_14/15/16_RESULT.md.

### What is left
Nothing open. To re-open later: failed Golden Tax (set up China localization first), Bank Instructions for Brazil (export one page-made instruction first), Funds Capture Process Profiles and Approval Limits (sitting 6). Written tasks need either the owner's approval (unsafe) or a missing chain (Brazilian receipt method; uploaded file id for Import Partners).

## Cumulative counts after sitting 6 (by STATUS.md cards, 2026-12-07)

| Status | Count |
|---|---:|
| tested | 50 |
| written (unsafe to test) | 5 |
| failed | 4 |
| screen-only | 0 |
| left (open) | 15 |
| **Total missing tasks** | **74** |

## Sitting 6 (07/12/2026, batches 11, 12 and 13, AB, prefix GAPFILL_AB_)

Counts this sitting: tested 6, written-unsafe 4, failed 2, screen-only 0. Left for the next sitting: 15.

| Task | Status | Working min | Waiting min | Test records |
|---|---|---:|---:|---|
| ORA_AR_MANAGE_RECEIVABLES_DOCUMENT_SEQUENCES | tested | 18 | 10 | GAPFILL_AB_AR11_DS1, _DS2F, _DS3R (no assignment) |
| IBY_MANAGE_INTERNAL_PAYEES | tested | 18 | 12 | GAPFILL_AB_AR11_IP2, _IP3F, _IP4R (inactive); IP1 refused |
| IBY_MANAGE_FUNDS_CAPTURE_PROCESS_PROFILES | failed (3 tries) | 24 | 14 | none created |
| AR_MANAGE_LOCKBOX | tested | 20 | 12 | GAPFILL_AB_AR11_LB2, _LB3F (inactive); LB1 refused |
| AR_MANAGE_APPROVAL_LIMITS | failed (2 tries) | 14 | 6 | none created |
| AR_MANAGE_CUSTOMER_PAYING_RELATIONSHIP_ASSIGNMENTS | written (unsafe to test) | 6 | 2 | none |
| AR_MANAGE_RECEIVABLES_PROFILE_OPTIONS | tested | 10 | 8 | options GAPFILL_AB_AR12_PO1, _PO4F, _PO7R (no value) |
| IBY_MANAGE_PROFILES:_FUNDS_CAPTURE | tested | 10 | 8 | options GAPFILL_AB_AR12_PO2, _PO5F (no value) |
| IEX_MANAGE_COLLECTIONS_TASK_DEFAULT_PROFILE_OPTION | tested | 10 | 8 | options GAPFILL_AB_AR13_PO3, _PO6F (no value) |
| ORA_IEX_MANAGE_COLLECTIONS_METHODS | written (unsafe to test) | 5 | 2 | none |
| IEX_MANAGE_COLLECTIONS_PREFERENCES | written (unsafe to test) | 5 | 2 | none |
| ORA_ARB_SETUP_BILL_MANAGEMENT_SYSTEM_OPTIONS | written (unsafe to test) | 5 | 2 | none |
| **Total** | | **145** | **86** | |

Extra waiting time, not counted per task: sign-in about 19 minutes (04:45 - 05:04; the browser page needed the person, two timeouts).
Totals over all six sittings: working 723 minutes, waiting 360 minutes per task (plus sign-ins and the first sitting's survey export).
Failed (new): Funds Capture Process Profiles (payment system account, then `IBY_FCPP_TRANS_INCOMPLETE` twice: transmission configurations for all required transaction types; next: export one screen-made user EFT profile); Approval Limits (`JBO-26041` twice, no detail in the log; one try left after a screen-made limit is exported). Written (unsafe): Paying Relationship Assignments, Collections Methods, Collections Preferences, Bill Management System Options (shared global settings with no own-record key; no delete by CSV).
Fresh tests: 6 F tests passed first try; 3 had a wrong or missing sentence (document sequences, internal payees, Receivables profile options), fixed and re-tested R: all passed. ProcessIds: each card's CHANGELOG.md and BATCH_11/12/13_RESULT.md.

### What is left for the next sitting (15 open)
Revenue Policies (AR system options: shared, judge as unsafe). Catalog CSV N (7): Create Customer, Manage Customers, Specialist Assignment Rules, Salesperson Account References, Import Partners, Bill Management Registration, User-Defined Rules: read-only export + REST check each before any screen-only decision. Country tasks: Brazil (5), China Golden Tax (2).
Failed cards to re-open later: Funds Capture Process Profiles and Approval Limits (next steps in their SKILL.md).

### Lessons learned this sitting
- New profile option definitions (no value) load for any application with `scripts/profile_option_rows.py`; the module id decides which task lists them (Receivables: from a seeded option; Payments `IBY_PAYMENT_METHODS`, Collections `IEX_BANKRUPTCIES_FLEX` by REST `descriptiveFlexfields`).
- Payments: an internal payee needs `Ecappid`; a user funds capture profile needs a payment system account (`Key1` + `Suffix`) and transmission configurations.
- A dropped import connection is recovered with FSCR's `get_setup_task_csv_import_result.py --output <file>`; that file is plain text with the environment name and submitter at the top: never print it whole.
- The browser sign-in may need the person; start it early (token about 1 hour) with a long `--callback-timeout`.

## Sitting 5 (07/12/2026, batches 09 and 10, AB, prefix GAPFILL_AB_)

Counts this sitting: tested 7, written-unsafe 1, failed 0, screen-only 0. Left for the next sitting: 27.

| Task | Status | Working min | Waiting min | Test records |
|---|---|---:|---:|---|
| IBY_MANAGE_FLEXFIELDS:_FUNDS_CAPTURE | tested | 14 | 7 | contexts GAPFILL_AB_AR9_FCX1, _FCX2F on IBY_PAYMENT_METHODS (disabled) |
| AR_MANAGE_RECEIVABLES_ACTIVITIES | tested | 14 | 8 | GAPFILL_AB_AR9_RA1, _RA2F (inactive, non-accounting ADJUST) |
| ORA_IEX_MANAGE_COLLECTIONS_SCORING_AND_STRATEGIES_ASSIGNMENTS | tested | 19 | 16 | GAPFILL_AB_AR9_SA3, _SA4F (disabled); SA1, SA2 refused |
| ORA_AR_MANAGE_RECEIVABLES_REVERSAL_REASON_TO_CATEGORY_MAPPING | tested | 15 | 8 | GAPFILL_AB_AR9_RR1, _RR2F (disabled) |
| IEX_MANAGE_COLLECTIONS_TASK_STANDARD_LOOKUPS | tested | 22 | 14 | types GAPFILL_AB_AR10_TL2, _TL3, _TL4F, _TL5R (code C1 disabled) |
| ORA_IEX_MANAGE_COLLECTIONS_TASK_TEMPLATE | tested (header only) | 24 | 16 | templates GAPFILL_AB_AR10_TT2, _TT3, _TT5F (inactive) |
| AR_MANAGE_REVENUE_CONTINGENCY_ASSIGNMENT_RULES | tested | 16 | 12 | rule sets GAPFILL_AB_AR10_QG1, _QG2F + disabled rules Q1, Q2F |
| ORA_ZCA_MANAGE_PUID_SEQ | written (unsafe to test) | 9 | 3 | none |
| **Total** | | **133** | **84** | |

Extra waiting time, not counted per task: two sign-ins (about 1 minute each).
Totals over all five sittings: working 578 minutes, waiting 274 minutes per task (plus sign-ins and the first sitting's survey export).
Failed tasks: none new (Collectors and Collections Lookups from sitting 3 stay failed with their causes below; this sitting found a likely fix for Collections Lookups, see lessons). Written (unsafe): PUID sequences (one row sets the public ID format of every new record of a shared object; no old value in the export, no delete by CSV; safe only on an owned environment with written approval). Screen-only: none.
Every fresh test passed first try (one wrong sentence fixed in the lookups skill, re-test R passed). ProcessIds: each card's CHANGELOG.md and BATCH_09_RESULT.md / BATCH_10_RESULT.md.

### What is left for the next sitting (27 open)
Next easiest: Document Sequences (`ORA_AR_MANAGE_RECEIVABLES_DOCUMENT_SEQUENCES`, empty export, written in full), Lockbox (needs a receipt source and bank account), Funds Capture Process Profiles, Internal Payees, Approval Limits (needs a user), Paying Relationship Assignments. Shared settings to judge for test-and-restore: Revenue Policies, Collections Methods, Collections Preferences, Bill Management System Options, Receivables / Funds Capture profile options, Collections Task Default Profile Option. Country tasks: Brazil (5), China Golden Tax (2). "Neither" tasks (7): read-only export + REST check each before any screen-only decision.
Failed cards to re-open by their owner (not changed here): Manage Collections Lookups: use the module id of `IEX_BANKRUPTCIES_FLEX` read by REST `descriptiveFlexfields` (see `collections-task-standard-lookups`).

### Lessons learned this sitting
- New Collections strategy assignments need `Name` (business unit) and `Name1` (profile class) although the seeded rows leave them empty; Oracle names each missing one (`FND_CMN_REQ_ATTRIB_API_SERV3`).
- Collections module id: REST `descriptiveFlexfields` (application 695) shows module ids; `IEX_BANKRUPTCIES_FLEX` carries the application-level kind. Generic lookup task exports never list new types: REST `standardLookups` is the read-back.
- Task templates: header needs `ConflictId 0`; task rows (`ORA_ACTIVITY.csv`) are dropped silently. The import log counts only the top object: always compare child files.
- Non-accounting ADJUST activities need no GL account. Reversal reason mappings accept any code (no lookup check): check values yourself.
- Never print an export ZIP name (it starts with the environment name): print a count.
- Funds capture flexfields share their export with the Payables disbursement/connectivity flexfield tasks.

### Records created this sitting (all new, nothing existing changed)
Flexfield contexts GAPFILL_AB_AR9_FCX1, FCX2F (+ segments FSG1, FSG2F; disabled); activities GAPFILL_AB_AR9_RA1, RA2F (inactive); strategy assignments GAPFILL_AB_AR9_SA3, SA4F (disabled); reversal mappings GAPFILL_AB_AR9_RR1, RR2F (disabled); lookup types GAPFILL_AB_AR10_TL2, TL3, TL4F, TL5R (code C1 disabled); task templates GAPFILL_AB_AR10_TT2, TT3, TT5F (inactive, no tasks); rule sets GAPFILL_AB_AR10_QG1, QG2F with disabled rules Q1, Q2F. Refused tries created nothing (SA1, SA2, TL1, TT1, REST task POST).

## Cumulative counts after sitting 4 (by STATUS.md cards, 2026-12-07)

| Status | Count |
|---|---:|
| tested | 37 |
| written (unsafe to test) | 0 |
| failed | 2 |
| screen-only | 0 |
| left (open) | 35 |
| **Total missing tasks** | **74** |

(The older table below, "Cumulative counts (all sittings)", is the state after sitting 3; it said 28 tested because AB's Alternate Name Mapping Rules card, tested 2026-11-16, was shown as open in the tracker. The tracker row is corrected now.)

## Sitting 4 (07/12/2026, batches 07 and 08, AB, prefix GAPFILL_AB_)

Counts this sitting: tested 8, written-unsafe 0, failed 0, screen-only 0. Left for the next sitting: 35.

| Task | Status | Working min | Waiting min | Test records |
|---|---|---:|---:|---|
| AR_MANAGE_RECEIVABLES_NOTE_TYPE | tested | 9 | 4 | GAPFILL_AB_AR7_NT1, _NT2F |
| IEX_MANAGE_COLLECTIONS_NOTE_TYPE | tested | 7 | 4 | GAPFILL_AB_AR7_CNT1, _CNT2F |
| AR_MANAGE_RECEIVABLES_NOTE_TYPE_MAPPING | tested | 15 | 5 | objects GAPFILL_AB_AR7_OB1, _OB2F + mappings |
| IEX_MANAGE_COLLECTIONS_NOTE_TYPE_MAPPING | tested | 8 | 5 | objects GAPFILL_AB_AR7_COB1, _COB2F + mappings |
| AR_MANAGE_RECEIVABLES_NOTE_DESCRIPTIVE_FLEXFIELDS | tested | 8 | 4 | contexts GAPFILL_AB_AR8_NCX1, _NCX2F |
| IEX_MANAGE_COLLECTIONS_NOTE_DESCRIPTIVE_FLEXFIELDS | tested | 7 | 12 | contexts GAPFILL_AB_AR8_CNCX1, _CNCX2F |
| AR_MANAGE_RECEIVABLES_DESCRIPTIVE_FLEXFIELDS | tested | 17 | 7 | contexts GAPFILL_AB_AR8_CX1, _CX3R (F try refused, nothing created) |
| ORA_IEX_MANAGE_COLLECTIONS_DESCRIPTIVE_FLEXFIELDS | tested | 8 | 4 | contexts GAPFILL_AB_AR8_CCX1, _CCX2F |
| **Total** | | **79** | **45** | 16 record sets |

Extra waiting time, not counted per task: two sign-ins (about 1 and 10 minutes).
Totals over all four sittings: working 445 minutes, waiting 190 minutes per task (plus sign-ins and the first sitting's survey export).
Failed tasks: none new (Collectors and Collections Lookups from sitting 3 stay failed with their causes below). Written (unsafe): none. Screen-only: none yet.
Every fresh test passed (7 on the first try; the Receivables flexfield passed on its one re-test after a wrong sentence about columns was fixed). ProcessIds: each skill's CHANGELOG.md and BATCH_07_RESULT.md / BATCH_08_RESULT.md.

### What is left for the next sitting (35 open)
Easy next (new own records, known CSV routes): Collections Task Standard Lookups (check the ModuleId problem first), Collections Task Template, Collections Scoring and Strategy Assignments, Funds Capture Flexfields (same flexfield recipe as this sitting), Receivables Activities, Lockbox, Reversal Reason to Category Mappings, Approval Limits, Revenue Contingency Assignment Rules, Funds Capture Process Profiles, Internal Payees, PUID sequences, Document Sequences, Paying Relationship Assignments. Shared settings to judge for test-and-restore: Revenue Policies, Collections Methods and Preferences, Bill Management System Options, Receivables / Funds Capture profile options, Collections Task Default Profile Option. Country tasks: Brazil (6), China Golden Tax (2). The 8 "neither" tasks need a read-only export and REST check each before any screen-only decision.

### Lessons learned this sitting
- Note types of Receivables and Collections = new codes in the shared standard lookup type `ZMM_NOTE_TYPE` (same recipe as Revenue Management and Project note types; type row unchanged in the ZIP).
- Note type mappings: load a NEW own object row (`ORA_OBJECT_LOOKUP`, ModuleId read from the export) together with the mapping; never map onto an existing object.
- Flexfield tasks: new DISABLED context + one segment, parent row unchanged (from the export, or by REST in Case A); no deployment. Module-scoped tasks (AR, IEX) start empty (Case A); read the day for the Case A check from the new row (server date can be a day behind).
- `FND-2637`: not every ATTRIBUTE column is registered (ATTRIBUTE11 on `AR_STATEMENT_CYCLES` is not); `read_import_log.py` hides the message, read the FND code from the process log.
- Network drops (`WinError 10060`) after the ProcessId: the import still runs; fetch the log with `get_setup_task_csv_import_result.py`, never import again.
- A sign-in can expire well before an hour when the cached one was old: an export then waits for a browser sign-in and makes no ZIP.

### Records created this sitting (all new, nothing existing changed)
Note type codes GAPFILL_AB_AR7_NT1, NT2F, CNT1, CNT2F (ZMM_NOTE_TYPE, enabled); objects GAPFILL_AB_AR7_OB1, OB2F, COB1, COB2F with one note type mapping each; disabled flexfield contexts with one segment each: GAPFILL_AB_AR8_NCX1, NCX2F, CNCX1, CNCX2F (ZMM_NOTE_DFF), CX1, CX3R (AR_STATEMENT_CYCLES), CCX1, CCX2F (IEX_PROMISE_DETAILS). One refused try (CX2F/SG2F on ATTRIBUTE11) created nothing.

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
