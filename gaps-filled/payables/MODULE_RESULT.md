# Payables - gap fill result (FSM CSV / REST gaps)

Module: Payables (ERP). Initials: AK. Test prefix: FSCRT_AK_GF_. Gaps: 40 tasks (33 route only, 7 neither),
from evidence/Payables/data/scope_tasks.csv (coverage.csv: 6/46 tasks with a skill or guide).

## Cumulative counts (all sittings)

| Status | Sitting 1 | Sitting 2 | Sitting 3 | Total |
| --- | --- | --- | --- | --- |
| tested | 9 | 9 | 7 | 25 |
| written (unsafe to test) | 0 | 1 | 3 | 4 |
| failed (proven cause + next step) | 1 | 0 | 0 | 1 |
| screen-only | 7 | 0 | 0 | 7 |
| left (open) | 23 | 13 | 3 | 3 |
| total gaps | 40 | | | 40 |

Working minutes: sitting 1 = 88, sitting 2 = 123, sitting 3 = 106, total 317. Waiting minutes (Oracle
export/import/REST and sign-in): sitting 1 = 35 + 5 sign-in, sitting 2 = 46 + 1 sign-in, sitting 3 = 34 + 6
sign-in, total 127.

## Sitting 3 - 2026-12-07 (batches 05-06)

Counts this sitting: tested 7, written-unsafe 3, failed 0, screen-only 0, left 3. Sitting limit of 10 reached
(7 tested + 3 written). MODULE_TRACKER.csv matches the cards: tested 25, skipped-unsafe 4, failed 1,
screen-only 7, open 3.

| Task code | Task | Status | Working min | Waiting min |
| --- | --- | --- | --- | --- |
| IBY_MANAGE_PAYMENT_METHOD_DEFAULTING_RULES | Manage Payment Method Defaulting Rules | tested | 12 | 4 |
| AP_MANAGE_REPORTING_ENTITIES | Manage Reporting Entities | tested | 13 | 3 |
| ORA_AP_MANAGE_PAYMENT_PROCESS_REQUEST_TEMPLATE | Create Payment Process Request Templates | tested | 9 | 3 |
| ORA_MANAGE_PAYABLES_QUEUE_DEFINITIONS | Manage User-Defined Rules for Payables | written (unsafe to test) | 7 | 1 |
| ORA_IBY_MANAGE_USER_DEFINED_RULES_FOR_EMP_BANK_ACCT_APPROVALS | Manage User-Defined Rules for Employee Bank Account Approvals | written (unsafe to test) | 5 | 1 |
| IBY_MANAGE_PAYMENT_PROCESS_PROFILES | Manage Payment Process Profiles | tested | 14 | 4 |
| IBY_MANAGE_DISBURSEMENT_SYSTEM_OPTIONS | Manage Disbursement System Options | tested (test-and-restore) | 11 | 5 |
| AP_MANAGE_TAX_REPORTING_AND_WITHHOLDING_TAX_OPTIONS | Manage Tax Reporting and Withholding Tax Options | tested (test-and-restore) | 16 | 7 |
| ORA_MANAGE_INTELLIGENT_DOCUMENT_RECOGNITION_OPTIONS | Manage Intelligent Document Recognition Options | written (unsafe to test) | 9 | 3 |
| ORA_IBY_MANAGE_VIRTUAL_CARD_PROGRAMS | Manage Virtual Card Programs | tested | 10 | 3 |
| **Total** | | | **106** | **34** |

Plus sign-in waiting: 5 minutes (19:51-19:56; the first try timed out without a callback) and under 1
minute for the re-sign at 20:31 (automatic).

### Written (unsafe to test)

- ORA_MANAGE_PAYABLES_QUEUE_DEFINITIONS: one rule set per seeded workflow (key WorkflowCode, no FSCRT_AK_
  name), absent here; creating it switches on user-defined hold rules for every eligible invoice of every BU
  and cannot be removed by import. Safe on a private environment or with the owner's approval.
- ORA_IBY_MANAGE_USER_DEFINED_RULES_FOR_EMP_BANK_ACCT_APPROVALS: same package; uploading it is the opt-in to
  approvals of every employee bank account change (and no more HDL loads of bank accounts); cannot be put
  back. Safe on a private environment, or when the owner has already opted in.
- ORA_MANAGE_INTELLIGENT_DOCUMENT_RECOGNITION_OPTIONS: the global options row is absent and cannot be put
  back once created; the safe way (a new disabled extension row with a PREFIX code) is refused by Oracle in
  3 tries: JBO-27041 "Value <19-digit number> for field ExtensionOptionId exceeds the number of decimal
  places allowed". Safe on a private environment, with the owner's approval, or where the row exists
  (test-and-restore).
- AP_MANAGE_INTEREST_RATES (sitting 2) re-judged: still written (no name column; pack rule 2; cannot be
  removed).

### Failed tasks

None this sitting. Still failed from sitting 1: IBY_MANAGE_PAYMENT_SYSTEMS (cause and next step in its card).

### Findings for Abdullah

- Test-and-restore was used for the two single-row option tasks (disbursement system options; a BU's tax
  reporting options): each change was read back and the old values restored at once (windows of 1-3
  minutes); the final exports equal the first exports (added 0, removed/changed 0).
- A BU with an incomplete payment-term set assignment refuses any real change of its Payables options
  (AP_PMT_TERM_SETUP_INCOMPLETE), although an unchanged round trip passes.
- The IDR option extension import fails for any new code (JBO-27041 on a derived key): looks like an Oracle
  defect worth an SR if IDR extensions are needed.
- Helpers added: scripts/test_restore_rows.py; --prefix-exempt in build_fsm_package.py and
  compare_fsm_exports.py (opt-in; default unchanged); manage-payment-process-profiles/scripts/clone_ppp_rows.py.

### Left for the next sitting (3, easiest first; see my_gaps.csv)

AP_MANAGE_TAX_CODES (withholding tax regime + tax: a new PREFIX regime needs its configuration owner option
row first), AP_MANAGE_WITHHOLDING_GROUPS (needs a withholding tax code), AP_MANAGE_WITHHOLDING_CERTIFICATES
(needs a withholding tax and a supplier site). Plus the next step of IBY_MANAGE_PAYMENT_SYSTEMS (failed,
sitting 1).

### Test records created this sitting (all new; nothing existing edited or deleted)

| Task | Records |
| --- | --- |
| Payment method defaulting rules | FSCRT_AK_GF_PMR1, FSCRT_AK_GF_PMR1F, FSCRT_AK_GF_PMR1R (lowest priorities 3-5; never reached at run time) |
| Reporting entities | FSCRT_AK_GF_RE1, FSCRT_AK_GF_RE1F |
| PPR templates | FSCRT_AK_GF_PPR1, FSCRT_AK_GF_PPR1F |
| Payment process profiles | FSCRT_AK_GF_PPP1, FSCRT_AK_GF_PPP1F (usage: own test payment methods only) |
| Virtual card programs | FSCRT_AK_GF_VC1, FSCRT_AK_GF_VC1F (header only) |
| Disbursement system options / tax reporting options | none (test-and-restore; values back to the originals) |

## Sitting 2 - 2026-11-26 (batches 03-04)

Counts this sitting: tested 9, written-unsafe 1, failed 0, screen-only 0, left 13. Sitting limit of 10 reached
(9 tested + 1 written). MODULE_TRACKER.csv matches the cards: tested 18, skipped-unsafe 1, failed 1,
screen-only 7, open 13.

| Task code | Task | Status | Working min | Waiting min |
| --- | --- | --- | --- | --- |
| IBY_MANAGE_CODE_MAP_GROUPS | Manage Code Map Groups | tested | 10 | 4 |
| AP_MANAGE_PAYABLES_DOCUMENT_SEQUENCES | Manage Payables Document Sequences | tested | 16 | 6 |
| AP_MANAGE_INTEREST_RATES | Manage Interest Rates | written (unsafe to test) | 6 | 1 |
| IBY_MANAGE_TRANSMISSION_CONFIGURATIONS | Manage Transmission Configurations | tested | 11 | 4 |
| IBY_MANAGE_FORMATS | Manage Formats | tested | 13 | 5 |
| AP_MANAGE_DISTRIBUTION_SETS | Manage Distribution Sets | tested | 18 | 7 |
| AP_MANAGE_PAYABLES_DESCRIPTIVE_FLEXFIELDS | Manage Payables Descriptive Flexfields | tested | 15 | 6 |
| IBY_MANAGE_FLEXFIELDS:_DISBURSEMENTS | Manage Disbursement Flexfields | tested | 14 | 5 |
| IBY_MANAGE_FLEXFIELDS:_EXTERNAL_CONNECTIVITY | Manage Payment System Connectivity Flexfields | tested | 9 | 4 |
| AP_MANAGE_PAYABLES_PROFILE_OPTIONS | Manage Payables Profile Options | tested | 11 | 4 |
| **Total** | | | **123** | **46** |

Plus sign-in waiting: about 1 minute (18:47-18:48). No second sign-in was needed (no 401/403; sitting
ended about 35 minutes after sign-in).

### Written (unsafe to test)

- AP_MANAGE_INTEREST_RATES: an interest period has no name or code column, so it cannot carry the FSCRT_AK_
  name the pack requires, and it is a permanent row of the single global interest-rate table used by every
  business unit (records may not be deleted, so it cannot be put back; test-and-restore does not apply,
  because it adds a period instead of changing a value). Safe when the environment owner approves one
  far-future, non-overlapping test period, or on a private environment. SKILL.md written in full (GUESS parts
  labelled).

### Failed tasks

None this sitting. Still failed from sitting 1: IBY_MANAGE_PAYMENT_SYSTEMS (cause and next step in its card).

### Findings for Abdullah

- The FSM flexfield import DEPLOYS the flexfield by itself (REST DeploymentDate = minute of each import, on
  AP_INVOICES, IBY_PAYMENT_METHODS and IBY_BEPINFO). Before this was known, test contexts FSCRT_AK_GF_CTX1,
  _CTX1F (AP_INVOICES), _CTX2, _CTX2F (IBY_PAYMENT_METHODS) and _CTX3 (IBY_BEPINFO) were loaded ENABLED, so
  they may now be selectable as context values on those pages. They were left as they are (the rules forbid
  editing existing records); the environment owner may disable them on the screen. Later test contexts
  (_CTX1R, _CTX2R, _CTX3F) are disabled (EnabledFlag N), and the three flexfield skills now say so.
- Document sequences: only the sequence was loaded, not an assignment (an assignment changes voucher
  numbering for the whole ledger/category).

### Left for the next sitting (13, easiest first; see my_gaps.csv)

ORA_MANAGE_PAYABLES_QUEUE_DEFINITIONS, ORA_IBY_MANAGE_USER_DEFINED_RULES_FOR_EMP_BANK_ACCT_APPROVALS,
IBY_MANAGE_PAYMENT_METHOD_DEFAULTING_RULES, AP_MANAGE_REPORTING_ENTITIES,
ORA_AP_MANAGE_PAYMENT_PROCESS_REQUEST_TEMPLATE, IBY_MANAGE_PAYMENT_PROCESS_PROFILES,
ORA_IBY_MANAGE_VIRTUAL_CARD_PROGRAMS, AP_MANAGE_TAX_CODES, AP_MANAGE_WITHHOLDING_GROUPS,
AP_MANAGE_WITHHOLDING_CERTIFICATES, AP_MANAGE_TAX_REPORTING_AND_WITHHOLDING_TAX_OPTIONS,
ORA_MANAGE_INTELLIGENT_DOCUMENT_RECOGNITION_OPTIONS, IBY_MANAGE_DISBURSEMENT_SYSTEM_OPTIONS.
Plus the next step of IBY_MANAGE_PAYMENT_SYSTEMS (failed, sitting 1). Payment process profiles can now reuse
the tested formats and transmission configurations skills.

### Test records created this sitting (all new; nothing existing edited or deleted)

| Task | Records |
| --- | --- |
| Code map groups | FSCRT_AK_GF_CM1, FSCRT_AK_GF_CM1F (with one field and one value each) |
| Document sequences | FSCRT_AK_GF_DS1, FSCRT_AK_GF_DS1F, FSCRT_AK_GF_DS1R (not assigned) |
| Transmission configurations | FSCRT_AK_GF_TC1, FSCRT_AK_GF_TC1F (FILE_PULL) |
| Formats | FSCRT_AK_GF_FM1, FSCRT_AK_GF_FM1F, FSCRT_AK_GF_FM1R |
| Distribution sets | FSCRT_AK_GF_DSET2 (round trip, 0%), FSCRT_AK_GF_DSET3, FSCRT_AK_GF_DSET1F, FSCRT_AK_GF_DSET1R |
| Payables DFF contexts (AP_INVOICES) | FSCRT_AK_GF_CTX1, FSCRT_AK_GF_CTX1F, FSCRT_AK_GF_CTX1R |
| Disbursement DFF contexts (IBY_PAYMENT_METHODS) | FSCRT_AK_GF_CTX2, FSCRT_AK_GF_CTX2F, FSCRT_AK_GF_CTX2R |
| Connectivity DFF contexts (IBY_BEPINFO) | FSCRT_AK_GF_CTX3, FSCRT_AK_GF_CTX3F |
| Profile options | FSCRT_AK_GF_PO1, FSCRT_AK_GF_PO1F (SITE value Y) |

### Notes for the next sitting

- New helper: scripts/dff_parent_from_rest.py (flexfield parent row from REST descriptiveFlexfields).
- The Payables ModuleId is read live from REST genericLookups (any AP lookup type).
- Evidence stays text (.txt), as in sitting 1.

## Sitting 1 - 2026-11-25 (batches 01-02)

Counts this sitting: tested 9, written-unsafe 0, failed 1, screen-only 7 (checks; not counted toward the
limit), left 23. Sitting limit of 10 reached.

| Task code | Task | Status | Working min | Waiting min |
| --- | --- | --- | --- | --- |
| AP_MANAGE_INVOICE_HOLDS_AND_RELEASES | Manage Invoice Holds and Releases | tested | 9 | 3 |
| AP_MANAGE_INVOICE_TOLERANCES | Manage Invoice Tolerances | tested | 7 | 3 |
| AP_MANAGE_AGING_PERIODS | Manage Aging Periods | tested | 7 | 3 |
| AP_MANAGE_PAYABLES_LOOKUPS | Manage Payables Lookups | tested | 12 | 5 |
| IBY_MANAGE_LOOKUPS:_DISBURSEMENTS | Manage Disbursement Lookups | tested | 11 | 4 |
| IBY_MANAGE_PAYMENT_CODES | Manage Payment Codes | tested | 8 | 3 |
| IBY_MANAGE_LOOKUPS:_EXTERNAL_CONNECTIVITY | Manage Payment System Connectivity Lookups | tested | 7 | 3 |
| AP_MANAGE_TAX_REGIONS | Manage Tax Regions | tested | 8 | 3 |
| IBY_MANAGE_PAYMENT_METHODS | Manage Payment Methods | tested | 9 | 3 |
| IBY_MANAGE_PAYMENT_SYSTEMS | Manage Payment Systems | failed | 10 | 5 |
| **Total** | | | **88** | **35** |

Plus sign-in waiting: 5 minutes (21:12-21:17), and a second sign-in started at 22:00 that was not needed
(stopped at the end). Screen-only checks: about 4 working minutes.

### Failed tasks

- IBY_MANAGE_PAYMENT_SYSTEMS: create refused with FND_CMN_CMPLT_FLDS "You must complete the required
  fields" in 3 tries and in an exact round trip of a working screen-created payment system (ProcessId
  100004743428187), so the exported columns are not enough to create a payment system. Nothing was created
  (export compare: added 0). Next step: try a 10-character Suffix (FSCRT_AK_2); then read the task's CSV
  template export (read only) for mandatory attributes (e.g. Securityscheme, Activestatus, Supportedop);
  then retry. See manage-payment-systems/STATUS.md.

### Screen-only (7)

IBY_MANAGE_SYSTEM_SECURITY_OPTIONS, IBY_INTEGRATE_EXTERNAL_PAYMENT_SYSTEMS, IBY_MANAGE_BI_PUBLISHER_TEMPLATES,
IBY_VIEW_VALIDATIONS, AP_DEFINE_AUTOMATED_INVOICE_PROCESSING_CONFIGURATION, ORA_MANAGE_PAYABLES_WORKFLOW_RULES,
IBY_GRANT_PAYMENT_FUNCTION_ACCESS: live task flags CSV N / export-import N, FSCR export refuses them, no REST
resource (Oracle's Financials REST endpoint list; probes 404). Reasons in screen-only.csv.

### Left for the next sitting (23, easiest first; see my_gaps.csv)

IBY_MANAGE_CODE_MAP_GROUPS, AP_MANAGE_PAYABLES_DOCUMENT_SEQUENCES, AP_MANAGE_INTEREST_RATES,
IBY_MANAGE_TRANSMISSION_CONFIGURATIONS, IBY_MANAGE_FORMATS, AP_MANAGE_DISTRIBUTION_SETS,
AP_MANAGE_PAYABLES_DESCRIPTIVE_FLEXFIELDS, IBY_MANAGE_FLEXFIELDS:_DISBURSEMENTS,
IBY_MANAGE_FLEXFIELDS:_EXTERNAL_CONNECTIVITY, AP_MANAGE_PAYABLES_PROFILE_OPTIONS,
ORA_MANAGE_PAYABLES_QUEUE_DEFINITIONS, ORA_IBY_MANAGE_USER_DEFINED_RULES_FOR_EMP_BANK_ACCT_APPROVALS,
IBY_MANAGE_PAYMENT_METHOD_DEFAULTING_RULES, AP_MANAGE_REPORTING_ENTITIES,
ORA_AP_MANAGE_PAYMENT_PROCESS_REQUEST_TEMPLATE, IBY_MANAGE_PAYMENT_PROCESS_PROFILES,
ORA_IBY_MANAGE_VIRTUAL_CARD_PROGRAMS, AP_MANAGE_TAX_CODES, AP_MANAGE_WITHHOLDING_GROUPS,
AP_MANAGE_WITHHOLDING_CERTIFICATES, AP_MANAGE_TAX_REPORTING_AND_WITHHOLDING_TAX_OPTIONS,
ORA_MANAGE_INTELLIGENT_DOCUMENT_RECOGNITION_OPTIONS, IBY_MANAGE_DISBURSEMENT_SYSTEM_OPTIONS.
Plus the next step of IBY_MANAGE_PAYMENT_SYSTEMS.

### Test records created (all new; nothing existing edited or deleted)

| Task | Records |
| --- | --- |
| Invoice holds | FSCRT_AK_GF_HLD1, FSCRT_AK_GF_HLD1F, FSCRT_AK_GF_HLD1R (each also adds a HOLD CODE lookup code, done by Oracle) |
| Invoice tolerances | FSCRT_AK_GF_TOL1, FSCRT_AK_GF_TOL1F, FSCRT_AK_GF_TOL1R |
| Aging periods | FSCRT_AK_GF_AGE1, FSCRT_AK_GF_AGE1F (3 lines each) |
| Payables lookups (PAY GROUP) | FSCRT_AK_GF_PG1, FSCRT_AK_GF_PG1F |
| Disbursement lookups (IBY_BANK_CHARGE_BEARER) | FSCRT_AK_GF_BCB1, FSCRT_AK_GF_BCB1F, FSCRT_AK_GF_BCB1R |
| Payment codes (PAYMENT_REASON) | FSCRT_AK_GF_PR1, FSCRT_AK_GF_PR1F |
| Connectivity lookups (IBY_SEC_CRED_TYPES) | FSCRT_AK_GF_SCT1, FSCRT_AK_GF_SCT1F |
| Income tax regions | FSCRT_AK_1, FSCRT_AK_F (10-character limit; long names start with FSCRT_AK_GF_) |
| Payment methods | FSCRT_AK_GF_PM1, FSCRT_AK_GF_PM1F (6 usage rules each) |

### Notes for the next sitting

- Helpers: gaps-filled/payables/scripts (gf_export, gf_import, inspect_export, build_fsm_package with
  @SUBMITTER, compare_fsm_exports, rest_read with --child, make_evidence, build_tracker).
- Evidence is text (.txt) because the pack's CLAUDE.md allows PNGs only through make_images.py (max 4).
- WORK folder (outside the pack, not in git): ../gwpayables (exports hold user names; never upload it).
