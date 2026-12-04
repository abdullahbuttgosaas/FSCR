# Project Financial Management: module result

Owner: Ahsan Ahmed (AA). First part (sittings 1 to 3) filled by AB (Abdullah Butt) on 2026-12-01 as a handover; sittings 4 to 6 by the owner with the people prompt.

## Sitting 10 (AB, 2026-12-05, batch 23)

**3 tested, 0 written, 4 failed, 0 screen-only; 3 of the planned 10 not started** (sign-in window; see `BATCH_23_RESULT.md`). Tested: Requirement Statuses (lookup `PJT_REQMT_STATUS`, F and R PASS), Resource Management Implementation Options and Program Options (test-and-restore, F PASS). Failed with proven cause: the 3 Configure Project Accounting Business Function tasks and Project Numbering (own business units are refused: no valid legal entity / not a project unit). New helpers `scripts/run_lookup_std.sh`, `scripts/run_tr_csv.sh`, generators `scripts/gen/gen_lookup_skill_s10.py`, `gen_s10_tr_skills.py` (+ `tr_skill_template.md`), `gen_s10_failed.py`. Working about 55 minutes, waiting about 40. Test records: `GAPFILL_AB_PF23_RS1`, `RS2F`, `RS3R`; option values restored.

### Cumulative counts (all sittings)
| Status | Count |
|---|---|
| Missing tasks (gap_index.csv) | 199 |
| tested | 108 |
| written (unsafe to test) | 0 |
| failed | 9 |
| screen-only | 0 |
| open | 82 |

`MODULE_TRACKER.csv` matches (199 rows: 108 tested, 9 failed, 82 open).

### Next sitting
First the 3 planned tasks left (Project Management Implementation Options, Grants Management BU Options, Billing RBS Intercompany Indicator), then the Customer Contract Management BF tasks and Project Unit reporting options. First fix the blocker of the 4 failed tasks: give one own test business unit a legal entity and the Project Accounting function on the screen, then retry them.

---

## Sitting 9 (AB, 2026-12-05, batches 21 and 22)

**10 tested, 0 written, 0 failed, 0 screen-only.** Reports: `BATCH_21_RESULT.md`, `BATCH_22_RESULT.md`. Evidence: `evidence/batch-21/`, `evidence/batch-22/` (txt; scanned with `scripts/scan_evidence.py`: PASS).

- Ten profile option tasks, one package. One has a USER level (Allow Account Updates on Project-Related Distributions: one USER value for an own test user); nine are SITE-only and were tested by test-and-restore (SITE value changed, proved by REST, put back, whole option row proved unchanged).
- New helper `scripts/profile_value_package.py`, drivers `scripts/run_profile_user.sh` and `scripts/run_profile_site_tr.sh`, generators `scripts/gen/gen_s9_skills.py` and `gen_s9_cards.py`. `rest_call.py` and `read_import_log.py` copied into `scripts/`.
- Three fresh rounds each (F, R, R2); R2 found no wrong sentence. No retest is pending.
- Working about 80 minutes (estimate), waiting about 90; sign-in not counted.
- Limit slip to report: before choosing the 10, a read-only export and REST read were also taken for `PJC_SPECIFY_NUMBER_OF_PARALLEL_IMP_AND_PROCESS_CST_PGMS` (option `PJC_IMPORT_PARALLEL_WORKERS`: SITE level enabled but NOT updatable, SITE value 1). Nothing was loaded and no card or status was changed; that task stays open for the next sitting (likely hard: not updatable).
- Test records: no new records. USER values on existing own test users `GAPFILL_AB_B11_U1`, `U2F`, `U3R`, `U4R` for option `PJC_ALLOW_ACCOUNT_OVERRIDE` (stay; no delete by CSV). The 9 SITE values were restored (originals: PJC_ZERO_QTY_NONBILL N, PJF_ALLOW_FDE_AS_PM Y, PJF_TM_PROJ_MEMBER N, PJC_ALLOC_METH_BASIS_ZERO ERROR, PJC_DEFAULT_EI_DATE POTRNSDT, PJF_TERMINATED_EMPLOYEE_DAYS 0, PJB_AR_INVOICE_UOM EA, PJC_DERIVE_BILL_WORK_TYPE N, PJC_DERIVE_WORK_TYPE N); each differed for about a minute, four times per option (own test + 3 fresh rounds). The skills write the option row from REST/export unchanged; the proof is the REST compare of the whole option.

### Cumulative counts (all sittings)

| Status | Count |
|---|---|
| Missing tasks (gap_index.csv) | 199 |
| tested | 105 (earlier 95, sitting 9: 10) |
| written (unsafe to test) | 0 |
| failed | 5 (Invoice Formats, Capitalized Interest Rate Schedules, 3 standard cost collection tasks) |
| screen-only | 0 |
| open | 89 |

`MODULE_TRACKER.csv` matches (199 rows: 105 tested, 5 failed, 89 open).

| Batch | Task | Skill folder | Status |
|---|---|---|---|
| 21 | Allow Account Updates on Project-Related Distributions | `allow-account-updates-project-distributions` | tested |
| 21 | Allow Cost Transactions with Zero Quantity as Nonbillable | `allow-zero-quantity-nonbillable-costs` | tested |
| 21 | Allow People with Future Effective Start Dates as Project Members | `allow-future-dated-people-project-members` | tested |
| 21 | Require Task Managers to be Project Team Members | `require-task-managers-project-members` | tested |
| 21 | Specify Allocation Method for Zero-Basis Amounts | `allocation-method-zero-basis-amounts` | tested |
| 22 | Specify Default Expenditure Item Date for Supplier Cost Transactions | `default-expenditure-item-date-supplier-costs` | tested |
| 22 | Specify Number of Days to Display People with Terminated Assignments | `days-to-display-terminated-people` | tested |
| 22 | Specify Unit of Measure for Invoice Lines Sent to Oracle Fusion Receivables | `uom-invoice-lines-receivables` | tested |
| 22 | Derive Billable Status of Expenditure Items from Work Type | `derive-billable-status-from-work-type` | tested |
| 22 | Derive Work Type for Project Expenditure Items | `derive-work-type-expenditure-items` | tested |

### Next sitting (ease order)
- Ease 2 left: Specify Number of Parallel Import and Process Cost Programs (option not updatable), the Inventory, Payables and Purchasing standard cost collection tasks (same blocker as the 3 failed: column unknown), and the business unit option tasks (Configure Project Accounting Business Function x3, Project Numbering, Billing Resource Breakdown Structure intercompany indicator, Grants Management BU options, Program Options, Project Management and Resource Management implementation options, Requirement Statuses, Project Unit performance reporting options, Customer Contract Management business function properties x3): each needs an own test business unit (`GAPFILL_AB_B15_BU*` exist) and a check that the row is per unit.
- Then the ease 3 tasks (messages tasks are blocked as in other modules).

---

(Earlier cumulative table, as written then:)

## Cumulative counts (all sittings)

| Status | Count |
|---|---|
| Missing tasks (gap_index.csv) | 199 (171 route only, 28 neither) |
| tested | 95 (earlier sittings 88, sitting 8: 7) |
| written (unsafe to test) | 0 |
| failed | 5 (Invoice Formats, Capitalized Interest Rate Schedules, 3 standard cost collection tasks; causes and next steps on their cards) |
| screen-only | 0 |
| open (not started or in progress) | 99 |

`MODULE_TRACKER.csv` matches these counts (199 rows: 95 tested, 5 failed, 99 open). It is built from the cards by `scripts/build_module_tracker.py`; never edit it by hand.

---|---|
| Missing tasks (gap_index.csv) | 199 (171 route only, 28 neither) |
| tested | 88 (sittings 1 to 6: 10 each, sync 10: 20 more, sitting 7: 8) |
| written (unsafe to test) | 0 |
| failed | 2 (Manage Invoice Formats, Manage Capitalized Interest Rate Schedules; cause and next step on their cards) |
| screen-only | 0 |
| open (not started or in progress) | 109 |

`MODULE_TRACKER.csv` matches these counts (199 rows: 88 tested, 2 failed, 109 open). It is built from the cards by `scripts/build_module_tracker.py`; never edit it by hand.

---

## Sitting 8 (AB, 2026-12-05, batches 19 and 20)

**7 tested, 0 written, 3 failed, 0 screen-only.** Reports: `BATCH_19_RESULT.md`, `BATCH_20_RESULT.md`. Evidence: `evidence/batch-19/`, `evidence/batch-20/` (txt; scanned with `scripts/scan_evidence.py`: PASS).

- Seven descriptive flexfield tasks tested, each fresh F PASS with no wording change: Grants Management, Project Billing, Project Control, Project Costing (ATTRIBUTE15 refused for that flexfield, ATTRIBUTE10 accepted), Project Notes, Project Task, Project Resource Management (uses ATTRIBUTE_CHAR columns).
- Three failed after 3 tries each, cause proven: the standard cost collection flexfield tasks (generic, Expenses, Grants Management) all load into `PROJECTS_STD_COST_COLLECTION`, and Oracle says every column tried is not registered (FND-2637; nothing created). Next step: one context with one segment made on the screen, exported, its `ColumnName` copied.
- New helper `scripts/run_dff_own.sh` (parent by REST, build, import, read back) and generator `scripts/gen/gen_s8_skills.py`. Git Bash needs `MSYS_NO_PATHCONV=1` for `rest_call.py`.
- No retest is pending and no known wrong sentence is left. Testers' suggestions (Case B counts, column reuse, grep exit code) are listed in each CHANGELOG, not applied.
- Working about 115 minutes (estimate), waiting about 65; sign-in not counted. Test records: contexts `GAPFILL_AB_PF19_GM`, `BL`, `PC`, `CS2`, `NT`, `GAPFILL_AB_PF20_TK`, `RM` and fresh `FSCRT_AB_GF_<XX>F`, all disabled.

| Batch | Task | Skill folder | Status |
|---|---|---|---|
| 19 | Grants Management descriptive flexfields | `manage-grants-management-descriptive-flexfields` | tested |
| 19 | Project Billing descriptive flexfields | `manage-project-billing-descriptive-flexfields` | tested |
| 19 | Project Control descriptive flexfields | `manage-project-control-descriptive-flexfields` | tested |
| 19 | Project Costing descriptive flexfields | `manage-project-costing-descriptive-flexfields` | tested |
| 19 | Project Note descriptive flexfields | `manage-project-note-descriptive-flexfields` | tested |
| 20 | Project Task descriptive flexfields | `manage-project-task-descriptive-flexfields` | tested |
| 20 | Project Resource Management descriptive flexfields | `manage-project-resource-management-descriptive-flexfields` | tested |
| 20 | Standard Cost Collection Flexfield | `manage-project-standard-cost-collection-flexfield` | failed |
| 20 | Standard Cost Collection Flexfield: Expenses | `manage-project-standard-cost-collection-flexfield-expenses` | failed |
| 20 | Standard Cost Collection Flexfield: Grants Management | `manage-project-standard-cost-collection-flexfield-grants-management` | failed |

Next sitting (ease order): the Inventory, Payables and Purchasing standard cost collection tasks share the blocker (do them after the column is known); then profile option and business unit option tasks (ease 2), then the ease 3 tasks. 99 open.

---

## Sitting 7 (AB, 2026-12-05, batches 17 and 18)

**8 tested, 0 written, 2 failed, 0 screen-only.** Reports: `BATCH_17_RESULT.md`, `BATCH_18_RESULT.md`. Evidence: `evidence/batch-17/`, `evidence/batch-18/` (txt; scanned with `scripts/scan_evidence.py`: PASS; no env file was available, so only the export user name was checked as a private value, and a text search for addresses and environment names found nothing).

- The four project account-rule tasks (Payables, Purchasing, Receiving, Inventory) share one export of 25 rules. Each skill copies a simple working rule of its application as a new disabled rule. A ZIP built from a sister task's export is refused with HTTP 400, so each is built from its own export.
- Manage Milestones is the lookup type PJT_REQMT_MILESTONE.
- Labor costing rules need LookupType, LookupCode and Meaning filled as well as CostingMethod.
- Two descriptive flexfield tasks (project, and project foundation / task structure) add a new disabled context with one text segment.
- Wording faults found by fresh testers were fixed and re-tested (Payables, Milestones, Labor costing, Project DFF). No re-test is pending and no known wrong sentence is left.
- Failed: Manage Invoice Formats (4 tries; grouping option and detail row cannot be read, no REST, empty export). Manage Capitalized Interest Rate Schedules (3 tries; no ACTIVE organization hierarchy, error PJC_IRS_INVALID_ORG_HIERARCHY).

| Batch | Task | Skill folder | Status |
|---|---|---|---|
| 17 | Payables account rules | `update-payables-account-rules` | tested |
| 17 | Purchasing account rules | `manage-purchasing-account-rules` | tested |
| 17 | Receiving account rules | `update-receiving-account-rules` | tested |
| 17 | Inventory account rules | `update-inventory-account-rules` | tested |
| 17 | Manage Milestones | `manage-milestones` | tested |
| 18 | Manage Labor Costing Rules | `manage-labor-costing-rules` | tested |
| 18 | Project descriptive flexfields | `manage-project-descriptive-flexfields` | tested |
| 18 | Project foundation descriptive flexfields | `manage-project-foundation-descriptive-flexfields` | tested |
| 18 | Manage Invoice Formats | `manage-invoice-formats` | failed |
| 18 | Manage Capitalized Interest Rate Schedules | `manage-capitalized-interest-rate-schedules` | failed |

Time: see the time logs in `BATCH_17_RESULT.md` and `BATCH_18_RESULT.md` (estimates; sign-in not counted).

---

## Sitting 6 (AA, 2026-12-03, batches 11 and 12)

**10 tested, 0 written, 0 failed, 0 screen-only.** Indicator tasks done safely as new PREFIX records (a new method, project type, expenditure type, work type or transaction source with the indicator set), plus period profiles, burden cost bases and billing cycles. 9 skills passed their first fresh test; Capitalization Options failed its first fresh test (the skill allowed cost type B, which Oracle refuses), was fixed in v1.0.2 and passed its re-test. Template wording faults found by the testers were fixed in v1.0.1 and every affected skill was re-tested. No retest is pending and no known wrong sentence is left. Manage Project Types: Burdening Options was tried once and stays open (no burden schedule exists; cause and next step in `my_gaps.csv`).

New helpers: `scripts/row_check.py` (checks the new row's columns in an export), generators `scripts/gen/gen_s6_skills.py` and `gen_s6_cards.py`. Fixed: `scripts/read_import_log.py` now prints Oracle messages whose code is empty.

| Batch | Task | Skill folder | Own test record | Write / test / wait min |
|---|---|---|---|---|
| 11 | Manage Invoice Methods: Intercompany Billing Indicator | `manage-invoice-methods-intercompany-billing` | FSCRT_AA_GF_IMI1 | 3 / 8 / 5 |
| 11 | Manage Revenue Methods: Intercompany Billing Indicator | `manage-revenue-methods-intercompany-billing` | FSCRT_AA_GF_RMI1 | 3 / 7 / 5 |
| 11 | Manage Period Profiles | `manage-period-profiles` | FSCRT_AA_GF_PP1 | 3 / 8 / 5 |
| 11 | Manage Project Types: Billing Indicator | `manage-project-types-billing-indicator` | FSCRT_AA_GF_PTB1 | 3 / 8 / 5 |
| 11 | Manage Project Types: Capitalization Options | `manage-project-types-capitalization-options` | FSCRT_AA_GF_PTC3 | 5 / 15 / 10 |
| 12 | Manage Expenditure Types: Proceeds of Sale Indicator | `manage-expenditure-types-proceeds-of-sale` | FSCRT_AA_GF_ETP1 | 3 / 8 / 5 |
| 12 | Manage Project Transaction Sources: Cross-Charge Indicator | `manage-transaction-sources-cross-charge` | FSCRT_AA_GF_TS1 | 3 / 8 / 5 |
| 12 | Manage Burden Cost Bases | `manage-burden-cost-bases` | FSCRT_AA_GF_CB1 | 3 / 7 / 4 |
| 12 | Manage Work Types: Billing Indicator | `manage-work-types-billing-indicator` | FSCRT_AA_GF_WTB2 | 3 / 9 / 6 |
| 12 | Manage Billing Cycles | `manage-billing-cycles` | FSCRT_AA_GF_BC2 | 3 / 9 / 6 |
| | **Total** | | | **32 / 87 / 56** (working 119 min, waiting 56 min) |

Wall clock: 01:10 (sign-in, 2 min waiting, not counted) to about 01:50. Reports: `BATCH_11_RESULT.md`, `BATCH_12_RESULT.md`. Evidence: `evidence/batch-11/`, `evidence/batch-12/` (txt; scanned with `scripts/scan_evidence.py`).

### Test records created (all new; nothing existing was changed)

- Invoice methods `FSCRT_AA_GF_IMI1`, `IMIF`, `IMIR`; revenue methods `RMI1`, `RMIF` (IntercompanyMethod Y).
- Period profiles `FSCRT_AA_GF_PP1`, `PPF`, `PPR`.
- Project types: billing `PTB1`, `PTBF`, `PTBR`; capitalization `PTC3`, `PTCR`.
- Expenditure types (ProceedsFlag Y) `ETP1`, `ETPF`, `ETPR`; transaction sources `TS1`, `TSF`, `TSR`; burden cost bases `CB1`, `CBF`, `CBR`; work types `WTB2`, `WTBF`, `WTBR`; billing cycles `BC2`, `BCF`, `BCR`.
- Not created (refused): `PTC1`, `PTC2`, `PTCF`, `PTU1`, `WTB1`, `BC1`. All names start with `FSCRT_AA_GF_`; every ProcessId is on the cards and in the batch reports.

### Failed tasks

None.

### Lessons learned (added in sitting 6)

1. **Indicator tasks are safe as new records**: copy a plain record under a PREFIX name with the indicator on; never flip the flag on an existing record.
2. **When every record is predefined, copy it and set PredefinedFlag N** (period profiles, transaction sources).
3. **Lookups decide the hidden required columns**: when Oracle says "Select a ..." or JBO-27014, search `standardLookups` by meaning (e.g. "Grouping", "Cost Type", "Cycle").
4. **Check a log reader against an empty message code**: Oracle sometimes gives only the text.
5. **A fresh tester may choose another valid-looking code**: list only codes that were proven, or say which ones fail.

### What is left for the next sitting

139 open tasks. Suggested next: the burden chain (Manage Burden Structures, Manage Burden Schedules, then Project Types: Burdening Options), Key Performance Indicators (needs a measure code), Manage Billing Resource Breakdown Structures: Intercompany Indicator (RBS package keys elements by header name), the descriptive flexfield tasks, and the remaining business-unit option tasks (check test-and-restore before calling any unsafe).

---

## Sitting 5 (AA, 2026-12-03, batches 09 and 10)

**10 tested, 0 written, 0 failed, 0 screen-only.** All 7 module value-set tasks and the 3 contract-type tasks. Every fresh F test passed. The 7 value-set skills share one template: testers reported wording faults twice (v1.0.1, v1.0.2) and the final re-tests on v1.0.2 passed with no wrong sentence. The 3 contract-type skills passed their F tests with no wrong sentence. No retest is pending and no known wrong sentence is left. Key Performance Indicators was tried once and stays open with its cause and next step (see `BATCH_10_RESULT.md` item 5 and `my_gaps.csv`).

New helpers in `scripts/`: `value_set_package.py`, `value_set_readback.py`, `contract_type_package.py`; generators `scripts/gen/gen_value_set_skills.py`, `gen_value_set_cards.py`, `gen_contract_type_skills.py`, `gen_contract_type_cards.py`.

| Batch | Task | Skill folder | Own test record | Write / test / wait min |
|---|---|---|---|---|
| 09 | Manage Grants Management Value Sets | `manage-grants-value-sets` | FSCRT_AA_GF_GMV1 | 3 / 10 / 6 |
| 09 | Manage Project Billing Value Sets | `manage-project-billing-value-sets` | FSCRT_AA_GF_PBV1 | 3 / 10 / 6 |
| 09 | Manage Project Control Value Sets | `manage-project-control-value-sets` | FSCRT_AA_GF_POV1 | 3 / 10 / 6 |
| 09 | Manage Project Costing Value Sets | `manage-project-costing-value-sets` | FSCRT_AA_GF_PCV1 | 3 / 10 / 8 |
| 09 | Manage Project Foundation Value Sets | `manage-project-foundation-value-sets` | FSCRT_AA_GF_PFV1 | 5 / 10 / 6 |
| 10 | Manage Project Resource Management Value Sets | `manage-project-resource-management-value-sets` | FSCRT_AA_GF_PRV1 | 3 / 10 / 6 |
| 10 | Manage Project Management Value Sets | `manage-project-management-value-sets` | FSCRT_AA_GF_PTV2 | 5 / 14 / 9 |
| 10 | Manage Contract Types | `manage-contract-types` | FSCRT_AA_GF_CT1 | 6 / 12 / 9 |
| 10 | Manage Contract Types: Intercompany Billing Indicator | `manage-contract-types-intercompany-billing` | FSCRT_AA_GF_CTIC1 | 3 / 6 / 5 |
| 10 | Manage Contract Types: Interproject Billing Indicator | `manage-contract-types-interproject-billing` | FSCRT_AA_GF_CTIP1 | 3 / 6 / 5 |
| | **Total** | | | **37 / 98 / 66** (working 135 min, waiting 66 min) |

Wall clock: 23:56 (sign-in, 12 min waiting, not counted) to about 00:45; tasks and fresh tests ran in parallel where the export scopes allowed. Reports: `BATCH_09_RESULT.md`, `BATCH_10_RESULT.md`. Evidence: `evidence/batch-09/`, `evidence/batch-10/` (txt; scanned with `scripts/scan_evidence.py`).

### Test records created (all new; nothing existing was changed)

- Value sets (INDEP text, values V1 and V2): GMS `FSCRT_AA_GF_GMV1`, `GMVF`, `GMVR`, `GMV2R`; PJB `PBV1`, `PBVF`, `PBVR`, `PBV2R`; PJO `POV1`, `POVF`, `POVR`, `POV2R`; PJC `PCV1`, `PCVF`, `PCVR`, `PCV2R`; PJF `PFV1`, `PFVF`, `PFV2R`; PJR `PRV1`, `PRVF`, `PRVR`, `PRV2R`; PJT task (PJF module) `PTV2`, `PTVF`, `PTV2R`; plus `PTV1` (PJT module, outside the task scope).
- Contract types: `FSCRT_AA_GF_CT1`, `CTF`, `CTIC1`, `CTICF`, `CTIP1`, `CTIPF`.
- Not created (refused): `FSCRT_AA_GF_CT1` tries 1 and 2 (ProcessIds 100004744500884, 100004744508992), `FSCRT_AA_GF_KPI1` (100004744520222).
- Every ProcessId is on the task's `STATUS.md` card, `CHANGELOG.md` and the batch report.

### Failed tasks

None.

### Lessons learned (added in sitting 5)

1. **Module-scoped value sets work like attachment categories**: one ModuleId per scope module, read from the lookup types; ValidationType `INDEP`. REST `valueSets?expand=values` is a second read-back.
2. **A task's scope module is not always its product prefix**: ORA_PJT_MANAGE_VALUE_SETS lists PJF-module rows. When a record is created but missing from the task export, compare the ModuleId with the rows the export does list.
3. **Set-enabled rows may need the set code and the set name** (contract types: SetCode + SetNameTrans).
4. On macOS, run loops in bash: zsh does not split an unquoted variable into words, and the system bash has no associative arrays.

### What is left for the next sitting

149 open tasks. Suggested next, easiest first: Key Performance Indicators (needs a measure code first), the module descriptive flexfields (DFF context; check before calling unsafe), Manage Period Profiles, Manage Billing Cycles, Manage Burden Cost Bases, Manage Project Types indicator tasks (a new PREFIX project type with the flag set, as for contract types), Manage Work Types: Billing Indicator, Manage Expenditure Types: Proceeds of Sale Indicator.

---

## Sitting 4 (AA, 2026-12-01, batches 07 and 08)

**10 tested, 0 written, 0 failed, 0 screen-only.** Every own test passed (PJF attachment categories on try 2: try 1 without a ModuleId created nothing). All 10 fresh F tests passed. 9 skills got a wording fix after their F test (the 7 attachment-category skills share one template; plus Event Types and Financial Plan Types) and all 9 R re-tests passed with no wrong sentence. Expenditure Types needed no fix. No retest is pending and no known wrong sentence is left.

Housekeeping at the start of the sitting (files only, no Oracle change): the handover folder `project-financial-mgmt` was renamed to `project-financial-management`, the name in the people prompt and in every existing SKILL.md path. Two shared files the handover did not include were added back: `gaps-filled/gap_index.csv` (built from my_gaps.csv: same 199 tasks and levels) and `gaps-filled/common-features/scripts/rest_call.py` (a small wrapper around FSCR's own REST client that hides addresses). New helpers in `scripts/`: `attachment_category_package.py`, `attachment_category_readback.py`, `module_id_from_lookups.py`, `clone_record_package.py`, `scan_evidence.py`, and skill/card generators in `scripts/gen/`.

| Batch | Task | Skill folder | Own test record | Write / test / wait min |
|---|---|---|---|---|
| 07 | Manage Grants Management Attachment Categories | `manage-grants-attachment-categories` | FSCRT_AA_GF_GMA1 | 2 / 9 / 6 |
| 07 | Manage Project Billing Attachment Categories | `manage-project-billing-attachment-categories` | FSCRT_AA_GF_PBA1 | 2 / 9 / 6 |
| 07 | Manage Project Control Attachment Categories | `manage-project-control-attachment-categories` | FSCRT_AA_GF_POA1 | 2 / 9 / 6 |
| 07 | Manage Project Costing Attachment Categories | `manage-project-costing-attachment-categories` | FSCRT_AA_GF_PCA1 | 2 / 9 / 6 |
| 07 | Manage Project Foundation Attachment Categories | `manage-project-foundation-attachment-categories` | FSCRT_AA_GF_PFA2 | 6 / 12 / 10 |
| 08 | Manage Project Management Attachment Categories | `manage-project-management-attachment-categories` | FSCRT_AA_GF_PTA1 | 2 / 9 / 6 |
| 08 | Manage Project Resource Management Attachment Categories | `manage-project-resource-management-attachment-categories` | FSCRT_AA_GF_PRA1 | 2 / 9 / 6 |
| 08 | Manage Expenditure Types | `manage-expenditure-types` | FSCRT_AA_GF_ET1 | 6 / 8 / 6 |
| 08 | Manage Financial Plan Types | `manage-financial-plan-types` | FSCRT_AA_GF_FP1 | 6 / 12 / 8 |
| 08 | Manage Event Types | `manage-event-types` | FSCRT_AA_GF_EV1 | 5 / 10 / 8 |
| | **Total** | | | **35 / 96 / 68** (working 131 min, waiting 68 min) |

Wall clock: 21:27 (sign-in, not counted) to about 22:00; tasks and fresh tests ran in parallel. Reports: `BATCH_07_RESULT.md`, `BATCH_08_RESULT.md`. Evidence: `evidence/batch-07/`, `evidence/batch-08/` (txt; scanned with `scripts/scan_evidence.py`: no user names, tokens, server addresses or environment values).

### Test records created (all new; nothing existing was changed)

- Attachment categories (no entity mapping): GMS `FSCRT_AA_GF_GMA1`, `GMAF`, `GMAR`; PJB `PBA1`, `PBAF`, `PBAR`; PJO `POA1`, `POAF`, `POAR`; PJC `PCA1`, `PCAF`, `PCAR`; PJF `PFA2`, `PFAF`, `PFAR`; PJT `PTA1`, `PTAF`, `PTAR`; PJR `PRA1`, `PRAF`, `PRAR`.
- Not created: `FSCRT_AA_GF_PFA1` (ProcessId 100004744490045, ModuleId empty): absent from this task's export and the global attachment-category export.
- Expenditure types: `FSCRT_AA_GF_ET1`, `ETF`. Financial plan types: `FSCRT_AA_GF_FP1`, `FPF`, `FPR`. Event types: `FSCRT_AA_GF_EV1`, `EVF`, `EVR`.
- Every ProcessId is on the task's `STATUS.md` card, `CHANGELOG.md` and the batch report.

### Failed tasks

None.

### Lessons learned (added in sitting 4)

1. **Attachment categories need the module's ModuleId.** Without it the log says 0 failed but nothing is stored. Read it live: all standard lookup types of the product (`standardLookups?q=LookupType LIKE 'PJF_%'&fields=LookupType,ModuleId`) carry the same ModuleId (`scripts/module_id_from_lookups.py`). This should work for any module-scoped "Manage ... Attachment Categories" task in other modules (GUESS).
2. **Round trip as the build method**: when the export holds working records, `scripts/clone_record_package.py` copies one under a PREFIX name with its child rows; only name, description, dates and risky flags change. It worked first try for expenditure types (5 files) and financial plan types (8 files).
3. **Never copy "default / approved / primary" flags** from a source record; set them to N.
4. Fresh testers repeatedly asked for: a command that prints existing names in Step 1, a note that before-counts grow with every run, and saying that `read_import_log.py` exits 1 on its false FAIL. The attachment and event skills now cover the last two.

### What is left (next sittings)

159 open tasks. Ease 1 still open (2): Manage Contract Types (5 files, all empty: rows written in full, buyer/seller roles from the tested party-role lookups), Manage Key Performance Indicators (3 files, empty; needs a KPI category from `manage-kpi-categories`). Then 58 ease-2 tasks (flexfields, value sets, options, profile values: check each for a new PREFIX record or test-and-restore before calling anything unsafe) and 99 ease-3 tasks (prerequisite chains; the 28 "neither" tasks need a read-only export and a REST GET before any screen-only call).

Suggested next 10: Contract Types, Key Performance Indicators, then ease-2 tasks that add a new record (value sets and flexfield contexts first).

---

## Sitting 3 (AB, 2026-12-01, batches 05 and 06)

**10 tested, 0 written, 0 failed, 0 screen-only.** All 10 own tests passed (9 on the first try; graph types on try 3 after two refused CSV tries, by REST). All 10 fresh F tests passed; one wrong sentence (graph types, Step 3) was fixed and its R re-test passed. No retest is pending.

| Batch | Task | Skill folder | Own test record | Write / test / wait min |
|---|---|---|---|---|
| 05 | Manage KPI Categories | `manage-kpi-categories` | GAPFILL_AB_PF5_KC1 | 2 / 4 / 4 |
| 05 | Manage Status Indicators | `manage-status-indicators` | GAPFILL_AB_PF5_SI1 | 2 / 4 / 4 |
| 05 | Manage Trend Indicators | `manage-trend-indicators` | GAPFILL_AB_PF5_TI1 | 2 / 4 / 4 |
| 05 | Manage Deliverable Types | `manage-deliverable-types` | GAPFILL_AB_PF5_DT1 | 4 / 4 / 4 |
| 05 | Manage Issue Types | `manage-issue-types` | GAPFILL_AB_PF5_IT1 | 4 / 4 / 4 |
| 06 | Manage Burden Cost Codes | `manage-burden-cost-codes` | GAPFILL_AB_PF6_BC1 | 3 / 4 / 4 |
| 06 | Manage Project Class Categories | `manage-project-class-categories` | GAPFILL_AB_PF6_CC1 | 4 / 4 / 4 |
| 06 | Manage Enterprise Project Codes | `manage-enterprise-project-codes` | GAPFILL_AB_PF6_EP1 (slot TEXT_ATTR02) | 5 / 5 / 5 |
| 06 | Manage Enterprise Task Codes | `manage-enterprise-task-codes` | GAPFILL_AB_PF6_ET1 (slot TEXT_ATTR03) | 4 / 4 / 4 |
| 06 | Manage Cross Project Comparison Graph Types | `manage-cross-project-comparison-graph-types` | TIMECARDS description, changed and restored | 10 / 10 / 8 |
| | **Total** | | | **40 / 47 / 45** (working 87 min, waiting 45 min) |

Wall clock: 19:40 to about 20:25 (tasks ran in parallel; sign-in at 19:43 and 20:05 not counted). Reports: `BATCH_05_RESULT.md`, `BATCH_06_RESULT.md`. Evidence: `evidence\batch-05\`, `evidence\batch-06\` (txt, scanned: no user names, tokens, server addresses or environment names).

### Test records created (all new; nothing existing was left changed)

- Lookup codes (level U types, enabled Y): PJS_PERF_KEY_AREAS `GAPFILL_AB_PF5_KC1`, `KC2F`; PJS_PERF_INDICATORS `SI1`, `SI2F`; PJS_PERF_TREND_INDICATORS `TI1`, `TI2F`.
- Deliverable types (class DOCUMENT, start 2026/01/01, US translation): `GAPFILL_AB_PF5_DT1`, `DT2F`. Issue types: `IT1`, `IT2F`.
- Burden cost codes (ReportDirectFlag N): `GAPFILL_AB_PF6_BC1`, `BC2F`.
- Project class categories (every flag N, no project type, no codes): `GAPFILL_AB_PF6_CC1`, `CC2F`.
- Enterprise codes (TEXT, disabled, global): project codes `GAPFILL_AB_PF6_EP1` (TEXT_ATTR02), `EP2F` (TEXT_ATTR04); task codes `ET1` (TEXT_ATTR03), `ET2F` (TEXT_ATTR05). These 4 slots stay used.
- Test-and-restore (no record left): Description of seeded graph-type codes TIMECARDS (own), NONBILLABLE_COST (F), EFFORT (R), each restored in the same run and proven equal to the first read.
- Every ProcessId is on the task's `STATUS.md` card, `CHANGELOG.md` and the batch report.

### Failed tasks

None.

### Lessons learned (added in sitting 3)

1. **Lookup level decides the route.** Level E or U: add a new code (template works for U too). Level **S** (system): the CSV refuses even an unchanged type row (FND-7103 on `RestAccessSecured=AUTH`, ORA-01407 when empty), so a code cannot be changed by CSV. REST `standardLookups/<TYPE>/child/lookupCodes/<CODE>` PATCH works for the Description: test-and-restore with both bodies written first (`manage-cross-project-comparison-graph-types\scripts\restore_check.py`).
2. **`EnterpriseId`** (deliverable and issue types) can be left empty: Oracle sets it. Never copy it from an export.
3. **Enterprise project and task codes** are one package with one list of fixed slots (`TEXT_ATTRnn`, `TASK_CODEnn_ID` on `PJF_PROJ_ELEMENTS_B`); `ObjectType` PJF_STRUCTURES = project code, PJF_TASKS = task code. A test uses a slot for good: keep it disabled, run the two tasks one after the other, and pick the lowest free slot from a new export.
4. **Packages with several business objects** (class categories) can end the log with a "0 rows" line: `read_import_log.py` then prints a false FAIL; trust `Total Objects Failed: 0` and the export compare.
5. **9 of 10 skills were generated from the two tested templates** (lookup and table) in about 4 minutes, and all passed their fresh tests unchanged.
6. Fresh testers' common suggestions (not applied): say that before-counts grow with each run; a one-line "NAME not in the export" check; the row-count command lists CSV files only; `echo rc` after each FSCR command; a retry line for REST reads. One wording pass over all PFM skills + re-test later.

### What is left (next sittings)

169 open tasks. Ease 1 still open (12): Contract Types, Event Types (needs a revenue category: `manage-revenue-categories`), Expenditure Types (needs an expenditure category and a unit of measure), Financial Plan Types, Key Performance Indicators (may need a KPI category: `manage-kpi-categories`), and 7 attachment-category tasks (Grants Management, Project Billing, Project Control, Project Costing, Project Foundation, Project Management, Project Resource Management: follow `common-features\manage-attachment-categories` style; check each export scope first). Then 58 ease-2 tasks (flexfields, value sets, options, profile values) and 99 ease-3 tasks.

Suggested next 10: the 7 attachment-category tasks (one shared pattern), Contract Types, Financial Plan Types, Key Performance Indicators.

---

## Sitting 2 (AB, 2026-12-01, batches 03 and 04)

**10 tested, 0 written, 0 failed, 0 screen-only.** Every task passed its own test on the first try and a fresh Claude test (F) with no wrong sentence, so no R re-tests were needed.

| Batch | Task | Skill folder | Own test record | Write / test / wait min |
|---|---|---|---|---|
| 03 | Manage Contract Contact Roles | `manage-contract-contact-roles` | GAPFILL_AB_PF3_CT1 | 2 / 4 / 4 |
| 03 | Manage Contract Note Types | `manage-contract-note-types` | GAPFILL_AB_PF3_NT1 | 2 / 4 / 4 |
| 03 | Manage Contract Party Roles | `manage-contract-party-roles` | GAPFILL_AB_PF3_PR1 | 2 / 4 / 4 |
| 03 | Manage Contract Relationship Types | `manage-contract-relationship-types` | GAPFILL_AB_PF3_RT1 | 2 / 4 / 4 |
| 03 | Manage Contract Risks | `manage-contract-risks` | GAPFILL_AB_PF3_RK1 | 4 / 4 / 4 |
| 04 | Manage Award Types | `manage-award-types` | GAPFILL_AB_PF4_AT1 | 2 / 4 / 4 |
| 04 | Manage Burden Cost Base Types | `manage-burden-cost-base-types` | GAPFILL_AB_PF4_BT1 | 2 / 4 / 4 |
| 04 | Manage Revenue Categories | `manage-revenue-categories` | GAPFILL_AB_PF4_RV1 | 2 / 4 / 4 |
| 04 | Manage Service Types | `manage-service-types` | GAPFILL_AB_PF4_ST1 | 2 / 4 / 4 |
| 04 | Manage Expenditure Categories | `manage-expenditure-categories` | GAPFILL_AB_PF4_EC1 | 4 / 4 / 4 |
| | **Total** | | | **24 / 40 / 40** (working 64 min incl. shared steps counted per task; waiting 40 min) |

Note: the 10 tasks ran in parallel, so the wall-clock time of the sitting was about 26 minutes (18:58 to 19:24) plus the close-out.

Reports: `BATCH_03_RESULT.md`, `BATCH_04_RESULT.md`. Evidence: `evidence\batch-03\`, `evidence\batch-04\` (txt, scanned: no user names, tokens, server addresses or environment names).

### Test records created (all new; nothing existing was changed)

- Standard lookup codes (meaning = code with spaces, enabled Y): OKC_PARTY_CONTACT_ROLE `GAPFILL_AB_PF3_CT1`, `CT2F`; ZMM_NOTE_TYPE `NT1`, `NT2F`; OKC_PARTY_ROLE `PR1`, `PR2F`; OKC_RELATIONSHIP_TYPE `RT1`, `RT2F`; ORA_GMS_AWARD_TYPE `GAPFILL_AB_PF4_AT1`, `AT2F`; PJF_COST_BASE_TYPE `BT1`, `BT2F`; PJF_REVENUE_CATEGORY `RV1`, `RV2F`; PJF_SERVICE_TYPE `ST1`, `ST2F`.
- Contract risks (start 2026/01/01): `GAPFILL_AB_PF3_RK1`, `RK2F`.
- Expenditure categories (start 2026/01/01, US translation): `GAPFILL_AB_PF4_EC1`, `EC2F`.
- Every ProcessId is on the task's `STATUS.md` card, `CHANGELOG.md` and the batch report.

### Failed tasks

None.

### Lessons learned (added in sitting 2)

1. **Check the export file names before picking a lookup template:** contract tasks are not all set-enabled. Contact roles, note types, party roles and relationship types export `FND_APP_STANDARD_LOOKUP` (standard); only the reasons in batch 01 were set-enabled.
2. **Small stand-alone tables** (contract risks, expenditure categories) went in on the first try when a start date was sent (`StartDate` / `StartDateActive`, `YYYY/MM/DD`), following the batch-02 grants lesson. No REST resource exists for either; the export compare is the proof.
3. **8 lookup skills were generated from one tested template** (`SKILL.md` of the batch-02 lookups with type, counts and ProcessIds filled in) and all passed their fresh tests unchanged. The next lookup tasks can be done the same way.
4. **Fresh testers' common suggestions** (not applied, they did not cause any failure): a ready shell-variable block per step (CODE, MEANING, DESC, PREFIX, FSCR, GAPS, RUN), create RUN with `mkdir -p` and check it is empty, put the code-count print inside the Step 2 block, note that the row count lists CSV files only (the XML is not counted), a one-line check that NAME is not in the export. A later wording pass can apply them to all lookup skills at once and re-test.

### What is left (next sittings)

179 open tasks. In `my_gaps.csv`: 22 with ease 1 (lookup-style or small stand-alone: Burden Cost Codes, Contract Types, Cross Project Comparison Graph Types, Deliverable Types, Enterprise Project Codes, Enterprise Task Codes, Event Types, Expenditure Types, Financial Plan Types, Issue Types, KPI Categories, Key Performance Indicators, Project Class Categories, Status Indicators, Trend Indicators, and 7 attachment-category tasks), 58 with ease 2 (flexfield / value set / option / profile tasks), 99 with ease 3 (prerequisites, or "neither" tasks to be checked for an FSM CSV and a REST resource before any screen-only call).

Suggested next 10: Deliverable Types, Issue Types, KPI Categories, Status Indicators, Trend Indicators, Cross Project Comparison Graph Types, Enterprise Project Codes, Enterprise Task Codes, Burden Cost Codes, Project Class Categories (check each export scope first: lookup or table). Expenditure Types need an expenditure category (`manage-expenditure-categories` makes one) and a unit of measure; Event Types need a revenue category (`manage-revenue-categories`).

---

## Sitting 1 (AB, 2026-12-01, batches 01 and 02)

**10 tested, 0 written, 0 failed, 0 screen-only.** Every task passed a fresh Claude test (and the 4 batch-01 skills that got a wording fix passed an R re-test).

| Batch | Task | Skill folder | Own test record | Write / test / wait min |
|---|---|---|---|---|
| 01 | Manage Contract Cancellation Reasons | `manage-contract-cancellation-reasons` | GAPFILL_AB_PF1_CR2 | 4 / 4 / 14 |
| 01 | Manage Contract Close Reasons | `manage-contract-close-reasons` | GAPFILL_AB_PF1_CL1 | 3 / 5 / 4 |
| 01 | Manage Contract Hold Reasons | `manage-contract-hold-reasons` | GAPFILL_AB_PF1_HR1 | 3 / 5 / 4 |
| 01 | Manage Project Priority Values | `manage-project-priority-values` | GAPFILL_AB_PF1_PR1 | 3 / 6 / 5 |
| 01 | Manage Rate Change Reasons | `manage-rate-change-reasons` | GAPFILL_AB_PF1_RC1 | 3 / 5 / 4 |
| 02 | Manage Award Purpose Codes | `manage-award-purpose-codes` | GAPFILL_AB_PF2_AP1 | 2 / 4 / 4 |
| 02 | Manage Institution Contact Official Types | `manage-institution-contact-official-types` | GAPFILL_AB_PF2_OT1 | 2 / 4 / 6 |
| 02 | Manage Certifications | `manage-certifications` | GAPFILL_AB_PF2_CE2 | 4 / 5 / 5 |
| 02 | Manage Keywords | `manage-grants-keywords` | GAPFILL_AB_PF2_KW2 | 4 / 5 / 5 |
| 02 | Manage Grants Reference Types | `manage-grants-reference-types` | GAPFILL_AB_PF2_RF2 | 3 / 5 / 5 |
| | **Total** | | | **31 / 48 / 56** (working 79 min, waiting 56 min) |

Reports: `BATCH_01_RESULT.md`, `BATCH_02_RESULT.md`. Evidence: `evidence\batch-01\`, `evidence\batch-02\` (txt, scanned: no user names, tokens, server addresses or environment names).

### Test records created (all new, prefix GAPFILL_AB_PF1_ / PF2_; nothing existing was changed)

- Lookup codes: OKC_CANCEL_REASON `GAPFILL_AB_PF1_CR2`, `CR3F`; OKC_CLOSE_REASON `CL1`, `CL2F`, `CL3R`; OKC_APPLY_HOLD_REASON `HR1`, `HR2F`, `HR3R`; PJF_PROJECT_PRIORITY_CODE `PR1`, `PR2F`, `PR3R`; PJB_DISCOUNT_REASON `RC1`, `RC2F`, `RC3R`; ORA_GMS_AWARD_PURPOSE_CODE `GAPFILL_AB_PF2_AP1`, `AP2F`; ORA_GMS_OFFICIAL_TYPE `OT1`, `OT2F`.
- Grants records (start 2026/01/01, US translation): certifications `GAPFILL_AB_PF2_CE2`, `CE3F`; keywords `KW2`, `KW3F`; reference types `RF2`, `RF3F`.
- Not created: `GAPFILL_AB_PF1_CR1` (network drop before a ProcessId), `GAPFILL_AB_PF2_CE1`, `KW1`, `RF1` (refused: start date missing). Each was proven absent by a new export.
- Every ProcessId is on the task's `STATUS.md` card and `CHANGELOG.md`.

### Failed tasks

None.

### Lessons learned (for the next sittings)

1. **Lookup tasks:** read the export scope with `scripts\scope_lookup_types.py` to find the lookup type. Read the type and ALL codes by REST (`child/lookupCodes?limit=500`, never `expand`), then build with `scripts\lookup_type_row.py` (type row unchanged) + `scripts\build_csv_package.py`. Read back with `scripts\lookup_readback.py` (REST before/after). The batch-02 lookup skills are the best template to copy.
2. **Set-enabled lookups** (many OKC contract tasks): package `FND_APP_SET_ENABLED_LOOKUP` + `ORA_FND_APP_SET_ENABLED_LOOKUP_CODE`; REST `setEnabledLookups`; type row carries `ReferenceGroupName`; code row needs `SetCode` (COMMON). Use `lookup_type_row.py --kind set-enabled`.
3. **The export of a lookup task is empty** (0 rows) until a code has been imported once; after that it lists the type row and every code. Both are normal.
4. **Grants foundation tables** (certifications, keywords, reference types): `StartDateActive` is required (`YYYY/MM/DD`) even though the export does not show it as required; the translation row repeats the name in both name columns.
5. **Network drops:** with no ProcessId, wait 10 minutes, prove nothing was created (REST + new export), then retry with a NEW name. With a ProcessId, never import again: fetch the log with FSCR's `get_setup_task_csv_import_result.py`.
6. Tasks with different export scopes can be imported and fresh-tested in parallel (10 parallel runs here, no clash).

### What is left (next sittings)

189 open tasks. `my_gaps.csv` has a first judgment for each (by name only, not probed): ease 1 = 32 lookup-style or small stand-alone tasks, ease 2 = 58 flexfield / value set / option / profile tasks, ease 3 = 99 tasks with prerequisites or "neither" tasks (28, to be checked for an FSM CSV and a REST resource before any screen-only call).

Suggested next 10 (ease 1, same patterns as this sitting): Manage Contract Contact Roles, Contract Party Roles, Contract Note Types, Contract Relationship Types, Contract Risks, Contract Types (OKC contract setup; check each scope first), Manage Award Types, Manage Revenue Categories, Manage Expenditure Categories, Manage Service Types. Attachment-category tasks (6) can follow the Common Features attachment-categories skill.

Helpers in `scripts\` (copied from the Expenses folder, all offline, no Oracle call): `build_csv_package.py`, `build_module_tracker.py` (module default now Project Financial Management), `compare_exports.py`, `dff_context_package.py`, `generic_lookup_package.py`, `lookup_readback.py`, `lookup_type_row.py` (extended: `--kind set-enabled`, `--codes-json`, `--new-meaning`), `read_import_log.py`, `scope_lookup_types.py`. Skills also need `gaps-filled\common-features\scripts\rest_call.py` (it is already in the shared gaps-filled folder).
