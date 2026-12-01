# Project Financial Management: module result

Owner: Ahsan Ahmed. First part filled by AB (Abdullah Butt) on 2026-12-01 as a handover: the owner continues from the cards with the standard people prompt (`gaps-filled\PEOPLE_PROMPT.md`).

## Cumulative counts (all sittings)

| Status | Count |
|---|---|
| Missing tasks (gap_index.csv) | 199 (171 route only, 28 neither) |
| tested | 30 (sitting 1: 10, sitting 2: 10, sitting 3: 10) |
| written (unsafe to test) | 0 |
| failed | 0 |
| screen-only | 0 |
| open (not started) | 169 |

`MODULE_TRACKER.csv` matches these counts (199 rows: 30 tested, 169 open). It is built from the cards by `scripts\build_module_tracker.py` (`python -I scripts\build_module_tracker.py`); never edit it by hand.

Time over three sittings: working 79 + 64 + 87 = 230 min, waiting 56 + 40 + 45 = 141 min (task minutes from the cards).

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
