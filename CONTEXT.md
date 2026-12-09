# CONTEXT: full memory of the FSCR work

Read this first in every session. Sections 9, 11, 12 updated 2026-12-09 on the PC (colleague sync 12, Project Financial Management; client demo work kept out of git). Before: 2026-12-07 (Receivables sittings 4 to 7, AB; root README/AGENTS/INDEX, sourcing rename). Plain words. "unconfirmed" = not confirmed from files. "per Abdullah" = stated by Abdullah, not found in a file. Last full rewrite: 2026-11-23 on the PC (DESKTOP-TJ1S90V). Sections 8, 9, 11, 12 updated 2026-12-02 (after the General Ledger colleague sync) on the PC, again 2026-12-02 evening on the PC (Fixed Assets sitting 1, colleague sync 3), and again 2026-12-02 on the Linux laptop (Maintenance sitting 1); sections 8, 9, 11, 12 again 2026-12-03 on the PC (Manufacturing sitting 1, then Cost Management sitting 1), and again 2026-12-03 on the PC (Cost Management sittings 2 and 3); sections 8, 9, 12 again 2026-12-03 on the PC (colleague sync 4, General Ledger), and again (colleague sync 5, Receivables).

---

## 1. Who and what

- **Abdullah Butt**: QA engineer at GoSaaS / Argano, Lahore. FSCR point person and acting PM (per Abdullah). Initials **AB**.
- The work: evaluating **Oracle's FSCR toolkit** (`https://github.com/oracle/fscr`, commit `2801695` "FSCR 26D Release") with about 16 colleagues, one tracker module each.
- **Pack** = the official FSCR repo + our kit (`fscr-main\fscr-module-test-pack\`, zip `fscr-main\fscr-module-test-pack_v3.zip`). Kit files: `module-test-kit\`, `work\`, `evidence\`, `project\`, `CHANGES.md`, `CLAUDE.md`, `SETUP.md`, `README_PACK.md`, `PACK_VERSION.txt`, `check_boss_scope.md`.
- Oracle test pod: **ETIA-TEST**.

## 2. Folder map (repo root = `E:\GoSaaS\Configuration Automation v2.1` on the PC)

| Path | What it is | In git? |
|---|---|---|
| `CONTEXT.md`, `README.md`, `SYNC_RULES.md`, `CHANGELOG.md`, `BIG_FILES.md`, `LAPTOP_SETUP.md`, `HANDOFF_RESULT.md` | memory and sync files | yes |
| `_patches\` | our one code fix to an Oracle file + `fusionEnv.properties.example` | yes |
| `fscr-access-requirements.md` | what a new person's Oracle account needs on ETIA-TEST | yes |
| `fscr-signin-values.txt` | **secret**: environment, Fusion URL, OAuth client ID, sign-in steps. Shared by Abdullah one person at a time | **no** (template `fscr-signin-values.txt.example`) |
| `gaps-filled\` | gap-fill work: `README.md`, `gap_index.csv` (935 gaps), `gap_progress.tsv`, `rebuild_index.py`, `GAPS_PLAN.md`, `PEOPLE_PROMPT.md`, `BATCH1_PART1..3_RESULT.md`, `SETUP_RESULT.md`, `batch1_export_check.csv`, one folder per module (`common-features\`, `general-ledger\`, `receivables\`) with one folder per task (`SKILL.md`, `STATUS.md`, `CHANGELOG.md`, `scripts\`), `evidence\batch-01\`, `_drive_ready\gaps-filled\` (empty folder tree, for the Drive upload) | yes |
| `_fscr_run_38_cold_test\` | Run 38 report: cold test of the module test pack (`REPORT.md`, `tracker_row.md`, `images\`) | yes |
| `Configuration Automation\` | our separate tool (Oct–Nov 2026): sets up Oracle Order Management from one Excel workbook through a local page (`start.cmd`, http://127.0.0.1:8765). `CLAUDE.md`, `ARCHITECTURE_OVERVIEW.md`, one folder per object, `common\`, `_frozen\`, `page\` | yes, except `.env`, `.session\` (secrets) and page logs/cache. Has its own `.gitignore` |
| `fscr-main\` | our FSCR work folder (not a git repo by itself) | partly |
| `fscr-main\FSCR_Full_Context.md`, `FSCR_Run_Facts.md`, `FSCR_Creation_Tokens.md`, `FSCR_Creation_Tokens_calls.csv`, `RECEIVABLES_MODULES_PLAN.md` | context notes, run facts, token counts | yes |
| `fscr-main\_fscr_run_*\` | one folder per run (section 3) | yes, except the Oracle repo copy inside |
| `fscr-main\_fscr_spec\` | specs: AutoInvoice grouping rules, receivables payment terms, transaction sources/types, dependency map, route audit | yes |
| `fscr-main\_fscr_evidence_pack\` | evidence pack: `INDEX.md`, `LIFECYCLE.md`, coverage, gap fills, procurement, purchasing, ripple test, runs, screenshots | yes |
| `fscr-main\_evidence_upload\` | upload-ready evidence: Common Features, Procurement, Sourcing and Supplier Management | yes |
| `fscr-main\_fscr_all_module_counts\` | per-module counts (`REPORT.md`, `module_totals.csv`) | yes |
| `fscr-main\_gap_fills\` | older place of the first 2 gap skills (journal categories, alternate name mapping rules) | yes |
| `fscr-main\fscr-module-test-pack\` | the pack (kit files tracked; Oracle part ignored) | kit only |
| `fscr-main\fscr-module-test-pack_v3.zip` | latest pack zip (26.7 MB) | yes |
| `fscr-main\fscr-main\` | baseline Oracle copy used by runs 1–22 (+ project `draft-impl-project-20261028`) | no (restore: clone oracle/fscr at 2801695 + `_patches\`) |
| `fscr-official-clone\` | clean git clone of oracle/fscr at 2801695 | no |
| Outside the repo: `E:\GoSaaS\FSCR_INVENTORY\` | the 2026-11-23 inventory (`INVENTORY.md`, CSVs) that the git rules came from | no |
| Outside the repo: `E:\GoSaaS\gw\r37\` | work folder of Run 37 (index scripts, times) | no |

## 3. How we work

**Sign-in (FSCR to ETIA-TEST):** ask Claude "Set up sign-in from the sign-in file…" (it reads `fscr-signin-values.txt`; values are never typed into chat). FSCR's listener waits on port **8765**. Fallback: if the browser cannot reach the listener, paste the full address `http://127.0.0.1:8765/oauth/callback?code=...` back to Claude together with your initials within **5 minutes**. Claude Desktop must be linked to the computer. On Linux, Claude Code installs with `curl -fsSL https://claude.ai/install.sh | bash`. The sign-in lasts about an hour; an expired sign-in makes REST calls hang (seen in batch 1 and runs 26b/27b). On Windows set `PYTHONUTF8=1` for FSCR scripts.

**Where runs are written:** `fscr-main\_fscr_run_<NN>_<short_name>\` (Run 1 is `_fscr_run_01`). A re-run gets a letter: `_fscr_run_11b_project_intake`, `_fscr_run_26b_skill_test`, `_fscr_run_27b_skill_test`. Demo: `_fscr_run_demo_FSCR_Demo_Sheet_1_Run_Now`. Exception: Run 38 is at the top level, `_fscr_run_38_cold_test\`.

**What a run folder holds:** a report (`RUN_REPORT.md`, `RESULT.md` or `REPORT.md`); results (`ledger.csv`, `mapping.csv`, `plan.csv`, `verify_rows.csv`, `area_counts.csv`, `tracker_row.*`, `*_ETIA-TEST.xlsx`); times (`run_times.txt` or `start_time.txt` / `finish_time.txt`); `scripts\`, `payload(s)\`, `runbook\`, `input\`; `evidence\` (REST/SOAP read-backs, screenshots, saved Oracle doc pages); raw exports (`export_before\`, `export_after\`, `import_result\`, zips); hash lists (`*.md5`). Runs 1–6, 8, 9, 11–22 and the demo also hold a full FSCR copy (`fscr-workNN\`, `fscr-main\` or `repo\`, 70.9 MB, not in git); its `project\<id>\` folder (FSCR's workspace: state, artifacts, exports) is in git.

**Missing run folders:** Run 31 has no folder or file here: **unconfirmed, ask Abdullah**. Runs 26 and 27 exist only as 26b and 27b; the STATUS cards mention "Runs 26a-c" and "27a-c": **unconfirmed where 26a/26c/27a/27c are, ask Abdullah**. Run 37 (37, 37b, 37c, 2026-11-18) has no run folder here; its work folder is `E:\GoSaaS\gw\r37` (outside the repo) and its times are in `gaps-filled\GAPS_PLAN.md`.

## 4. Tracker rules (FSCR Module Test Tracker)

- **34 rows** (modules).
- **Coverage:** a = an FSCR skill or guide exists; b = route only (CSV); c = neither.
- **Missing** = b + c, written as a plain number.
- **Guide rubric** is only defined at 1, 3 and 5.
- **Runbook** = 3 for a complete list with 0 prerequisites.
- **Execution** stays blank when blocked by access or safety (that is not an FSCR fault).
- Tasks with no CSV or API in Oracle are **not scored**, but they **are** counted in Total Tasks and Missing.

## 5. Numbers

From files (`fscr-main\_fscr_all_module_counts\REPORT.md`, `fscr-main\_fscr_run_36_scope_map\REPORT.md`, `gaps-filled\README.md`):
- Tracker rows: **1,842 tasks, 1,138 missing** (882 b, 256 c).
- Whole catalog: **2,616 tasks, 1,768 missing**; 774 tasks belong to no tracker row (630 of the missing are outside the tracker rows).
- Owned rows: **19** (11 ERP, 8 SCM), **935 missing** (749 b, 186 c). Security has no gap rows.
- Unowned: HCM (10 rows), Logistics (2), PLM (3).
- Test status (per Abdullah): **11 completed, 3 in progress** (Fixed Assets, Revenue, Order Management), **5 not started** (Payables, Cash, Expenses, PFM, Maintenance).

## 6. Owners (per Abdullah)

| Module | Owner |
|---|---|
| Common Features, Procurement, Sourcing | Abdullah Butt |
| Security | Younas Yaqub |
| General Ledger | Sufian Shafi |
| Payables | Aleeza Khan |
| Receivables | Ahmed Mujtaba |
| Cash Management | Ammar Varaich |
| Fixed Assets | Zujaja Ali |
| Expenses | Maruf Mehdi |
| Revenue Management | Ahsan Rehman |
| Project Financial Management (PFM) | Ahsan Ahmed |
| Purchasing | Muhammad Zaid |
| Inventory | Hussain Faiz |
| Order Management | Amna Kashif |
| Manufacturing | Hassan Ashfaq |
| Cost Management | Hamna Ahsan |
| Supply Planning | Imtenan Raashid |
| Maintenance | Asif Jahangir |

Open: owners for HCM, Logistics and PLM; how to split the big modules (PFM, GL, Common Features), which is Abdullah's decision; Imtenan's agreement.

## 7. Gap-filling method

1. Export the task from ETIA-TEST (read-only).
2. Write a generic `SKILL.md`.
3. Load a `GAPFILL_<INITIALS>_P<part>_` test record on ETIA-TEST (FSM CSV or REST). (Batch 1 used plain `GAPFILL_`, batch 2 `GAPFILL_AB_`; runs 24–27 used `FSCRT_`.)
4. Read it back.
5. Run a fresh sub-agent test using only the task name + `SKILL.md`.
6. Write the `STATUS.md` card.
- Skip screen-only tasks (listed in each module's `screen-only.csv`).
- Batches of 5, easy first.
- Log working minutes and waiting minutes separately (sign-in is not counted in any task).

**STATUS.md keys, in this order:** `task_code, task_name, module, status (tested|written|failed), filled_by, date, minutes_to_write, minutes_to_test, waiting_minutes, fresh_claude_pass, route, depends_on, test_records, notes`. Optional last key: `retest_after_wording_fix`.

## 8. Index rule

`gaps-filled\gap_index.csv` is **built, never hand-edited**. Run `python rebuild_index.py` in `gaps-filled\`: it reads every `STATUS.md`, updates `gap_index.csv` and writes `gap_progress.tsv` (standard library only; keeps CRLF). Expected now (2026-12-03, after colleague sync 5, Receivables batches 05-06): **935 rows, 385 tested, 42 written, 100 screen-only, 408 open**; after colleague sync 4 (GL): 377 tested, 42 written, 416 open; after Cost Management sitting 3: 374 tested, 40 written, 100 screen-only, 421 open; after Cost Management sitting 1: 361 tested, 38 written, 98 screen-only; after Manufacturing: 351 tested (colleague syncs and Fixed Assets added since 2026-12-02); after Maintenance (2026-12-02): 293 tested, 29 written, 98 screen-only, 19 failed; before Maintenance (2026-12-01): 282 tested, 27 written, 96 screen-only, 19 failed (PFM 30 tested; GL 25 tested after the 2026-12-02 sync) (failed cards count as open in the index; Procurement 19 / 3 / 3, 1 open; Sourcing 21 / 0 / 3, 2 failed shown as open). Screen-only tasks are listed in each module's `screen-only.csv` and on their own cards.

## 9. What is done

### Gaps filled (from the 44 STATUS.md cards, 2026-11-24)

**44 tested** in total: Common Features **42**, General Ledger **1**, Receivables **1**. Each passed a fresh Claude test on its final wording (no `retest_after_wording_fix` is pending). **0 failed**: the 4 tax chain gaps were fixed on 2026-11-24 (below). All filled by AB. Routes: FSM CSV for all but alternate name mapping rules (REST); Tax Exemptions uses CRM REST for its prerequisite customer + tax profile, then FSM CSV. Per-module open gaps and hour estimates: `gaps-filled\MODULE_ESTIMATES.tsv` (891 open, 185 likely screen-only, 706 CSV/API, about 118 to 294 hours).

| Batch | Date | Result | Report |
|---|---|---|---|
| runs 24-27 | 2026-11-15/16 | 2 tested: Journal Categories (GL), Alternate Name Mapping Rules (Receivables) | run folders 24, 25, 26b, 27b |
| batch 1 | 2026-11-20 | 10 of 10 tested (Common Features) | `gaps-filled\BATCH1_PART1..3_RESULT.md` |
| batch 1 re-test | 2026-11-24 | all 10 re-test cards pass (8 batch 1 Common Features + the 2 older skills); journal categories and alternate name mapping skills fixed and now **portable** (no `fscr-main\_gap_fills\` paths, no ETIA-TEST names) | `gaps-filled\RETEST_BATCH1_RESULT.md` |
| batch 2 | 2026-11-23 | **9 of 10** tested; Tax Zone Types failed | `gaps-filled\BATCH2_PLAN.md`, `BATCH2_PART1..3_RESULT.md` |
| batch 3 | 2026-11-23/24 | **7 of 10** tested; Tax Statuses, Tax Rates, Tax Rules failed | `gaps-filled\BATCH3_PLAN.md`, `BATCH3_PART1..3_RESULT.md` |
| batch taxfix | 2026-11-24 | Tax Statuses, Rates, Rules now **tested**; new Step 7 in Manage Tax Regimes (GCO option row) tested; Zone Types still failed | `gaps-filled\BATCH_TAXFIX_RESULT.md` |
| batch taxfix2 | 2026-11-24 | Tax Zone Types now **tested** (who columns fix); new helper `zone_type_rows.py` | `gaps-filled\BATCH_TAXFIX2_RESULT.md` |
| batch 4 | 2026-11-24 | **11 of 12** tested (profile options, ATK values, attachment entities, 3 fiscal classifications, note type mapping, party tax profiles, tax exceptions, location of final discharge); Tax Exemptions failed | `gaps-filled\BATCH4_PLAN.md`, `BATCH4_PART1..3_RESULT.md` |
| batch 4 fix | 2026-11-24 | Tax Exemptions now **tested** (test customer + THIRD_PARTY tax profile by CRM REST); Party Tax Profiles Step 3 wording fixed and re-tested | `gaps-filled\BATCH4_FIX_RESULT.md` |
| batches 05+06 | 2026-11-25 | **6 tested** (Search Legal Entities, Search Legal Reporting Units, View Accounting Configuration Summary, View Service Clients, Manage Data Access Sets, Manage Daily Rates), **4 written** (unsafe: Search / CRM BU profile options, Map Reports to Work Areas, Country Default Controls) | `gaps-filled\common-features\BATCH_05_RESULT.md`, `BATCH_06_RESULT.md` |
| batches 07+08 | 2026-11-25 | **6 tested** (Account Hierarchy Labels, Tree Labels, Trees and Tree Versions, Account Hierarchies, Tree Structures, Ledger Document Sequences), **4 written** (unsafe: Legal Entity Tax Profiles, Configuration Owner Tax Options, Intercompany Exceptions, LRU Tax Profiles); all 49 "neither" tasks checked: none has an FSM CSV | `gaps-filled\common-features\BATCH_07_RESULT.md`, `BATCH_08_RESULT.md` |
| Procurement sitting 1 + continuation | 2026-11-25 | **9 tested** (Special Handling Types, Contract Line Types, Contract Clause Types, Contract Terms Value Sets, Contract and Procurement System Integrations, Purchasing Profile Options, Clause Import XML File Location, Collaboration Messaging Configuration, Channel Settings; last 3 as test-and-restore), **1 written** (unsafe: Electronic Signature) | `gaps-filled\procurement\BATCH_01_RESULT.md`, `BATCH_02_RESULT.md`, `MODULE_RESULT.md` |
| Procurement sitting 2 | 2026-11-25 | **4 tested** (Compliance Checklist Sections, Questions, Templates; B2B Configuration by REST), **3 written** (unsafe: Configure Procurement Business Function, Supplier Contract Management BF Properties, Contract Terms DFF), **2 screen-only** (Collaboration Messaging DVM, SSP Messages) | `gaps-filled\procurement\BATCH_03_RESULT.md`, `BATCH_04_RESULT.md` |
| batches 09+10 | 2026-11-25 | **4 tested** (Tax Registrations by REST, Legal Document Sequences, BU Document Sequences, Billing Extensions), **6 written** (unsafe: Partner Organizations, Create Implementation Users, Import Worker Users, Data Access for Users, BU and Reference Data Set Data Access for Users), **4 screen-only** (3 message tasks, Cross-Validation Rules) | `gaps-filled\common-features\BATCH_09_RESULT.md`, `BATCH_10_RESULT.md` |
| batches 11+12 | 2026-11-25 | **10 tested** under the new rule "a new prefix record nobody uses is not unsafe": re-opened from written Create Implementation Users (FSCR SCIM scripts), Data Access, BU Data Access and Reference Data Set Data Access for Users (REST `dataSecurities` on our own test user), Search Profile Options (USER level); new: Invoice and Revenue Method Billing Extension Assignments, custom ESS job LOV sources (FSCM, CRM, HCM); **3 screen-only** (Languages, Territories, Time Zones) | `gaps-filled\common-features\BATCH_11_RESULT.md`, `BATCH_12_RESULT.md` |
| batch 13 | 2026-11-25/26 | **4 tested** (Country Default Controls re-opened: rows for unused countries AQ/BV/HM, every default N; Set Help Options and Enable Click to Dial / Configure Guided Learning by test-and-restore), **1 screen-only** (Manage Help Content: CSV cannot create a new topic, retried with a round trip and 3 more tries; failed until 2026-11-26) | `gaps-filled\common-features\BATCH_13_RESULT.md` |
| batches 14+15 | 2026-11-26 | **9 tested, 1 failed** (sitting 6). Batch 14, test legal entity chain (`GAPFILL_AB_B14_LE1/LE2F/LE3R`, new prerequisite skill `test-legal-entity`): Legal Entity Tax Profiles, LRU Tax Profiles, Configuration Owner Tax Options (re-opened from written-unsafe), LE and LRU Financial Information. Batch 15 (new prerequisite skill `test-business-unit`): Associated Business Entities, Set Assignments for Set Determinant Type, Segment Value Security Rules, Chart of Accounts Configurations; **Application Tax Options failed** (row not tied to the named business unit) | `gaps-filled\common-features\BATCH_14_RESULT.md`, `BATCH_15_RESULT.md` |
| batches 16+17 | 2026-11-26 | **7 tested** (Project Process Configurator, Applications Core DFFs, Tax Authority Profiles Brazil, Data Roles, LE Configurator DFF, Resource Note DFFs, CoA Sync with DRM), 1 written unsafe (Archive and Purge), **2 failed** (Italy, China: export access denied) | `BATCH_16_RESULT.md`, `BATCH_17_RESULT.md` |
| screen-only audit + verification | 2026-11-26 | read only: of 40 screen-only from sitting 7, 29 confirmed with proof on own cards, rest set back to open; Application Tax Options failed | `common-features\SCREEN_ONLY_AUDIT.md` |
| batches 18+19 | 2026-11-26 | read only: 9 proven screen-only, 1 written unsafe (Avalara indirect tax), Import Worker Users and Partner Organizations re-judged (safe way) | `BATCH_18_RESULT.md`, `BATCH_19_RESULT.md` |
| batches 20+21 | 2026-11-26 | **3 tested** (Resource Org Members and Hierarchies, Import Worker Users), 4 written unsafe (Revoke Data Role, Jurisdiction Rates Upload, Geography Loader, Project User-Defined Rules), 1 failed (Partner Organizations), 1 screen-only (Help Text Admin Duty) | `BATCH_20_RESULT.md`, `BATCH_21_RESULT.md` |
| batches 22+23 | 2026-11-26 | **3 tested** (Internal Resource Orgs, Data Role for Implementation Users, Tax Box Allocation Rules), 3 written unsafe (2 Thomson Reuters, Publish Account Hierarchies), 2 screen-only (Guided Journeys, Resource Teams), **2 failed** (Manage Messages, Applications Core Messages: job name not published) | `BATCH_22_RESULT.md`, `BATCH_23_RESULT.md` |
| batches 24+25 | 2026-11-27 | **1 tested** (Establish Enterprise Structures: draft only, never loaded), 4 written unsafe (Geography Interface Data, Tax Geographies, Cross-Validation Rules, Associated Balancing Segments), 1 failed (Messages for GL). **Common Features: 0 open** | `BATCH_24_RESULT.md`, `BATCH_25_RESULT.md` |
| Procurement sitting 4 (batches 06+07) | 2026-11-27 | **5 tested** (Requisition + Purchasing Document Approvals by REST, disabled pending rules; re-opened from written: Contract Terms DFF, Configure Procurement BF, Supplier Contract BF Properties on own test units), 3 written unsafe (Work Confirmation + Intake Request Approvals: POR-2011627; Electronic Signature), 1 screen-only (Task Configurations). **Procurement: only the demo reserve open** | `procurement\BATCH_06_RESULT.md`, `BATCH_07_RESULT.md` |

**Since Sourcing sittings 1 to 3 (batches 01 to 06, 2026-11-27/28):** Sourcing and Supplier Management is **finished**: of 26, **21 tested, 0 written, 2 failed, 3 screen-only, 0 open** (`sourcing-supplier-mgmt\MODULE_RESULT.md`). Sitting 3 (batches 05+06): Negotiation Approvals and Award Approvals tested by REST `approvalRules` (tasks upgraded from BPM, Procurement helper `approval_rule.py` unchanged; disabled pending rules `GAPFILL_AB_S5_NA1/NA2F`, `AA1/AA2F`); Upload Supplier Import File and Load Supplier Interface tested by FBDI through REST `erpintegrations` `importBulkData` (new helper `sourcing-supplier-mgmt\scripts\supplier_fbdi.py`; 8 PROSPECTIVE suppliers `GAPFILL_AB_S5_SUP1..SUP8R`, numbers 12333 to 12340, each with its own batch id); Sourcing Messages and Supplier Qualification Messages **failed** (same blocker as the Common Features messages tasks). All 19 modules: **177 tested, 19 written, 58 screen-only** of 935. Work folder `E:\GoSaaS\gw\src\s3` (outside repo).

**Since Procurement sitting 4 (batches 06 and 07, 2026-11-27):** Procurement is **finished except the demo reserve**: of 26, **19 tested, 3 written (unsafe), 3 screen-only, 0 failed, 1 open** (Manage Freight Terms Lookup, reserved, untouched). All 19 modules: **156 tested, 19 written, 55 screen-only** of 935. New helper `procurement\scripts\approval_rule.py` (one disabled approval rule by REST, ids read live, before/after compare). `procurement\scriptsuild_module_tracker.py` now reads `screen-only` cards and sets skill_written from a real `SKILL.md`. Records: disabled pending approval rules `GAPFILL_AB_B6_RQ1/RQ2F/RQ3R`, `PO1/PO2F/PO3R`; disabled OKC Clause contexts `GAPFILL_AB_B7_CCX1/CCX2F` (segments `CSG1/CSG2F`); Procurement function 110 + procurement configuration on own units `GAPFILL_AB_B15_BU1/BU2F/BU5R`; contract properties on `BU1/BU2F`. Work folder `E:\GoSaaS\gw\proc\s4` (outside repo).

**Since Common Features sittings 7 to 11 (batches 16 to 25, 2026-11-26/27):** Common Features is **finished**: of 148, **95 tested, 15 written, 7 failed, 31 screen-only, 0 open** (`common-features\MODULE_RESULT.md`). All 19 modules: **131 tested, 20 written, 45 screen-only** of 935 (index shows failed as open). The 7 failed: Application Tax Options, Italy and China options (localization privilege), Partner Organizations (owner resource), 3 message tasks (scheduled process job name). Colleague folders Payables, Purchasing and Supply Planning were copied in from the shared Drive (no secrets found); `rebuild_index.py` reads dd/mm/yyyy dates and open cards; `build_module_tracker.py` knows `written-untested` and reads the skill column from real `SKILL.md`. New helpers in `common-features\scripts\`: `dff_context_package.py`, `check_dff_rows.py`, `copy_data_role.py`, `impl_data_role.py`. Dashboard redeployed 2026-11-26. Evidence `common-features\evidence\batch-16..25`.

**Since Common Features sitting 6 (batches 14 and 15, 2026-11-26):** totals now **97 tested, 9 written, 1 failed, 10 screen-only** of 935. Common Features: **81 tested, 5 written, 1 failed, 8 screen-only, 53 open** of 148. New test records: legal entities `GAPFILL_AB_B14_LE1`, `LE2F`, `LE3R` (each with its own main reporting unit and tax profiles), business units `GAPFILL_AB_B15_BU1`, `BU2F`, `BU3`, `BU4F`, `BU5R` (BU3/BU4F/BU5R with location `GoSaaS Location`), associations LE1→BU3, LE2F→BU4F, LE3R→BU5R, reference data sets `GAPFILL_AB_B15_SET1/SET2F/SET3R` (SET assignments `PJF_RATES`→`COMMON`), secured value sets `GAPFILL_AB_B15_SVS1/SVS2F/SVS3R` (value `T1`), policies `GAPFILL_AB_B15_SVP1/SVP2F/SVP3R`. New helpers `common-features\scripts\own_row_package.py` (update ONE own row) and `compare_own_update.py` (PASS only if no other row changed).

**Since Common Features sittings 4 and 5 (batches 11 to 13, 2026-11-25/26):** totals now **88 tested, 12 written, 0 failed, 10 screen-only** of 935. Common Features: **72 tested, 8 written, 0 failed, 8 screen-only, 60 open** of 148. New test records: users `GAPFILL_AB_B11_U1`, `U2F`, `U3R` (example.com mailbox, nobody signs in; U1 and U2F have 3 roles and data access grants), billing methods `GAPFILL_AB_B12_IM2/IM3F/IM4R`, `RM1/RM2F`, LOV sources `GAPFILL_AB_B12_LOV1` to `LOV6F`, country default rows `AQ`, `BV`, `HM`. New helper `common-features\set-help-options\scripts\one_value_package.py`. `rebuild_index.py` and `build_module_tracker.py` now accept a card with status `screen-only`.

**Procurement sitting 3 (2026-11-25, demo task only):** Manage FOB Lookup (`PO_MANAGE_FOB_LOOKUP`) released by AB from the demo reserve and **tested** (own `GAPFILL_AB_B5_FOB1`, re-test `GAPFILL_AB_B5_FOB3R` PASS; fresh round F broke on a network drop before a ProcessId, nothing created, skill rule added). Skill `procurement\manage-fob-lookup`, report `procurement\BATCH_05_RESULT.md`, evidence `evidence\batch-05` (5 PNGs). Freight Terms stays reserved. Totals now **74 tested, 18 written, 0 failed, 6 screen-only**; Procurement 14 / 4 / 2, **6 open**.

**Dashboard (2026-11-25):** new `dashboard\` folder: a public gap dashboard at https://fscr-gap-dashboard.vercel.app (Vercel project `fscr-gap-dashboard`, deployed from this folder, no GitHub). `update.py` builds `data\` from the index; steps in `dashboard\UPDATE_STEPS.md`, number definitions in `dashboard\README.md`. `dashboard\.env.local` (Vercel token) and `.vercel\` are git-ignored.

**Since Procurement sittings 1 and 2 (2026-11-25):** totals now **73 tested, 18 written, 0 failed, 6 screen-only**. Procurement: 13 tested, 4 written (unsafe), 2 screen-only, **7 open** of 26 (2 reserved for a live demo: FOB and Freight Terms lookups, `procurement\DEMO_RESERVE.md`; 5 approval / task-configuration tasks). Sitting 1 was stopped at about 17:30 by the org's monthly Claude spend limit and finished after the reset. Module files: `gaps-filled\procurement\` (`my_gaps.csv`, `MODULE_TRACKER.csv`, `MODULE_RESULT.md`, `screen-only.csv`, 17 skill folders, evidence). New helpers in `procurement\scripts\`: `build_csv_package.py` (`--copy-row`, `--edit-row`), `compare_exports.py`, `lookup_type_row.py`, `build_module_tracker.py`, `read_import_log.py`, `profile_option_row.py`. Records: `GAPFILL_AB_B1_..` to `GAPFILL_AB_B4_..` (see `MODULE_RESULT.md`); 3 shared settings changed and restored (clause XML location, collab messaging parameter, 2 channel setting values).

**Since batches 09+10 (2026-11-25):** totals now **60 tested, 14 written, 0 failed**, plus 4 proven screen-only (`common-features\screen-only.csv`). Common Features: **72 open**. New helper `common-features\scripts\rest_call.py` (runs FSCR's REST client unchanged but shows Oracle's real error text). Records `GAPFILL_AB_B9_..`, `GAPFILL_AB_B10_..` (incl. test customer `GAPFILL_AB_B9_CUST3R`, test doc sequence categories `B9_LC1`, `B9_BC1`, billing extensions `B10_BX2` Invoice, `B10_BX3F` Revenue).

**Since 2026-11-25 (batches 05 to 08):** totals now **56 tested, 8 written (unsafe to test), 0 failed**. Common Features: 54 tested, 8 written, **86 open** of 148. Module summary and per-task list: `gaps-filled\common-features\MODULE_RESULT.md`, `MODULE_TRACKER.csv`, `my_gaps.csv` (built by `common-features\scripts\build_module_tracker.py`). New helpers: `search-legal-entities\scripts\view_record.py` (read-only export viewer), `tree_rows.py`. Records: `GAPFILL_AB_B5_..` to `GAPFILL_AB_B8_..` (see each batch result). The new STATUS cards are in the per-task folders; the table below lists only the first 44. Also made: `gaps-filled\GAP_LEVEL_COUNT.md` (b/c count per module, files only) and `fscr-main\fscr-module-test-pack\evidence\Security\SECURITY_IMPACT.md` (what each of the 6 Security tasks would change, read only; raw reads in `E:\GoSaaS\gw\secimpact`, outside repo).

| Task code | Task | Module | Status | Date | Write / test / wait min |
|---|---|---|---|---|---|
| FND_MANAGE_APPLCORE_STANDARD_LOOKUPS | Manage Applications Core Standard Lookups | Common Features | tested | 2026-11-20 | 11 / 2 / 3 |
| HZ_MANAGE_GEOGRAPHY_LOOKUPS | Manage Geography Lookups | Common Features | tested | 2026-11-20 | 1 / 2 / 1 |
| HZ_MANAGE_RESOURCE_NOTE_TYPE | Manage Resource Note Type | Common Features | tested | 2026-11-20 | 1 / 2 / 1 |
| ORA_ZX_MANAGE_TAX_LOOKUP_CODES | Manage Tax Lookup Codes | Common Features | tested | 2026-11-20 | 4 / 3 / 3 |
| XLE_MANAGE_APPLICATION_LOOKUP | Manage Legal Entity Configurator Lookups | Common Features | tested | 2026-11-20 | 2 / 3 / 2 |
| FND_MANAGE_DOCUMENT_SEQUENCE_CATEGORIES | Manage Document Sequence Categories | Common Features | tested | 2026-11-20 | 4 / 3 / 1 |
| GL_MANAGE_CONVERSION_RATE_TYPES | Manage Conversion Rate Types | Common Features | tested | 2026-11-20 | 2 / 2 / 1 |
| FND_MANAGE_APPLICATIONS_CORE_ATTACHMENT_CATEGORIES | Manage Applications Core Attachment Categories | Common Features | tested | 2026-11-20 | 2 / 3 / 1.5 |
| FND_MANAGE_APPLCORE_VALUE_SETS | Manage Applications Core Value Sets | Common Features | tested | 2026-11-20 | 3 / 3 / 11 |
| GL_MANAGE_TRANSACTION_CALENDARS | Manage Transaction Calendars | Common Features | tested | 2026-11-20 | 3 / 2 / 2.5 |
| FND_MANAGE_APPLICATIONS_CORE_PROFILE_OPTIONS | Manage Applications Core Profile Options | Common Features | tested | 2026-11-23 | 5 / 6 / 2 |
| FND_MANAGE_APPLICATIONS_CORE_ADMINISTRATOR_PROFILE_VALUES | Manage Applications Core Administrator Profile Values | Common Features | tested | 2026-11-23 | 4 / 5 / 2 |
| FND_MANAGE_APPLICATIONS_CORE_PROFILE_CATEGORIES | Manage Applications Core Profile Categories | Common Features | tested | 2026-11-23 | 4 / 6 / 1 |
| FND_MANAGE_PROFILE_CATEGORIES | Manage Profile Categories | Common Features | tested | 2026-11-23 | 2 / 6 / 2 |
| FND_MANAGE_DOCUMENT_SEQUENCES | Manage Document Sequences | Common Features | tested | 2026-11-23 | 5 / 6 / 2 |
| ORA_ZX_MANAGE_WITHHOLDING_TAX_CALENDARS | Manage Withholding Tax Calendars | Common Features | tested | 2026-11-23 | 5 / 4 / 2 |
| ZX_MANAGE_TAX_ZONE_TYPES | Manage Tax Zone Types | Common Features | tested | 2026-11-24 | 24 / 8 / 14 (taxfix2 only) |
| ZX_MANAGE_TAX_REGIMES | Manage Tax Regimes | Common Features | tested | 2026-11-23 | 7 / 6 / 5 |
| ZX_MANAGE_TAX_REPORTING_TYPES | Manage Tax Reporting Types | Common Features | tested | 2026-11-23 | 5 / 5 / 4 |
| ZX_MANAGE_TAX_DETERMINING_FACTOR_SETS | Manage Tax Determining Factor Sets | Common Features | tested | 2026-11-23 | 4 / 4 / 3 |
| ZX_MANAGE_TAXES | Manage Taxes | Common Features | tested | 2026-11-23 | 8 / 9 / 5 |
| ZX_MANAGE_TAX_STATUSES | Manage Tax Statuses | Common Features | tested | 2026-11-24 | 17 / 12 / 24 |
| ORA_ZX_MANAGE_TAX_FORMULAS | Manage Tax Formulas | Common Features | tested | 2026-11-23 | 5 / 5 / 3 |
| ZX_MANAGE_TAX_RATES_AND_TAX_RECOVERY_RATES | Manage Tax Rates and Tax Recovery Rates | Common Features | tested | 2026-11-24 | 12 / 6 / 6 |
| ZX_MANAGE_TAX_JURISDICTIONS | Manage Tax Jurisdictions | Common Features | tested | 2026-11-24 | 12 / 11 / 7 |
| ZX_MANAGE_TAX_CONDITION_SETS | Manage Tax Condition Sets | Common Features | tested | 2026-11-24 | 9 / 6 / 5 |
| ZX_MANAGE_TAX_RULES | Manage Tax Rules | Common Features | tested | 2026-11-24 | 14 / 6 / 11 |
| ZX_MANAGE_PARTY_FISCAL_CLASSIFICATIONS | Manage Party Fiscal Classifications | Common Features | tested | 2026-11-24 | 5 / 8 / 9 |
| ORA_GL_MANAGE_SHORTHAND_ALIASES | Manage Shorthand Aliases | Common Features | tested | 2026-11-24 | 5 / 3 / 9 |
| XLE_MANAGE_LEGAL_AUTHORITIES | Manage Legal Authorities | Common Features | tested | 2026-11-24 | 7 / 7 / 9 |
| XLE_MANAGE_LEGAL_ENITTY_PROFILE_OPTIONS | Manage Legal Entity Configurator Profile Options | Common Features | tested | 2026-11-24 | 4 / 4 / 3 |
| ORA_ZX_MANAGE_TAX_PROFILE_OPTIONS | Manage Tax Profile Options | Common Features | tested | 2026-11-24 | 3 / 3 / 3 |
| ORA_ATK_ADMIN_PROFILE_OPTION_VALUES | Manage Application Toolkit Administrator Profile Values | Common Features | tested | 2026-11-24 | 4 / 3 / 3 |
| FND_MANAGE_APPLICATIONS_CORE_ATTACHMENT_ENTITIES | Manage Applications Core Attachment Entities | Common Features | tested | 2026-11-24 | 6 / 3 / 5 |
| ZX_MANAGE_TRANSACTION_FISCAL_CLASSIFICATIONS | Manage Transaction Fiscal Classifications | Common Features | tested | 2026-11-24 | 8 / 13 / 9 |
| ORA_ZX_MANAGE_TRANSACTION_BASED_FISCAL_CLASSIFICATIONS | Manage Transaction-Based Fiscal Classifications | Common Features | tested | 2026-11-24 | 4 / 7 / 6 |
| ORA_ZX_MANAGE_PRODUCT_BASED_FISCAL_CLASSIFICATIONS | Manage Product-Based Fiscal Classifications | Common Features | tested | 2026-11-24 | 3 / 3 / 5 |
| HZ_MANAGE_RESOURCE_NOTE_TYPE_MAPPING | Manage Resource Note Type Mapping | Common Features | tested | 2026-11-24 | 5 / 6 / 2 |
| ORA_ZX_MANAGE_PARTY_TAX_PROFILES | Manage Party Tax Profiles | Common Features | tested | 2026-11-24 | 5 / 8 / 9 |
| ZX_MANAGE_TAX_EXCEPTIONS | Manage Tax Exceptions | Common Features | tested | 2026-11-24 | 4 / 4 / 3 |
| ORA_ZX_MANAGE_LOCATION_FINAL_DISCHARGE | Manage Location of Final Discharge | Common Features | tested | 2026-11-24 | 4 / 6 / 2 |
| ORA_ZX_MANAGE_TAX_EXEMPTIONS | Manage Tax Exemptions | Common Features | tested | 2026-11-24 | 12 / 9 / 7 |
| GL_MANAGE_JOURNAL_CATEGORIES | Manage Journal Categories | General Ledger | tested | 2026-11-15 (re-test 2026-11-24) | unknown / 4 / unknown |
| ORA_MANAGE_ALTERNATE_NAME_MAPPING_RULES | Manage Alternate Name Mapping Rules | Receivables | tested | 2026-11-16 (re-test 2026-11-24) | unknown / 12 / unknown |

**Tax chain fixed (2026-11-24):**
- **Tax Statuses, Rates, Rules:** real cause = the test regime had no **global configuration owner (GCO) option row** (`ORA_ZX_BU_GCO_TAX_SUB.csv`, in the taxes/regimes package). Added as **Step 7 of `manage-tax-regimes`** (fresh test + re-test pass). After that all three imported first try and passed fresh tests. No live tax and no business unit subscription needed.
- **Tax Zone Types:** real cause = `CreatedBy` and `LastUpdatedBy` left empty. Fill them from the export's `SubmittedBy` (helper `manage-tax-zone-types\scripts\zone_type_rows.py`). The taxfix "Oracle defect, needs SR" conclusion was **wrong**; no SR needed.
- Records made: GCO rows on `GAPFILL_AB_TR1`, `TR2F`, `TR3R`; tax `GAPFILL_AB_TF_TX2` (not live); statuses `GAPFILL_AB_TF_ST1/ST2F/ST3R`; rates `GAPFILL_AB_TF_RT1/RT2F`; rules `GAPFILL_AB_TF_RL1/RL2F` (disabled); zone types `GAPFILL_AB_TF_ZT1` (screen, by AB), `GAPFILL_AB_TF2_ZT2..ZT5R`.

**Batch 4 (2026-11-24):** 12 Common Features gaps, all **tested** after the fix. Records: `GAPFILL_AB_P1_..`, `P2_..`, `P3_..` (see each Part result), plus `GAPFILL_AB_B4FIX_CUST1/CUST2F` (test customers with THIRD_PARTY tax profiles, no account site or transactions), exemptions `GAPFILL_AB_B4FIX_EXM1/EXM2F` (on test tax `GAPFILL_AB_P1_TX1`, not live), legal authority `GAPFILL_AB_B4FIX_LA5R`. New helper `manage-transaction-fiscal-classifications\scripts\fiscal_code_rows.py` (writes the 4 code/denorm rows). Work folders `E:\GoSaaS\gw\b4p1..b4p3`, `b4fix` (outside repo). `PEOPLE_PROMPT.md` rewritten: one paste runs all batches of a module without stopping (Opus, sign-in renewal, prerequisites, re-test rule).

**Security re-check (2026-11-24, read only):** `boss_scope` set in the pack's git-ignored `fusionEnv.properties`; BOSS sign-in works. 6 of 6 Security tasks read OK; no load done; Execution stays blank. Blocked by: no `rmc_scope` (tasks 3, 4), no Risk Administrator role (tasks 2, 5, 6), and safety approval (tasks 1, 2, 5, 6). Report: `fscr-main\fscr-module-test-pack\evidence\Security\SECURITY_RERUN_RESULT.md`.

**Project Financial Management (2026-12-01, AB, handover first part for owner Ahsan Ahmed):** folder `gaps-filled\project-financial-management` (199 gaps: 171 route only, 28 neither). Sitting 1 (batches 01-02, prefix `GAPFILL_AB_PF1_`/`PF2_`): 10 tested (3 OKC set-enabled contract reasons, project priority values, rate change reasons, award purpose codes, institution contact official types, grants certifications, keywords, reference types). Sitting 2 (batches 03-04, prefix `GAPFILL_AB_PF3_`/`PF4_`): 10 tested (contract contact roles, note types, party roles, relationship types, contract risks; award types, burden cost base types, revenue categories, service types, expenditure categories), all own tests first try, all fresh F PASS, no R re-test. Sitting 3 (batches 05-06, prefix `GAPFILL_AB_PF5_`/`PF6_`): 10 tested (KPI categories, status and trend indicators, deliverable types, issue types; burden cost codes, project class categories, enterprise project and task codes, cross project comparison graph types by REST test-and-restore). Sitting 4 (2026-12-01 evening) did no Oracle work: two sign-ins timed out (nobody finished the browser page) and AB stopped the session; nothing created. Total **30 tested, 0 written, 0 failed, 0 screen-only, 169 open**. Next 10 suggested in `MODULE_RESULT.md` (7 attachment-category tasks, Contract Types, Financial Plan Types, Key Performance Indicators). Work folders `E:\GoSaaS\gw\pfm1`, `pfm2`, `pfm3`, `pfm4` (outside git; pfm4 holds only two sign-in logs and helper copies).

### Procurement: Freight Terms demo (AB, 2026-12-08, PC)

Manage Freight Terms Lookup (`PO_MANAGE_FREIGHT_TERM_LOOKUP`) was filled live for the demo and is **tested**. Own test `GAPFILL_AB_DEMO_FRT1` (ProcessId 100004743603090); fresh Sonnet test PASS with `GAPFILL_AB_DEMO_FRT1F` (ProcessId 100004743605480), read back by REST and second export. Skill `procurement\manage-freight-terms-lookup`, `procurement\DEMO_RESULT.md`, evidence `procurement\evidenceatch-08`. Procurement is now **20 tested, 3 written, 3 screen-only, 0 open** of 26. Index: 1,326 tasks, 1,039 can work, 287 cannot yet. Demo times were not recorded (write time unknown).

### Maintenance (AB, sitting 1, 2026-12-02, Linux laptop)

All **15** Maintenance gaps judged in one sitting, prefix `GAPFILL_AB_M1_`: **11 tested** (failure sets, asset group rules, work areas, resources, lookups, work centers, resource instances, value sets, descriptive flexfields, import assets, upload asset data), **2 written** (unsafe: organization relationships, asset maintenance parameters), **2 screen-only** (download asset import template, load interface file for asset import), 0 failed, 0 open. Reports: `gaps-filled\maintenance\BATCH_01..03_RESULT.md`, `MODULE_RESULT.md`, `MODULE_TRACKER.csv`. Owner Asif Jahangir can continue from the folder. Work folder (exports, logs) outside the repo: `/home/abdullahbutt/FSCR/gwmaintenance`.

### Manufacturing (AB, sitting 1, 2026-12-03, PC; owner Hassan Ashfaq had not started)

All **5** Manufacturing gaps filled in one batch, prefix `GAPFILL_AB_MF1_` (fresh-test plants `GAPFILL_AB_MF_`): **5 tested**, 0 written, 0 failed, 0 screen-only, 0 open. Production Value Sets (FSM CSV), Smart Operations Configurations (new workstation reason code by FSM CSV), Intercompany and Contract Manufacturing Suppliers (REST `suppliers` + address), Manufacturing Plant Data Access for Users (REST `dataSecurities` on own test users), Associate Supplier with Contract Manufacturing Plant (own plants by `INV_MANAGE_INVENTORY_ORGANIZATIONS` CSV + REST `invOrgParameters` PATCH). Folder `gaps-filled\manufacturing` (my_gaps.csv, MODULE_TRACKER.csv, BATCH_01_RESULT.md, MODULE_RESULT.md, evidence batch-01, scripts incl. new `plant_row.py`). Work folder `E:\GoSaaS\gw\mfg` (outside the repo).

### Cost Management (AB, sitting 1, 2026-12-03, PC; owner Hamna Ahsan had not started)

30 gaps (27 route only, 3 neither; no `coverage.csv`, the gap index gave the tasks). Sitting 1 (batches 01 and 02, prefix `GAPFILL_AB_CM1_` / `CM2_`): **10 tested**, 0 written, 0 failed, 0 screen-only, **20 open**. All by FSM CSV with before/after export compare: Cost Elements, Cost Analysis Groups, Charge Names, Landed Cost Reference Types, Default Expenditure Types Lookups (SCM common user lookups), Cost Books, Valuation Structures, Routes, Overhead Cost Element Groups (own cost element, the account's one granted cost organization; v1.0.1 wording fix, R PASS), Cost Profiles (own valuation structure). The 10 skills come from one template (generator kept in the work folder). New helper `cost-management\scripts\cost_org_access.py`. Folder `gaps-filled\cost-management` (my_gaps.csv, MODULE_TRACKER.csv, BATCH_01/02_RESULT.md, MODULE_RESULT.md with the next 20 in order, evidence batch-01/02). Work folder `E:\GoSaaS\gw\cost` (outside the repo).

Sitting 2 (batches 03 and 04, prefix `GAPFILL_AB_CM3_` / `CM4_`): **9 tested**, 1 written (unsafe). Tested: cost component mappings, overhead expense pools, SCFO qualifiers, transfer pricing rules, documentation and accounting rule sets, project type cost exclusions (own project types), cost organizations (own `GAPFILL_AB_CM4_CO1` on own test legal entity), cost org data access (REST `dataSecurities`, own test users), project attribute defaults (own project-tracked orgs). Written (unsafe): default expenditure types (4 seeded shared rows). New helpers `ta_rule_set_rows.py`, `project_plant_row.py`.

Sitting 3 (batches 05 and 06, prefix `GAPFILL_AB_CM5_` / `CM6_`): **4 tested** (valuation units, item cost profiles, default cost profiles on own empty categories, drop ship financial flows as DRAFT), 1 written (unsafe: FOS system options, one global row), **2 failed** after 3 tries with cause (cost organization relationships, shipment financial flows), 2 screen-only (Import Customers, Cost Management Quick Setup; proof on cards, `screen-only.csv`), **1 open** (profit center BU party relationship, 1 try, 2 left). Module total: **23 tested, 2 written, 2 failed, 2 screen-only, 1 open of 30**.

### Revenue Management (AB, sittings 1 and 2, 2026-12-03, PC; owner Ahsan Rehman had not started)

All **22** gaps judged: **18 tested, 2 failed, 1 written (unsafe), 1 screen-only, 0 open**. Sitting 1 (prefix `GAPFILL_AB_RV1_`..`RV3_`): 11 tested (lookups, note types, note type mapping, note and module DFFs, source document types, pricing dimension value sets, effective periods, structures, bands, exclusion rule groups). Sitting 2 (batches 04-06, `RV4_`/`RV5_`): 7 tested (item groups, contract identification rules, performance obligation identification rules, implied performance obligation templates, performance satisfaction plans = AR_ACCOUNTING_RULE package, additional satisfaction event rules, pricing dimension assignments; each fresh F PASS), 2 failed after 3 tries (Performance Obligation Templates, Standalone Selling Price Profiles: empty exports, coded lookups unreadable by REST, Oracle names no column; next step = one record made on the screen, export, copy its row), 1 written unsafe (System Options: one global row), 1 screen-only (EBS Receivables options for coexistence, proof on card). Folder `gaps-filled
evenue-management` (my_gaps.csv, MODULE_TRACKER.csv, BATCH_01-06_RESULT.md, MODULE_RESULT.md, screen-only.csv, evidence). Work folder `E:\GoSaaS\gw\rev` (outside the repo). Committed `cc9e162`.

### Order Management colleague sync 6 (2026-12-03, PC)

Newer folder from Drive (`order-management (1)`, renamed; old copy deleted by AB on purpose): 47 new files, 9 changed, 0 removed; scan clean. By cards: 18 tested, 7 written, 1 failed, 9 screen-only (rows in `screen-only.csv`, no cards), 0 open (before: 17 / 2 / 1 / 9 / 6 open). Committed `5e6c780`. Index now 404 tested, 48 written, 101 screen-only. Dashboard not updated.


### Project Financial Management colleague sync 7 (2026-12-03, PC)

Newer folder from Drive (`project-financial-mgmt`, renamed to `project-financial-management`; old copy deleted on the PC): 266 new files, 4 changed, 0 removed; scan clean except real names in `MODULE_RESULT.md` line 3 (owner note, left as is). By cards: 60 tested (30 AB, 30 AA), 139 open (before 30 / 169). Committed `321df68`. Index now 434 tested, 48 written, 101 screen-only, 352 open. Dashboard not updated.

### Payables colleague sync 8 (2026-12-03, PC)

Payables (AK) updated in place (batches 03-04: 10 new skill folders, 2 batch results, evidence, 1 script; tracker, MODULE_RESULT, my_gaps changed; 0 removed). Scan clean; the first name Abdullah appears in two notes for him, left as is. By cards: 18 tested, 1 written, 1 failed, 7 screen-only, 13 open (before 9 tested, 23 open). Committed `38f94fa`. Index now 443 tested, 49 written, 101 screen-only, 342 open. Dashboard not updated.

### General Ledger colleague sync 9 (2026-12-03, PC)

General Ledger (SS, batch 10) copied in place: new skill folders, evidence batch-08 to 10, BATCH_10_RESULT.md; MODULE_RESULT, MODULE_TRACKER and screen-only.csv changed; 0 removed. Scan clean (the `token` hits are only the `--token-cache` flag). By cards: 41 tested, 13 written, 35 screen-only, 66 open (was 28, 7, 34, 86). Index rebuilt: 456 tested, 55 written, 102 screen-only, 322 open of 935. Left as is (colleague files): `cross-validation-rules` card has no `depends_on`; `GL_MANAGE_JOURNAL_CATEGORIES` has 2 cards. Commit `16b8e56`. Dashboard updated the same evening (see section 12).

### Inventory Management (AB, sittings 6 to 8, 2026-12-06 and 2026-12-07, PC; owner Hussain Faiz did 45 tasks first)

Prefix `GAPFILL_AB_`, own test organizations `GAPFILL_AB_IN6_O1` to `O7` (made by `plant_row.py`), batches 10 to 15. Sitting 6: 11 tested, 1 failed (flexfields x5 as new disabled contexts, subinventories, intersubinventory, receiving and shipping parameters, expired lot association, inventory org data access). Sitting 7: 8 tested (business events, electronic signature, interorganization network O1 -> O2, customer association, lot/serial mapping, two document output preferences, attribute configuration). Sitting 8: 4 tested, 1 written: the failed Source Organization retried and tested (cause: a shipping network source -> destination is needed), Account Alias and Locator key flexfields (new disabled structure + segment, no deployment), Copy Inventory Organizations (copy of an own organization; subinventories not copied); Fixed Asset Books written unsafe (uses up a permanent slot: no book, needs FA System Controls). **Module finished: 68 tested, 1 written, 4 screen-only, 0 failed, 0 open of 73.** Index after sitting 8: 935 rows, 537 tested, 56 written, 106 screen-only, 236 open.

### Root starting point and rename (2026-12-07, PC)
- New at the repo root: `README.md` (rewritten, no names), `AGENTS.md` (rules for any AI agent), `CLAUDE.md` (AGENTS pointer on top, team section kept below), `INDEX.md` and `index.json` (all 1,326 tasks: 1,020 can work, 306 cannot work yet; `detail` field keeps oracle-delivered 391, tested 562, written 67, failed 43, screen-only 108, open 155), `drive_top_level\` (`README.md`, `INDEX.md` for the top FSCR folder on Drive; Oracle skill links there point into `Pack/fscr-module-test-pack/`, i.e. the unzipped pack zip).
- `gaps-filled\rebuild_index.py` now also writes those files on every run (Oracle tasks from `fscr-main\_fscr_run_36_scope_map\module_scope_map.csv`, level a, Security left out). Notes are cleaned of addresses, environment and people's names (names read at run time from section 6 of this file).
- `prompts\`: 36 prompt copies from `fscr_prompts.zip` with placeholders (96 replacements; one file renamed to `GL_CHECK_FOR_OWNER_PROMPT.md`) + `README.md`; the zip stays local and is ignored.
- `gaps-filled\sourcing` renamed to `gaps-filled\sourcing-supplier-mgmt` (git mv, same name as on Drive; 132 path references updated; evidence snapshots left as recorded; counts unchanged). Commit 4ea7c9d.

### Colleague sync 12: Project Financial Management (AA, sittings 9 to 11, 2026-12-08, PC)

AA's newer Drive folder was dropped in place. AA reused batch numbers 17 to 20: AB's `BATCH_17..20_RESULT.md` were restored, AA's kept as `BATCH_17..20_RESULT_AA.md`. Newer AA cards (2026-12-07) replace AB's in `manage-capitalized-interest-rate-schedules` (failed -> tested) and `manage-labor-costing-rules` (AB's files kept as `*_AB_2026-12-05.md`). Milestones had 2 cards (AB `manage-milestones`, AA `manage-project-milestones`): AA's newer one applies, AB's kept as `STATUS_AB_2026-12-05_superseded.md`. AA's newer skill-only copies kept as `SKILL_AA_2026-12-08.md` (invoice formats, requirement statuses; AB's cards still apply). PFM 126 tested, 8 failed, 65 open of 199. Index after the Freight Terms demo: 581 tested, 67 written, 108 screen-only, 42 failed, 137 open of 935.

### Runs (dates = file dates in each run folder)

| Run | Folder | Date | What (from its report title / verdict) |
|---|---|---|### Project Financial Management sitting 10 (AB, 2026-12-05, batch 23)

Judged 7 of the planned 10: **3 tested** (Requirement Statuses = lookup `PJT_REQMT_STATUS`, F and R PASS; Resource Management Implementation Options and Program Options by test-and-restore, values restored, F PASS), **4 failed** with proven cause (3 Configure Project Accounting Business Function tasks and Project Numbering: own business units refused, "no valid legal entity"). 3 planned tasks not started (Project Management Implementation Options, Grants Management BU Options, Billing RBS Intercompany Indicator). PFM now **108 tested, 9 failed, 82 open** of 199. New helpers `run_lookup_std.sh`, `run_tr_csv.sh`; work folder `E:\GoSaaS\gw\pfm10` (outside the repo). Reports `BATCH_23_RESULT.md`, `MODULE_RESULT.md`.

---|
| 01 | `_fscr_run_01` | 2026-11-02/03 | OM and Financials setup on ETIA-TEST: all 24 input records created and read back |
| 02 | `_fscr_run_02_understand` | 2026-11-03 | Test 4: can FSCR read and explain an existing environment |
| 03 | `_fscr_run_03_change` | 2026-11-03 | Test 4b: change existing setup: 5 of 6 changes made and verified |
| 04 | `_fscr_run_04_create16` | 2026-11-03 | Test 1: do the 16 "full create set" skills work |
| 05 | `_fscr_run_05_breadth` | 2026-11-03 | Test 2: breadth of FSCR's other skills |
| 06 | `_fscr_run_06_requirements` | 2026-11-03 | existing configuration + new requirements |
| 07 | `_fscr_run_07_inventory` | 2026-11-04 | FSCR inventory on one page (+ xlsx) |
| 08 | `_fscr_run_08_compare` | 2026-11-04 | best start vs current deployment (automated comparison) |
| 09 | `_fscr_run_09_impact` | 2026-11-04 | impact analysis of a change (read only) |
| demo | `_fscr_run_demo_FSCR_Demo_Sheet_1_Run_Now` | 2026-11-04 | create demo from `FSCR_Demo_Sheet_1_Run_Now.xlsx` |
| 10 | `_fscr_run_10_drive_reference` | 2026-11-05 | human-made reference examples for scoring |
| 11, 11b | `_fscr_run_11_project_intake`, `_fscr_run_11b_project_intake` | 2026-11-05 | project intake from the Twelve SCM SOW |
| 12 | `_fscr_run_12_project_planning` | 2026-11-05 | project planning for Twelve |
| 13 | `_fscr_run_13_twelve_manual_baseline` | 2026-11-05 | Twelve manual planning baseline |
| 14 | `_fscr_run_14_part2_intake` | 2026-11-05 | Part 2 project intake (FSCR + Claude) |
| 15 | `_fscr_run_15_part2_planning` | 2026-11-05 | Part 2 project planning (wave plan xlsx) |
| 16 | `_fscr_run_16_sow_only_wave_plan` | 2026-11-05 | SOW-only wave plan vs the team's final plan |
| 17 | `_fscr_run_17_change_impact_discovery` | 2026-11-09 | change-impact discovery (read only) |
| 18 | `_fscr_run_18_best_subject` | 2026-11-09 | best setup for a change-impact test |
| 19 | `_fscr_run_19_bu_workbook` | 2026-11-09 | business unit workbook |
| 20 | `_fscr_run_20_cross_module_subject` | 2026-11-09 | a setup whose change reaches another module |
| 21 | `_fscr_run_21_calendar_workbook` | 2026-11-09 | accounting calendar workbook |
| 22 | `_fscr_run_22_calendar_change_impact` | 2026-11-09 | calendar change-impact test |
| 23 | `_fscr_run_23_gap_pick` | 2026-11-15 | pick the gaps to fill (read only) |
| 24 | `_fscr_run_24_fill_route_only` | 2026-11-15 | fill a route-only gap (Journal Categories): FILLED |
| 25 | `_fscr_run_25_fill_no_route` | 2026-11-15 | fill a "neither" gap (Alternate Name Mapping Rules, REST): FILLED |
| 26b | `_fscr_run_26b_skill_test` | 2026-11-15 | cold test of the Journal Categories skill: passed with fixes needed |
| 27b | `_fscr_run_27b_skill_test` | 2026-11-16 | cold test of the alternate-name-mapping-rules skill: passed with fixes needed |
| 28 | `_fscr_run_28_token_estimate` | 2026-11-16 | token estimate for runs 24, 25, 26b, 27b |
| 29 | `_fscr_run_29_common_features` | 2026-11-16 | FSCR coverage of Common Features (tracker row) |
| 30 | `_fscr_run_30_common_features_test` | 2026-11-16 | Common Features test: "Mostly" (144 tasks planned, 4 of 6 test tasks created) |
| 31 | none | – | unconfirmed, ask Abdullah |
| 32 | `_fscr_run_32_procurement_coverage` | 2026-11-17 | FSCR coverage of Procurement |
| 33 | `_fscr_run_33_procurement_test` | 2026-11-17 | Procurement test: "Mostly" (60 tasks planned, 2 of 4 loadable loaded) |
| 34 | `_fscr_run_34_sourcing_supplier_test` | 2026-11-17 | Sourcing and Supplier test: "Mostly" (91 planned, 3 of 4 loaded) |
| 35 | `_fscr_run_35_purchasing_test` | 2026-11-17 | Purchasing test: "Mostly" (16 planned, 3 of 5 loaded) |
| 36 | `_fscr_run_36_scope_map` | 2026-11-17 | one FSCR scope map for the Module Test Tracker (2,616 tasks mapped) |
| 37, 37b, 37c | `E:\GoSaaS\gw\r37` (outside repo) | 2026-11-18 | gaps plan batch 1, read-only exports of the 10 batch-1 tasks (see `gaps-filled\GAPS_PLAN.md`) |
| 38 | `_fscr_run_38_cold_test` (top level) | 2026-11-17 | cold test of the module test pack: pass with fixes (27 pack problems fixed in v2) |
| batch 1 | `gaps-filled\BATCH1_PART1..3_RESULT.md` | 2026-11-20 | 10 Common Features gaps filled and fresh-tested |
| setup | `gaps-filled\SETUP_RESULT.md` | 2026-11-20 | STATUS cards, 19-module index (935 rows), `rebuild_index.py` |
| batch 2 | `gaps-filled\BATCH2_PLAN.md`, `BATCH2_PART1..3_RESULT.md` | 2026-11-23 | 10 Common Features gaps: 9 tested, Tax Zone Types failed |
| batch 3 | `gaps-filled\BATCH3_PLAN.md`, `BATCH3_PART1..3_RESULT.md` | 2026-11-23/24 | 10 Common Features gaps: 7 tested, Tax Statuses / Rates / Rules failed |
| batch 1 re-test | `gaps-filled\RETEST_BATCH1_RESULT.md` | 2026-11-24 | 10 re-test cards: 10 pass; 2 older skills made portable |
| batch taxfix | `gaps-filled\BATCH_TAXFIX_RESULT.md` | 2026-11-24 | tax statuses, rates, rules fixed (GCO row); regimes Step 7 |
| batch taxfix2 | `gaps-filled\BATCH_TAXFIX2_RESULT.md` | 2026-11-24 | tax zone types fixed (who columns) |
| batch 4 | `gaps-filled\BATCH4_PLAN.md`, `BATCH4_PART1..3_RESULT.md` | 2026-11-24 | 12 Common Features gaps: 11 tested, Tax Exemptions failed |
| batch 4 fix | `gaps-filled\BATCH4_FIX_RESULT.md` | 2026-11-24 | Tax Exemptions tested (CRM REST customer + profile); Party Tax Profiles wording re-tested |
| batches 09+10 | `gaps-filled\common-features\BATCH_09_RESULT.md`, `BATCH_10_RESULT.md` | 2026-11-25 | 10 Common Features gaps: 4 tested, 6 written (unsafe), plus 4 screen-only |
| batches 11+12 | `gaps-filled\common-features\BATCH_11_RESULT.md`, `BATCH_12_RESULT.md` | 2026-11-25 | 10 Common Features gaps tested (5 re-opened from written), plus 3 screen-only |
| batch 13 | `gaps-filled\common-features\BATCH_13_RESULT.md` | 2026-11-25/26 | 4 Common Features gaps tested, 1 screen-only (help content) |
| batches 14+15 | `gaps-filled\common-features\BATCH_14_RESULT.md`, `BATCH_15_RESULT.md` | 2026-11-26 | 10 Common Features gaps: 9 tested (3 re-opened from written), 1 failed (application tax options) |
| Procurement 3 (demo) | `gaps-filled\procurement\BATCH_05_RESULT.md` | 2026-11-25 | Manage FOB Lookup tested for the demo |
| Procurement 1, 1b, 2 | `gaps-filled\procurement\BATCH_01..04_RESULT.md`, `MODULE_RESULT.md` | 2026-11-25 | 19 Procurement tasks moved: 13 tested, 4 written (unsafe), 2 screen-only |
| Sourcing 1 | `gaps-filled\sourcing-supplier-mgmt\BATCH_01_RESULT.md`, `BATCH_02_RESULT.md` | 2026-11-27 | 10 Sourcing gaps tested (5 lookups, 2 value sets, negotiation styles, attribute lists, qualification areas) |
| Sourcing 2 | `gaps-filled\sourcing-supplier-mgmt\BATCH_03_RESULT.md`, `BATCH_04_RESULT.md`, `MODULE_RESULT.md` | 2026-11-28 | 7 tested (models, 2 DFFs, rule sets, supplier match, qualification controls, create supplier by REST), 3 screen-only; Sourcing 17 tested, 3 screen-only, 6 open |
| Sourcing 3 | `gaps-filled\sourcing-supplier-mgmt\BATCH_05_RESULT.md`, `BATCH_06_RESULT.md`, `MODULE_RESULT.md` | 2026-11-28 | 4 tested (2 negotiation approval tasks by REST, supplier import file upload + load by importBulkData), 2 failed (messages); Sourcing finished: 21 tested, 2 failed, 3 screen-only |
| Expenses 1-4 | `EXPENSES_ASSESSMENT.md` (read-only plan), `gaps-filled\expenses\BATCH_01..07_RESULT.md`, `MODULE_RESULT.md` | 2026-11-30 | Expenses finished: 28 tested, 2 failed (card programs, corporate cards), 3 screen-only, 0 open; prefix `GAPFILL_AB_E<batch>_`, own test units `GAPFILL_AB_B15_BU*` |
| Cash Management 1 | `CASH_MANAGEMENT_ASSESSMENT.md` (read-only plan), `gaps-filled\cash-management\BATCH_01_RESULT.md`, `BATCH_02_RESULT.md`, `MODULE_RESULT.md` | 2026-11-30/12-01 | 10 tested (banks, branches, statement transaction codes, recon matching/tolerance rules and rule sets, lookups, USER profile options, parse rule sets, DFFs), 0 failed, 9 open; prefix `GAPFILL_AB_C<batch>_` |
| Cash Management 2 | `gaps-filled\cash-management\BATCH_03_RESULT.md`, `BATCH_04_RESULT.md`, `MODULE_RESULT.md` | 2026-12-01 | 3 tested (transaction creation rules, cash transaction type mapping, payment instruments), 3 written unsafe (CP transaction grouping, CP options, PCF extraction options), 2 failed (bank accounts: legal entity refused as owner, no data grant; financing programs: REST 403), 1 screen-only (Create Cash Positioning Report). Cash Management finished: 13 tested, 3 written, 2 failed, 1 screen-only, 0 open |
| Colleague sync | `gaps-filled\receivables\` (copied in), `gap_index.csv`, dashboard | 2026-12-01 | Receivables (AM) added: 10 tested by AM + AB's alternate name mapping card = 11 tested, 63 open. All 19 modules: 228 tested, 22 written, 14 failed, 62 screen-only of 935. Dashboard deployed: 641 skills available now of 1326 (391 before) |
| Colleague sync 2 | `gaps-filled\general-ledger\` (copied in), `gap_index.csv`, `dashboard\update.py`, dashboard | 2026-12-02 | General Ledger (SS) added: 25 tested, 5 written, 5 failed, 34 screen-only, 86 open (cards). Scan clean. All 19 modules: 282 tested, 27 written, 19 failed, 96 screen-only, 511 open of 935. Dashboard deployed: 700 skills available now of 1326 |
| Fixed Assets 1 | `gaps-filled\fixed-assets\BATCH_01..04_RESULT.md`, `MODULE_RESULT.md` | 2026-12-02 | Fixed Assets finished in one sitting: 11 tested (bonus rules, ceilings, depreciation methods, FA and lease lookups, FA profile options USER level, FA DFFs, 2 lease DFFs, price indexes, cash generating units), 7 written unsafe (payment increase, property, lease accounting configuration, 3 aliases, distribution sets), 0 failed; prefix `GAPFILL_AB_F<batch>_`; new test user `GAPFILL_AB_B11_U4R` |
| Colleague sync 3 | `gaps-filled\inventory-management\`, `order-management\`, `receivables\` (copied in), `gap_index.csv`, dashboard | 2026-12-02 | Inventory (35 tested, 38 open), Order Management (17 tested, 2 written, 1 failed, 9 screen-only, 6 open; 50 evidence files added, Drive " (1)" copies renamed), Receivables (21 tested, 53 open). Scans clean. All modules: 346 tested, 38 written, 20 failed, 98 screen-only, 433 open of 935. Dashboard deployed: 775 skills available now of 1326 (391 before) |
| Dashboard redesign | `dashboard\` (index, story, technical, `update.py`, `check_pages.py`, README, UPDATE_STEPS), `reports\FSCR_Dashboard_Slides.pptx` | 2026-12-02/03 | Dashboard: three bars with highlighted %, plain-words lines (98 UI only so far, 453 still to be worked on, projection about 520 to 550 by 10 Dec, about 70%, expected finish 21 Dec), stacked bar per module (blue/green/red, gap completion %), module click shows total/Oracle-delivered/filled/remaining, new section "Tasks that need a consultant on screen" (UI only by module, current count, expected 150 to 200, Critical note), trend graph removed, title "FSCR Gap Filling". Deployed, live checks pass. 3-slide deck of the dashboard in `reports\` |
| Manufacturing 1 | `gaps-filled\manufacturing\BATCH_01_RESULT.md`, `MODULE_RESULT.md` | 2026-12-03 | Manufacturing finished in one sitting: 5 tested, 0 open; own test plants, suppliers and users; index 351 tested, 38 written, 98 screen-only of 935 |
| Cost Management 1 | `gaps-filled\cost-management\BATCH_01_RESULT.md`, `BATCH_02_RESULT.md`, `MODULE_RESULT.md` | 2026-12-03 | 10 of 30 tested (cost elements, analysis groups, landed cost charges / reference types / routes, SCM common lookups, cost books, valuation structures, overhead groups, cost profiles), 20 open; index 361 tested, 38 written, 98 screen-only of 935 |
| Cost Management 2 | `gaps-filled\cost-management\BATCH_03_RESULT.md`, `BATCH_04_RESULT.md`, `MODULE_RESULT.md` | 2026-12-03 | 9 tested, 1 written (unsafe); module 19 tested, 1 written, 10 open |
| Cost Management 3 | `gaps-filled\cost-management\BATCH_05_RESULT.md`, `BATCH_06_RESULT.md`, `MODULE_RESULT.md` | 2026-12-03 | 4 tested, 1 written, 2 failed, 2 screen-only, 1 open; module 23 / 2 / 2 / 2 / 1 of 30; index 374 tested, 40 written, 100 screen-only of 935 |
| Security re-check | `fscr-main\fscr-module-test-pack\evidence\Security\SECURITY_RERUN_RESULT.md` | 2026-11-24 | read-only, boss_scope set; 6 of 6 read OK, loads blocked |
| Colleague sync 4 | `gaps-filled\general-ledger\` (SS batches 05-09, copied in from the Drive zip), `gap_index.csv`, dashboard | 2026-12-03 | General Ledger (SS): repo copy checked against the zip (313 files, 0 missing, 0 different); 28 changed or new files, scan clean. New cards: clearing accounts reconciliation, federal groups, subledger accounting methods (tested), localization document numbering, treasury account symbols (written), JV account sets (failed). GL by cards: 28 tested, 7 written, 86 open, 34 screen-only (tracker says 38 tested: 10 have no card). All modules: 377 tested, 42 written, 100 screen-only, 416 open of 935. Dashboard deployed: gaps filled 419, remaining 516, overall 61%, expected finish 24 Dec 2026 |
| Colleague sync 5 | `gaps-filled\receivables\` (AM sitting 3, batches 05-06, copied in from the Drive zip), `gap_index.csv` (dashboard NOT updated, held back on AB's ask) | 2026-12-03 | Receivables (AM): repo copy checked against the zip (427 files, 0 missing, 0 different); 154 new or changed files, scan clean (21 `rest_read.py` copies now also mask host names in error text). Sitting 3: 8 tested (balance forward billing cycles, collections scoring, receivables lookups, standard messages, late charge schedules, and others), 2 failed (collectors, collections lookups). Receivables by cards: 29 tested (28 AM + AB's alternate name mapping), 2 failed, 43 open. All modules: 385 tested, 42 written, 100 screen-only, 408 open of 935 |
| Receivables 4-7 (AB) | `gaps-filled\receivables\BATCH_07..16_RESULT.md`, `MODULE_RESULT.md`, `screen-only.csv` | 2026-12-07 | Receivables finished (owner AM; AB took over batches 07-16, prefix `GAPFILL_AB_`): sittings 4-7 added 25 tested, 11 written, 5 failed, 2 screen-only; module 54 tested, 11 written, 7 failed, 2 screen-only, 0 open of 74. Customers by CRM REST (party + address); own test Brazil bank `GAPFILL_AB_AR16_BRBK1` by REST `cashBanks`; index 562 tested, 67 written, 108 screen-only of 935 (68%) |

## 10. Time measured

- Easy gap: about **10 min per gap elapsed** (first of a pattern about 11, reuse 1 to 3 working minutes). Batch 1: 10 gaps in about 77 minutes wall clock; working 33 + fresh test 25 + Oracle waiting 27 minutes (`gaps-filled\GAPS_PLAN.md` section 0).
- Medium about 25 min and hard about 50 min: **guesses**, not measured.
- Estimate: about 2 to 3 weeks with active people, expecting **700 to 800 filled** (75 to 85% of 935).
- About **150 screen-only** tasks, up to 186 (all "c"): a later phase.

## 11. Rules and decisions

- Screen-only tasks are deferred.
- Security scopes: `boss_scope` is now set (exact registered string, in the git-ignored `fusionEnv.properties`); `rmc_scope` (Risk Cloud) is still **missing**, the admin must add it to the sign-in app.
- Keep answers short and in simple words.
- Oracle test record names: only `ZZ_TEST_`, `FSCRT_`, `GAPFILL_<INITIALS>_` style; never real company names.
- Secrets never go in git or chat (SYNC_RULES.md).
- **Test record names:** `GAPFILL_AB_P<part>_<name>` (for example `GAPFILL_AB_P2_RT1`), so parts running at the same time never see each other's records. Give `copy_parent_rows.py` the **parent's** own prefix (it can differ from the child's).
- **Never import twice** after a dropped connection: first check by REST or a new export whether the record exists. Re-run a failed export into a new folder, one at a time, up to 3 tries. Keep every FSM ProcessId (ESS request numbers do not open the process log). `0 rows were processed` is a failure.
- **Text minimum lengths** (for example a TEXT tax reporting type needs MinLength) and **name maximum lengths** (for example 15 characters for withholding tax calendar names): find them in the live test and give the builder `--max-len`.
- **Profile-style (hierarchical) imports need the parent row** in the file: copy it unchanged with `common-features\manage-profile-options\scripts\copy_parent_rows.py` (only your own `GAPFILL_` parents).
- **Skills must be generic:** never mention ETIA-TEST, never hard-code paths (use `FSCR`/`GAP`/`PREFIX` placeholders; the FSCR copy is the one whose `fusionEnv.properties` is filled in), never take internal IDs from an export. In Git Bash pass `E:/...`, never `$PWD` (`/e/...`).
- **Fresh tests that share an FSM package run one after the other**, not in parallel.
- **Tax content prerequisite:** statuses, rates, rules (and likely exemptions, exceptions, other content under a GCO tax) need the regime's **GCO option row** (`manage-tax-regimes` Step 7). A tax does not need to be live; no business unit subscription is needed. Keep test rules disabled. Still: do not make test taxes live or add subscriptions without AB's decision.
- **Who columns:** if a row validates (`1 rows processed, 0 failed`) and then fails with `JBO-26041` at the insert, fill `CreatedBy` / `LastUpdatedBy` from the export's `SubmittedBy` first. A round trip of a screen-made record's own export splits "file problem" from "import problem".
- **Diagnosis order:** read the `JBO-` message first; if it names a column, compare with working records of the same object (a wider read-only export). Use the who-columns / round-trip rule for generic errors.
- **Child-only tasks:** a seeded parent row may go in the file only **unchanged** (`copy_parent_rows.py`), and the after-export compare must show it changed 0. The import log counts only the top object; the compare is the proof for child rows.
- **Fiscal classification codes** need 4 rows (code, translation, denorm, denorm translation): use `fiscal_code_rows.py`.
- **Tax exemptions** live only on a customer (THIRD_PARTY) tax profile. Make a `GAPFILL_` test customer and its profile by CRM REST (`accounts`, `partyTaxProfiles`; GET first, POST only if missing) through FSCR's REST client.
- **Read ids live by REST** (for example `profileOptions` by `ApplicationShortName`), never from an export.
- **Prerequisites inside one package** (for example an ATK option + its value) go in one import when the package allows it.
- **Safe wording for reports:** "tested by a fresh Claude on ETIA-TEST, record created and read back".
- **"Written (unsafe to test)"** is a status: a task whose load changes a shared or seeded setting (seeded profile values, a work-area link, country tax defaults, the profile Oracle makes for each legal entity / reporting unit, configuration owner options, the legal entity package) gets a skill but no load. Read steps VERIFIED, load steps GUESS. Load-test only on an environment we own, with written approval.
- **Import log counts only the top object:** child rows can drop silently (daily rates: rule rows with `EnabledFlag=Y` are dropped; use `N`). The after-export compare is the proof.
- **Fresh-test briefs must use their own parent** (ledger, category, etc.) when the object allows one open row per parent (FND-7020 on ledger document sequences).
- **"Neither" tasks:** check read-only export and REST GET per task before calling one screen-only; write the result in `my_gaps.csv`. Proven screen-only tasks go in `common-features\screen-only.csv`. A task that has a skill (for example a read step) keeps its STATUS card with `status: screen-only` and the same reason as in `screen-only.csv` (decided 2026-11-26 for Manage Help Content).
- **REST errors:** FSCR's REST client shows gzip error bodies as garbage; use `common-features\scripts\rest_call.py` to read Oracle's real message.
- **REST `q=` filters:** on some resources (for example `taxRegistrations`) `q=A and B` returns 0 rows; use `q=A;B`. A duplicate check must be proven to find a known row first.
- **After-export compare:** if the export gave no ZIP, the compare shows false "removed" rows; check the ZIP exists first.
- **Lookup-coded columns** (for example billing extension `CallingProcess`) take the lookup code, not the meaning; read codes live.
- **Also unsafe (written, not loaded):** anything that creates users or HR persons, grants a real user data access, or needs a real person as owner resource (partner organizations).
- **Demo reserve:** now empty. Freight Terms (`PO_MANAGE_FREIGHT_TERM_LOOKUP`) was filled live for the demo on 2026-12-08 (`procurement\DEMO_RESERVE.md`). FOB was released by AB and filled on 2026-11-25 (sitting 3).
- **Import dropped before a ProcessId:** do not import again; poll REST for about 10 minutes and prove with a new export that nothing was created; a second try needs AB's approval (rule in `manage-fob-lookup`).
- **Dashboard wording and projection (2026-12-03):** show AB a local preview before deploying dashboard design changes. No "Blocked/failed/written" breakdown on the dashboard or story page. The remaining gaps are split only into UI only (so far) and "still to be worked on"; never say Claude can do all of the rest (more may turn out UI only). `UI_ONLY_ESTIMATE` (150 to 200, team estimate) and `PROJECTION_OVERRIDE` (520 to 550 by 10 Dec 2026, team decision; expected finish uses the matching pace) live in `dashboard\update.py`; the override stops applying after its date. No trend graph on the dashboard. Title is "FSCR Gap Filling".
- **Dashboard:** "update the dashboard" = follow `dashboard\UPDATE_STEPS.md` exactly (rebuild index, `update.py` must say all checks passed, `vercel --prod --yes` in a visible tab, check the live link). Never print or commit `dashboard\.env.local`; no names of people, environments or users in `dashboard\`; no GitHub link.
- **Test-and-restore** is allowed for a single shared setting when the old value is read first, the change is proved, and the old value is put back and proved (clause XML location, collab messaging, channel settings). Settings with one row per live business unit stay written-unsafe.
- **Extensible seeded lookup types:** the export has 0 rows, so the load carries the seeded type row **unchanged** (from REST) plus the new code (`lookup_type_row.py`).
- **Compliance checklists:** section and question usage `ORA_CHECKLIST`, template usage `CHECKLIST` (`ORA_CHECKLIST` imports "successfully" but the template is invisible); a template section row needs `ObjectVersionNumber1=1`; an active section needs at least 1 active question.
- **Credentials:** a task that needs provider or endpoint credentials (electronic signature, external integration targets) is written-unsafe; an agent never enters them.
- **New unsafe rule (2026-11-25, sitting 4):** creating a NEW prefix record nobody uses is not unsafe, even for users, security, tax or partners (own test user, own grants, own test methods). Re-judge every written card against it.
- **Data access grants by REST `dataSecurities`:** the user must already hold the role; `RoleNameCr` takes the role's display name; filter rows with `q=Userrf='...'` (`UserName` returns 0). FSCR's SCIM role PATCH answers with an empty body and FSCR shows a false "error": check roles with a single-user SCIM GET.
- **USER profile values by REST** (`userProfileOptionValues`): `LevelValue` = the user's GUID (SCIM id), not the user name.
- **SITE-only profile options** (click to dial, guided learning): REST PATCH `siteProfileOptionValues/SITE` as test-and-restore; write both body files first, so the value is changed only for seconds. A task's option name can be read from the export's metadata scope even when the CSV has 0 rows.
- **FSM import result** is in `<out>/*_process_log.txt`; FSCR's import log may end with `StatusCode: (unknown)`, which is normal.
- **Country default controls:** a test row for an uninhabited territory (AQ, BV, HM) with every default `N` is safe; the CSV route cannot delete it.
- **Help content:** the CSV cannot create a new topic (`PrimaryHierarchyIds` rejected on insert, whatever value is sent; only the page creates the hierarchy ID). Screen-only for create; read by export works.
- **Sign-in expiry:** a token lasts about 1 hour; an export that hits an expired token waits for an OAuth callback. Stop it, free port 8765, sign in again.
- **Test legal entity chain (2026-11-26):** a NEW prefix legal entity (`test-legal-entity` skill; address row needs `OrigSystemReference`) gets its own main reporting unit and tax profiles; updating only those rows is safe. Update one own row with `own_row_package.py` and prove with `compare_own_update.py`. Financial information packages must come from the same task's export (other task's package: HTTP 400); `ActivityCode` = NAICS 1997 code; the reporting unit row needs its parent legal entity row unchanged.
- **Test business unit:** `test-business-unit` skill (`OrganizationCode <BU>$$?$$FUN_BUSINESS_UNIT`, set COMMON). Legal associations need a business unit with a location; `BusinessEntityAddress` = exactly three spaces (builder trims; set after build), else `XLE_ASSOC_OBJECT_ID_REQUIRED`. A prerequisite skill gets its own RUN folder.
- **Set assignments task** handles determinant type `SET` only (BU gives JBO-27014); test with an own reference data set.
- **Segment value security:** test only on a NEW secured value set (GL `ModuleId` read live from `standardLookups GL_%`) and a policy on it; never send the chart of accounts options or the global usage row.
- **A refused re-send is not proof** unless a control shows the check really uses your key: application tax options refuses ANY AP row with `ZX_APPL_OU_UNIQUE` (even an unknown business unit name). Test a probe with a name that does not exist before trusting a uniqueness refusal.
- **Approval rules** (REST `approvalRules`) need a `ParticipantId` and change who approves live documents: read participants first, then decide disabled-rule test or unsafe.
- **Screen-only needs proof on its own card (2026-11-26):** task export refused (flag N), direct REST GETs (404 or read-only describe), Oracle docs. The version-level REST describe does not list every resource, so a missing name there proves nothing. A guess is never screen-only (16 were set back after the audit).
- **Flexfields:** load a new context DISABLED with the parent row unchanged; no deploy needed. First load of a flexfield with no user context = export empty before (check with `check_dff_rows.py`).
- **Resource organizations:** crm `resourceUsers` builds members, hierarchy and new internal organizations (no separate resource).
- **A new worker or user with no roles is not unsafe** (Import Worker Users tested). A partner owner must be a resource with a user account (refused otherwise).
- **Tax partners (Avalara, Thomson Reuters):** `taxPartnerRegistrations` needs a real partner account and password, has no delete: written unsafe.
- **Shared with no delete = unsafe:** geography loads (master geography), cross-validation rules (Replace mode deletes), archive and purge policies, publish account hierarchies (balances cube), associated balancing segments (whole ledger setup). Do not try a load once a task is judged unsafe (batch 24 slip).
- **Tax box rules:** `DET_TAX_BOX`, periodicity `PERIODIC`/`ANNUAL`, result `CODE` needs `AlphanumericResult`; rule order (`Priority`) must be unused on the same tax.
- **Enterprise structures:** the task CSV makes only a configuration draft; never press Load Configuration for a test draft.
- **Messages tasks:** route is a MESSAGES file + scheduled process, but the job name is not published; AB must read it once on the Scheduled Processes page.
- **Approval rules (Procurement):** REST `approvalRules` POST needs `ConditionAttributeId` read live from `approvalAttributesLOV` (`q=TaskId=..`); `ConditionTypeCode`, `ActionNumber`, `ConditionAttributeKey` cannot be set. `Task` and `AttributeKey` are not queriable. A REST rule is a pending change (task `HasPendingRuleChangesFlag`); never deploy or discard (discard drops others' changes); no REST delete. Test rule = disabled, LOW, amount > 999999999999, Automatic/Rejected.
- **Tasks not upgraded from BPM** (`IsRulesUpgradedFlag=False`, POR-2011627): written unsafe; the upgrade is a shared one-time page action with no REST undo.
- **Business-function tasks:** test on an own prefix business unit: first `FUN_ASSIGN_BUSINESS_UNIT_BUSINESS_FUNCTION` with `ModuleId` 110 (Procurement), then the task's row. Procurement config needs an inventory org code (value only); contract properties need `GlobalBusUnitYn=N` and `LedgerYn=N` on a unit with no ledger.
- **Empty-flexfield DFF tasks** (OKC too): disabled context, parent by REST, no deployment needed; the old 'needs deployment = unsafe' reason was wrong.
- **Sourcing (2026-11-28):** rule-set status values come from lookup `POQ_RULE_SET_STATUS` (ACTIVE/INACTIVE; only `standardLookups` shows it, DRAFT refused): test with INACTIVE. Qualification model export lists only some models: read back by REST too.
- **Relationship types (HZ_MANAGE_RELATIONSHIP_TYPES) by CSV:** need role texts (Name), `CreatedByModule=HZ_RM_UI`, different subject and object plurals; a refused try leaves an RM_USER_ROLE lookup that makes the next try a duplicate (use new texts). REST `relationshipTypes` is read only. Supplier match list (shared, no delete): add only an own new type.
- **One-global-row tasks with no create** (Supplier Qualification Controls): test-and-restore one low-impact flag, both packages built first, restore proved by compare with the first export.
- **Create Supplier in Procurement:** CSV flag N; REST `suppliers` POST works (PROSPECTIVE, no sites).
- **Sourcing approvals (2026-11-28):** Negotiation Approvals and Negotiation Award Approvals are upgraded from BPM: same disabled-pending-rule test as Procurement (`approval_rule.py`, attribute `approvalAmount` on the header dimension).
- **FBDI by REST:** `erpintegrations` `importBulkData` works for the test user (upload + Load Interface File for Import + import job in one call); `uploadFileToUcm` alone is refused (HTTP 400, empty answer, any account). Read the CSV column order from Oracle's control file (`.ctl`, by position). Prove the upload with the CSV the job returns (prefix finder finds nothing after the load).
- **Supplier import safety:** always pass an own batch id (`ParameterList NEW,N,<batch>`); an empty batch id imports every NEW row in the shared interface table. Supplier import: account `prc$/supplier$/import$`, `InterfaceDetails=24`, job `/oracle/apps/ess/prc/poz/supplierImport,ImportSuppliers`. ESS status PAUSED/WAIT/READY are normal; child job ids are higher but not fixed.
- **Messages tasks (all modules):** REST `messages` is read only; the file route also needs an upload, and `uploadFileToUcm` is refused, so even with the job name a person must upload the file once.
- **Expenses business-unit tasks (2026-11-30):** settings go in `EXM_ORG_SETTING`, options in `EXM_SETUP_OPTION` (a row in `EXM_CASH_ADV_SETUP_AND_POLICY` is skipped), loaded through the `EXM_MANAGE_CASH_ADVANCE_POLICIES` package, only on own test units `GAPFILL_AB_B15_BU*`. Check a unit + code is free with `expenses\scripts\bu_rows.py`. Flag-N tasks can still have a route here: Terms and Conditions (lookup `ORA_EXM_TERMS_AGRMT` + `TERMS_AGREEMENTS_MSG`) and Link Corporate Expense Policies (`ENABLE_TA_URL` + `TERMS_AGREEMENTS_URL`).
- **Expenses log reader:** `read_import_log.py` prints a false `IMPORT: FAIL` when the last row total is a `0 rows` line (audit rules by template, mileage determinants); the export compare is the proof.
- **Travel partner integrations:** key = partner code + name, so an own PREFIX name is new (not unsafe; no partner credentials needed). Rows of one partner code share partner-level columns (`SSOLink`): test only with a code no live partner uses (`THIRD_PARTY` here; `GET_THERE` is live).
- **Expense template with card mapping** needs a default `ExpenseTypeName`, else the whole template is refused (`EXM_SUTEM_DFLT_CC_TYPE_ERR`).

- **Cash Management (2026-12-01):** parse rules need `TrxCode` (an own transaction code), else the rule row is dropped silently while the log says PASS (compare the child file); rule syntax per Oracle doc 'Overview of Parse Rule Sets', SourceField `ADDENDA_TXT`. US bank branches need a 9-digit branch number that passes the check digit. Recon rule sets: NextRuleOrder sent 2 is stored as 3 (not a change). Cash lookups: only `CE_INTERNAL_BALANCE_CODES` is extensible (add disabled codes). REST `cashBanks` / `cashBankBranches` work for read-back; `fields=CountryCode` gives HTTP 400.
- **USER-level profile values (any module):** CSV `LevelValue` = the user's SCIM id (the user name gives FND-4686); the task export lists SITE values only, so check for an existing value and read back by REST `userProfileOptionValues` (limit=500, check hasMore). Helper `cash-management\scripts\profile_user_value_package.py`.

- **Cash Management (2026-12-01, sitting 2):** bank account owner check needs a Cash Manager data grant on the legal entity (else REST 400 `AccountOwnerOrgId isn't valid` / CSV JBO-27014), and bank account reads are filtered the same way (`cashBankAccountsLOV` is the existence fallback). Payment methods by CSV (`IBY_MANAGE_PAYMENT_METHODS`) need `EndDate` (`FND_CMN_TO_ERLY_EQ_FRM_DATE`). Creation rules with `AccountingFlag=N` need no BU, ledger or GL segments. Cash positioning options, PCF extraction and transaction grouping are one global setup: written unsafe.
- **Never use `--output /dev/null` in Git Bash helpers on Windows:** it wrote `E:\dev\null`. Use a scratch file instead.
- **Colleague sync (2026-12-01):** colleague folders are copied in as they are; their files are never edited. `dashboard\update.py` cross-checks only AB's own folders (common-features, procurement; general-ledger taken off on 2026-12-02 when SS's folder came in); for colleague modules the cards are the truth.

- **Project Financial Management lookups (2026-12-01):** check the export file names first: OKC contract reasons are set-enabled (`FND_APP_SET_ENABLED_LOOKUP`, SetCode COMMON), but contract contact roles, note types (`ZMM_NOTE_TYPE`, shared by many apps), party roles and relationship types are standard. The export of a lookup task is empty until a first code is imported, then it lists the type and all codes. Lookup skills can be generated from one tested template (8 passed unchanged in sitting 2).
- **PFM small tables** (grants certifications/keywords/references, contract risks, expenditure categories): send a start date (`YYYY/MM/DD`), else JBO-27014; most have no REST resource, so the export compare is the proof.
- **PFM sitting 3 (2026-12-01):** lookup level decides the route: level E/U add a code by CSV; level S (system) the CSV refuses (FND-7103 / ORA-01407), use REST `lookupCodes` PATCH of one Description as test-and-restore (`restore_check.py`). Enterprise project and task codes share one package and one list of fixed TEXT slots: each test uses a slot for good; keep it disabled and run the two one after the other. `EnterpriseId` can stay empty.
- **Maintenance (2026-12-02):** objects take the minimum export rows (code, organization, name, one US translation); read the maintenance organization live (`inventoryOrganizations q=MaintenanceEnabledFlag=true`). Lookups task: only `ORA_MNT_WO_SUB_TYPE` (level U) takes codes. Flexfields: no MNT flexfield is visible; the task import accepts a disabled context on `CSE_FAILURE_EVENTS` (columns `ATTRIBUTE_CHARn`; `ATTRIBUTE15` gives FND-2637); read segments with `expand=contexts.segments`. Item-less asset by REST `installedBaseAssets` needs `ItemRequiredFlag` false, `ItemId` 0, `Quantity` 1, UOM Each, location `ORA_UNKNOWN`. Inventory organizations by REST are refused (legal entity data access, item definition organization). `assetSystemOptions` = one environment row, no delete: written unsafe. Asset FBDI job/template not found: template download and interface load are screen-only.
- **Import log after a dropped connection (any module):** `get_setup_task_csv_import_result.py --task-code <T> --process-id <P> --output <FILE>` (a file path, not a folder) fetches the log later.
- **Linux laptop sign-in:** first time run FSCR `fusion_auth_setup.py trust` with the values from `fscr-signin-values.txt` (never printed), then `fusion_login.py --token-cache auto`; the token cache is `~/.fusionaim`. FSCR copy used: `fscr-official-clone` (its `fusionEnv.properties` is filled, git-ignored).
- **Sign-in needs AB at the PC:** a one-paste sitting cannot start while nobody finishes the browser page (each try waits 10 minutes). Start a sitting only when AB can sign in.

- **Fixed Assets (2026-12-02):** this environment has no FA System Controls, key flexfield structures, books, categories, keys or locations, and no business unit has Lease Accounting system options (`ORA_FLA_SYSTEM_OPTION.csv` 0 rows; own test BUs have no ledger). Tasks hanging off those are written unsafe with a refused proof try. Lease tables refuse ATTRIBUTE15 (FND-2637), use ATTRIBUTE_CHAR1. Cash generating unit import does not check `BookTypeCode` (a PREFIX non-book code was accepted). Depreciation method codes max 12 characters; `read_import_log.py` prints a false FAIL when the last total is 0 rows. FA lookup exports stay empty (REST proof); FA profile options export lists an option only after a first import.
- **Colleague sync from Drive downloads:** unzip into a new scratch folder, compare with names stripped of " (1)", copy only new files under normal names, scan, then rebuild the index. Drive adds " (1)" to every name when a folder is downloaded twice.

- **Manufacturing (2026-12-03):** own inventory organizations CAN be made by the `INV_MANAGE_INVENTORY_ORGANIZATIONS` CSV (copy a self-master plant row without project tracking: `manufacturing\scripts\plant_row.py`; codes max 18, 17 verified). Contract manufacturing: the task CSV only updates plants that are already contract plants (otherwise it inserts: `FND_CMN_RCRD_VAL`) and needs a site; the first link is REST `inventoryOrganizations/<id>/child/invOrgParameters/<id>` PATCH with `ContractManufacturingFlag` + `SupplierId` + `SupplierSiteId`; `ContractMfgFlag Y` in the org CSV and a parent-level PATCH are silently ignored (HTTP 200 is not proof); a project-tracked plant is refused (`RCS-3360261`). Supplier sites need a SPEND_AUTHORIZED supplier (`POZ-2130320`) and a procurement agent with manage-suppliers rights in the business unit (`POZ-2130514`; the test account has none; not granted, it would be real-user access). Manufacturing plant data access: valid values = child `securityContextValues` of any grant of the context (plant codes and names, one entry when equal; not every plant listed). Smart operations: only new reason codes; plant parameter rows are one per existing plant.

- **Cost Management (2026-12-03):** CSV rows that name a cost organization are refused unless the signed-in account has a data grant on it (`FND_CMN_INVALID_ATTRB_API_SERV` "CostOrganizationId isn't valid"); the test account has one Cost Accountant grant; list it with `cost-management\scripts\cost_org_access.py` (no names printed). Never grant a real person more; use an own test cost organization / own test user instead. Valuation structures: the attribute set (mode, type, instance, key flexfield) must be new within the reference data set (`CST_VSTRC_DUPLICATE_STRUCT_E`). Cost accounting objects have no REST resource (export compare is the proof); landed cost ones do (`landedCostCharges`, `landedCostReferenceTypes`, `landedCostRoutes`). `ORA_RCS_MANAGE_DEFAULT_EXPENDITURE_TYPES_LOOKUPS` exports the same user lookups as the Inventory SCM common lookups task. Oracle read timeouts in FSCR's import poll (exit 1, no log): never re-import; compare, then fetch the log with `get_setup_task_csv_import_result.py`.
- **Cost Management sittings 2 and 3 (2026-12-03):** own cost organization by CSV: code max 18 characters (longer gives a misleading "must provide a value"). Cost component mappings need `ObjectVersionNumber` 1. Project attribute defaults need a project-tracked org (`project_plant_row.py`). Cost org relationships: dates not before the cost org start, inventory org must be in a profit center BU (`CST-2385837`), a load without an inventory org says OK but adds 0 rows. Item cost profiles need `CreationSourceCode` MANUAL. One valuation unit per segment combination (`CST_VUNIT_DUP_SEGMENT_E`). Default cost profiles only on an own empty category (REST `itemCategories` POST). Shipment flows need different shipping and selling BUs, a financial route and a Receivables invoice type; drop ship flows load as DRAFT. FOS system options = one global row: written unsafe. Only list REST names as "tried" after really calling them.

- **Revenue Management (2026-12-03):** rule and template parent files with an id column (contract rule, PO identification rule, implied PO template, additional satisfaction rule) refuse an EMPTY id (`For input string: ""`): send any whole number, Oracle stores its own. Item groups, plans and pricing dimension assignments load with minimal rows (an assignment accepted a seeded structure name as `StructureInstanceCode`). Empty exports with coded columns whose lookups REST cannot show (`ORA_VRM_SATISFACTION_METHOD`, `_ALLOC_BASIS`, `_OBLIG_CLASSIF_CODE`) need one screen-made example. Export polling can time out: re-run into a new folder or fetch with `get_setup_task_csv_export_result.py --output <file.zip>`. Log reader `sdetails.py` style: print only `Business object` / `Status details` / `Message` lines (the raw log holds the environment and user names).

- **Inventory Management (2026-12-07):** key flexfields: a new DISABLED structure + segment with no structure instance and no deployment is a safe new record; segment identifiers letters and digits only (FND-2567; the message is hidden in the SDF log line, read it with `inventory-management\scripts\log_messages.py`). Source organization needs a shipping network source -> destination. Copy Inventory Organizations = the organization package, `plant_row.py --template <own org>`. On Git Bash set `MSYS_NO_PATHCONV=1`. Re-run an export after WinError 10060; never re-import.

- **Receivables (AB, 2026-12-07):** customers have no FSM CSV and no REST for customer accounts or sites (404); REST `crmRestApi accounts` POST makes the party with `Type ZCA_CUSTOMER` and one `PrimaryAddress` (field `AddressLine1`, not `Address1`). This environment had no Brazilian bank: REST `cashBanks` POST (`BankName`, `CountryName`, `BankNumber`) makes an own one. China Golden Tax exports end COMPLETED_ERRORS with no CSV. Brazil Bank Instructions CSV refuses rows (JBO-27020 empty `EnableBoolean`, then JBO-26041). An import whose status poll drops can still succeed: never re-import, compare a second export. Unattended overnight runs work with a cron auto-continue and a `RESUME.md` progress log in WORK; stamp times with `date`, never guess them.

- **Root index (2026-12-07):** `INDEX.md`, `index.json` and `drive_top_level\` are generated by `rebuild_index.py`; never edit them by hand. Two groups only: can work (oracle-delivered, tested, written with the caution "not tested, check the card first") and cannot work yet (failed, screen-only, open). A screen-only card with the exact line `Screen done: yes` shows as can work ("done on the Oracle screen, follow the card steps"). The module folder for Sourcing is `sourcing-supplier-mgmt`. New root files carry no names, environment names or addresses.

- **Colleague batch numbers can collide (2026-12-08):** a colleague's Drive folder may reuse AB's batch numbers and replace AB's `BATCH_NN_RESULT.md` files. Restore AB's from git and keep the colleague's as `BATCH_NN_RESULT_<initials>.md`. Two cards for one task in different folders: the newer `date:` applies; keep the older beside as `STATUS_<initials>_<date>_superseded.md`.
- **Client demo stays out of git (AB, 2026-12-09):** the two client demo folders at the repo root and anything naming the demo client or its demo customers are not committed. `fscr-reference\` and `wbs-assessment\` were also left out of the 2026-12-09 commit (AB allowed only the index files and notes).

## 12. Pending
- **Not in git (AB's choice, 2026-12-09):** `gaps-filled\receivables\create-customer\` changes (route B for the client demo: SKILL.md, STATUS.md, CHANGELOG.md, `scripts\full\`) hold real company names; commit only after the names are masked or AB decides. Also untracked: the two client demo folders, `fscr-reference\`, `wbs-assessment\`.
- **Dashboard behind:** live shows 629 filled (7 Dec); index now 648 (581 tested, 67 written). The hand-set projection (650 to 680 by 10 Dec) stops applying after 10 Dec: set a new range or `None` when updating. Update only when AB says so.
- **Tell AA (PFM):** do not reuse batch numbers 17 to 20; Milestones, Labor Costing Rules, Invoice Formats and Requirement Statuses were already done by AB (AA's copies kept beside).
- **Freight Terms demo (2026-12-08):** AB to run `git push`, then upload the procurement module folder, `README.md` and `INDEX.md` (from `drive_top_level`) to Drive with Replace. Procurement has no open tasks now; the older "demo reserve open" lines below are out of date.
- **Root index (2026-12-07):** AB to run `git push`, then upload `drive_top_level\README.md` and `drive_top_level\INDEX.md` to the top FSCR folder on Drive (next to `gaps-filled`, Replace). Drive folder for Sourcing is already `sourcing-supplier-mgmt`. The dashboard tested/written numbers are older than the tracker (562 tested, 67 written now): update the dashboard when AB says so.

- Drive upload of `gaps-filled\_drive_ready\gaps-filled`.
- Gap tracker sheet with an "Assigned to" column.
- Phase 2 and `PEOPLE_PROMPT.md` in the tester guide doc.
- Pilot `PEOPLE_PROMPT.md` with one person (Zaid).
- Status email to Younas bhai.
- Owners for HCM, Logistics and PLM.
- How to split the big modules (PFM, GL, Common Features).
- Imtenan (Supply Planning) agreement.
- Security admin asks: add Risk Cloud scope to the sign-in app and send the `rmc_scope` value (tasks 3, 4); give the test user Risk Administrator (tasks 2, 5, 6); written OK before any load (tasks 1, 2, 5, 6); real EPM connector details (task 3). Update the Security tracker row with the wording in `SECURITY_RERUN_RESULT.md`.
- Delete the empty folder tree `E:\e\` by hand (left by a `/e/...` path slip in batch 3 part 2; it holds no files).
- Open tester notes (not applied, each needs a re-test if applied): see "Problems and findings" in `BATCH4_PART1..3_RESULT.md` and `BATCH4_FIX_RESULT.md`; the `manage-profile-options` Step 5 log one-liner still prints a `Submitted By` user name (Part 1 finding 6).
- Pilot the new `PEOPLE_PROMPT.md` (one paste, all batches) with one person.
- Security: send the 5-line ask in `SECURITY_IMPACT.md` to the senior (audit OK, which algorithms, default owners, Risk Administrator role, `rmc_scope`).
- Approval to load-test the 12 "written (unsafe to test)" tasks on an environment we own (or leave them written). Common Features has 5 left: CRM BU profile options and Map Reports to Work Areas (no safe way), Intercompany Exceptions (needs a test ledger), Import Worker Users and Partner Organizations (safe way = a new test worker chain). The 3 legal-entity tax tasks were tested on 2026-11-26 with a test legal entity.
- FSCR has an implementation-users skill (SCIM) its catalog does not map to `FND_CREATE_IMPLEMENTATION_USERS`: worth telling Oracle / the team.
- **Procurement:** finished except the demo reserve (Freight Terms lookup). AB to upload `gaps-filled\procurement` to Drive (FSCR > gaps-filled, Replace). The 6 test approval rules are pending changes on Requisition and Purchasing Document Approvals: never deploy them; remove on the page if the pending flag bothers anyone. 3 written-unsafe (Work Confirmation and Intake Request Approvals need the rules upgraded from BPM; Electronic Signature needs provider credentials) need an environment we own. Tester suggestions "not applied" are listed in each STATUS.md.
- **Next:** Common Features has **0 open**. Left are the 7 failed, each needs AB first: (1) check the Manage Application Tax Options page (application AP) for a row from ProcessId 100004744413261, then retry with the column that ties the row to a business unit; (2) localization privilege for Italy and China options (pod owner); (3) approval for a partner owner resource with a user account; (4) read the MESSAGES upload job name once on the Scheduled Processes page (3 message tasks). Then the 15 written-unsafe tasks need an environment we own. Sourcing is finished; Procurement is finished except the demo reserve. All three of AB's modules are done.
- **Sourcing:** finished: 21 tested, 2 failed, 3 screen-only, 0 open. The 2 failed (Sourcing Messages, Supplier Qualification Messages) share the messages blocker: AB reads the job name of *Upload Comma-Separated Values File for Import Process* once and uploads one test message file on File Import and Export; that unblocks all 5 messages tasks (3 Common Features + 2 Sourcing). AB to upload `gaps-filled\sourcing-supplier-mgmt` to Drive (FSCR > gaps-filled, Replace) and message: done. 2 orphan role lookups (own texts) from refused relationship-type tries stay. The 4 disabled test rules are pending changes on the two negotiation approval tasks: never deploy them.
- **Expenses:** finished: 28 tested, 2 failed, 3 screen-only, 0 open. AB to upload `gaps-filled\expenses` to Drive (FSCR > gaps-filled, Replace) and message: done. The 2 failed (Corporate Card Programs, Corporate Cards) need a person to make one test card issuer on the page (PREFIX name, site with no trailing space); Corporate Cards also needs a test card file upload (`uploadFileToUcm` refused). Own test row `GAPFILL_AB_E7_TP1` has an empty `SSOLink` (shared partner column; own row, left as is).
- **Maintenance:** finished: 11 tested, 2 written (unsafe), 2 screen-only, 0 open. AB to upload `gaps-filled\maintenance` to Drive (FSCR > gaps-filled, Replace) and message: done. The 2 written need a decision: organization relationships need two test inventory organizations made on the page (REST create refused) or the owner's OK; asset maintenance parameters need an environment we own. Asset FBDI tasks become fillable if someone gets the asset import job name, template and interface details.
- **Cash Management:** finished: 13 tested, 3 written (unsafe), 2 failed, 1 screen-only, 0 open. AB to upload `gaps-filled\cash-management` to Drive (FSCR > gaps-filled, Replace). The 2 failed need AB first: Bank Accounts (Cash Manager data grant for the test user on `GAPFILL_AB_B14_LE1`, then re-run skill Step 3); Financing Programs (financing programs privilege from the environment owner). The 3 written-unsafe need an environment we own.
- **Receivables (AM), after sync 5 (2026-12-03):** 29 tested by cards (AM's tracker 28 + AB's alternate name mapping card), 2 failed (collectors, collections lookups), 43 open; AM continues. Older note: tracker and MODULE_RESULT said 10 tested; cards said 11 (AB's alternate name mapping card shows open in AM's tracker). Tell AM. `BATCH_01_RESULT.md` line 26 may hold a user name: ask AM to remove it. Prefix `FSCRT_AM_GF_` has an extra underscore before GF.
- **General Ledger (SS):** after sync 4 (2026-12-03) tell SS: 10 tasks are tested in `MODULE_TRACKER.csv` but have no STATUS.md card, so they still count as open (budget calendars, historical rates, revaluations, ledger balancing options, suspense accounts, accounting periods, journal line rules, journal entry rule sets, sources, accounting class usages); `revaluations\` has a SKILL.md only. Tracker says `skipped-unsafe` where cards say written (7, fine). MODULE_RESULT now has a section for batches 05-09. Still open from before: accounting sequences version names `SQ1_V1` have no prefix; Journal Categories has two tested cards (AB's older `manage-journal-categories` + SS's `journal-categories`): rebuild_index prints 1 problem; AB to decide whether to retire his card.
- Delete `E:\dev\` by hand (stray `null` file, about 300 KB of REST describe JSON).
- Ask the admin why `uploadFileToUcm` is refused for the test user (optional; `importBulkData` works).
- **Project Financial Management (AB first part, owner Ahsan Ahmed):** 30 tested, 169 open (sitting 4 not started: sign-in timed out, AB stopped). AB to upload `gaps-filled\project-financial-management` to Drive (FSCR > gaps-filled, Replace); next sitting = paste the gap-fill prompt again (next 10 in `MODULE_RESULT.md`), or hand over to Ahsan. Testers' common wording suggestions (variable block per step, mkdir RUN, code-count inside Step 2) are not applied: one wording pass + re-test later.
- **Fixed Assets:** finished: 11 tested, 7 written (unsafe), 0 open. AB to upload `gaps-filled\fixed-assets` to Drive (FSCR > gaps-filled, Replace). The 7 written need an environment with Fixed Assets (System Controls, key flexfields, a book) and Lease Accounting (system options on a business unit with a ledger) set up.
- **Manufacturing:** finished: 5 tested, 0 open. AB to upload `gaps-filled\manufacturing` to Drive (FSCR > gaps-filled, Replace) and message: done; tell the owner (Hassan Ashfaq) it is done. Test plants `GAPFILL_AB_MF1_O1`/`O2`, `GAPFILL_AB_MF_O3F`/`O4R` (O2, O4R are contract plants), suppliers 12341 to 12344 and test users `GAPFILL_AB_MF1_U1`..`U5R` stay (no delete). Optional: a procurement-agent grant on an own test business unit would allow own supplier sites.
- **Cost Management (AB, owner Hamna Ahsan):** 23 tested, 2 written, 2 failed, 2 screen-only, 1 open of 30. AB to upload `gaps-filled\cost-management` to Drive (FSCR > gaps-filled, Replace). Next sitting (paste the prompt again) or hand over to Hamna: profit center BU party relationship (open, 2 tries left: needs an own BU that Oracle lists as profit center BU), then the 2 failed (cost org relationships, shipment flows) once that BU exists. Testers' Step 3 timeout wording suggestion still not applied.
- **Revenue Management (AB, owner Ahsan Rehman):** finished: 18 tested, 2 failed, 1 written, 1 screen-only, 0 open. AB to upload `gaps-filled
evenue-management` to Drive (FSCR > gaps-filled, Replace) and message: done; tell the owner. The 2 failed need one record made on the page each (performance obligation template, standalone selling price profile); the written one (system options) needs an environment we own.
- **Project Financial Management (owner AA):** synced (sync 7): 60 tested, 139 open of 199. `MODULE_RESULT.md` line 3 holds two real names: ask AA / AB whether to remove (colleague files are not edited). The dashboard still shows the numbers from before colleague syncs 4 to 7 (AB's hold): ask before `update.py`.

- **General Ledger (owner SS):** synced (sync 9): 41 tested, 13 written, 35 screen-only, 66 open of 155. Tell SS: `cross-validation-rules` card lacks `depends_on`; journal categories has 2 cards.
- **Payables (owner Aleeza Khan):** synced (sync 8): 18 tested, 1 written, 1 failed, 13 open of 40; she continues. 13 tracker rows without cards are open or screen-only (no conflict).

- **Order Management (AK):** synced (sync 6): 18 tested, 7 written, 1 failed, 9 screen-only. 9 screen-only tasks are in `screen-only.csv` with no cards: tell AK. `GL_MISSING_CARDS_CHECK.md` (untracked until End session) is a read-only note about the 10 General Ledger tasks with no card.
- **Order Management / Receivables / General Ledger trackers:** 5 GL tracker rows say written with no card (still open); Receivables tracker shows AB's alternate name mapping as open (card tested); GL journal categories has 2 cards. Tell the owners.
- **Dashboard updated again (2026-12-03, night, after General Ledger sync 9):** live with gaps filled 511 (456 tested, 55 written), remaining 424 (blocked 29, UI only 102, not yet worked 293), overall 68%, computed finish 14 Feb 2027. Lowest module Project Financial Management 30%.
- **Dashboard updated (2026-12-03, evening):** live again with current numbers: gaps filled 492 (443 tested, 49 written), remaining 443 (UI only 101), overall 67% (was 384 / 58% at end of 2 Dec, +108 in one day). Hand-set projection 520 to 550 by 10 Dec still shown; computed finish now 16 Jan 2027.
- **Dashboard:** after 10 Dec 2026 `PROJECTION_OVERRIDE` in `dashboard\update.py` stops applying and the computed projection comes back: set a new range or `None`. Update `UI_ONLY_ESTIMATE` when the team has a better figure. Rebuild `reports\FSCR_Dashboard_Slides.pptx` if the slides are needed again (no PowerPoint or LibreOffice on the PC to preview it).
- **Project Financial Management (AB, after sitting 10):** 108 tested, 9 failed, 82 open. Next: the 3 planned tasks not started, then fix the blocker of the 4 new failed tasks (one own test business unit with a legal entity and the Project Accounting function made on the Manage Business Units page; then retry). Upload `gaps-filled\project-financial-management` to Drive (Replace).
- Commit is done; **AB to run `git push`**.
- **Inventory Management:** finished (68 tested, 1 written, 4 screen-only, 0 open of 73). AB to upload `gaps-filled\inventory-management` to Drive (FSCR > gaps-filled, Replace) and message: done. The written task (Associate Fixed Asset Books) needs an environment with a corporate asset book or the owner's OK for FA System Controls.
- **Receivables (owner AM; AB batches 07-16):** finished: 54 tested, 11 written, 7 failed, 2 screen-only, 0 open of 74. AB to upload `gaps-filled\receivables` to Drive (FSCR > gaps-filled, Replace) and tell AM. Failed need a person first: Golden Tax x2 (China localization), Brazil Bank Instructions (make one on the page, export it), Funds Capture Process Profiles and Approval Limits (sitting 6). Dashboard not updated after Receivables sittings 4-7: say "update the dashboard" when wanted. Test records left: customers `GAPFILL_AB_AR14_CUST1`/`CUST2F`, bank `GAPFILL_AB_AR16_BRBK1` with codes 91, 95, Brazil city calendars SP/SAO PAULO, RJ/RIO DE JANEIRO.

## 13. Session commands (Claude: follow exactly when Abdullah types these words)

### "Start session"
1. Run `git pull` in the repo root. If it fails or conflicts, stop and say exactly what failed (follow SYNC_RULES.md for STATUS.md conflicts).
2. Read `CONTEXT.md`, `CHANGELOG.md` and `BIG_FILES.md`.
3. Run `python rebuild_index.py` in `gaps-filled\` and note the counts.
4. Tell Abdullah in **5 lines**: where we are, what changed since the last session on the other machine (from `CHANGELOG.md` and `git log` since the last line from this machine), the index counts, and what is next from section 12.

### "End session"
a. Update `CONTEXT.md` sections **9** (done), **11** (rules and decisions) and **12** (pending), and add one line to `CHANGELOG.md`: date, machine name, what changed.
b. For every new or changed file that is over 50 MB, or is ignored by `.gitignore`, and is not a secret: add a line to `BIG_FILES.md` (name, path, machine, size, date, what it is, which run or task made it, how to get it back).
c. For every new run: check a short summary file exists in the run folder (`RUN_REPORT.md`, `RESULT.md` or `REPORT.md`); create one if not.
d. Run `python rebuild_index.py` in `gaps-filled\`.
e. `git add -A`, then check the staged list (`git diff --cached --name-only`): no secret files (`fscr-signin-values.txt`, `.env`, `state.json`, `fusionEnv.properties`, token or cache files) and no file over 50 MB. Fix and re-check if anything is wrong. Then `git commit -m "<clear message>"`. Do **not** push: Claude never pushes; Abdullah runs `git push` himself. Never force-push. Note: new files in `Configuration Automation\page\_work\` need `git add -f` (that project's own `.gitignore` hides `_work\`).
f. Tell Abdullah in **3 lines**: what was committed (commit, files), anything not synced (big files, secrets, failures), and remind him to run `git push`.
