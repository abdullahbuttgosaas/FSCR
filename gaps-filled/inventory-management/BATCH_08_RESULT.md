# Batch 08 result: Inventory Management (sitting 5)

## Time log (UTC, 2026-12-04)
| Time | Step |
|---|---|
| 19:17–19:19 | Sign-in (Oracle session in Chrome had expired; the user signed in) — waiting |
| 19:19–19:21 | Read-only exports of 20 candidate tasks in parallel; REST probes for the 5 "neither" tasks — waiting |
| 19:21–19:23 | Rows, packages, 5 imports, after-exports, compares, REST read-back of the schedule |
| 19:23–19:24 | 5 SKILL.md written |
| 19:24–19:27 | Fresh tests F (5 in parallel) |
| 19:27–19:31 | Wording fixes (shared compare sentence, lengths, package list, log note); retests R (5 in parallel) |
| 19:31–19:34 | STATUS, CHANGELOG, evidence, tracker, screen-only list, this report |

## Tasks
| Task | Status | Working min | Waiting min | Own test (ProcessId) | Fresh tests (ProcessId) |
|---|---|---|---|---|---|
| INV_MANAGE_INVENTORY_PROFILE_OPTIONS | tested | 14 | 7 | FSCRT_HF_GF_IPO1 (100004743573072) | F IPO1F (100004743571804), R IPO1R (100004743571851) |
| RCV_MANAGE_RECEIVING_PROFILE_OPTIONS | tested | 12 | 7 | FSCRT_HF_GF_RPO1 (100004743572463) | F RPO1F (100004743570945), R RPO1R (100004743575180) |
| ORA_MANAGE_SHIPPING_PROFILE_OPTIONS | tested | 12 | 7 | FSCRT_HF_GF_SPO1 (100004743571619) | F SPO1F (100004743574132), R SPO1R (100004743573220) |
| ORA_RCS_SEARCH_FACILITY_SCHEDULES | tested | 15 | 7 | FSCRT_HF_GF_SCH1 (100004743574005; REST count 1) | F SCH1F (100004743571767), R SCH1R (100004743574196) |
| ORA_INV_DEFAULT_CLASSIFICATION_GROUP | tested | 13 | 7 | FSCRT_HF_GF_CG1 (100004743570856) | F CG1F (100004743574099), R CG1R (100004743571835) |

Screen-only checks (not counted): ORA_MANAGE_MOVEMENT_REQUEST_APPROVAL, ORA_MANAGE_REGISTRATION_TO_RECEIVE_RECALL_ALERTS,
ORA_MANAGE_SHIPPING_DOCUMENT_JOB_SET_RULES, ORA_SHIPPING_DOCUMENT_JOB_SET_RULES: the export refuses them
(CSVExportImportSupportedFlag N) and the REST names tried returned 404 (see screen-only.csv).
ORA_FUN_MANAGE_INVENTORY_ORGANIZATION_DATA_ACCESS_FOR_USERS is NOT screen-only: REST dataSecurities answers (HTTP 200); left open with that next step.

## Problems and findings
- Profile option tasks were listed as "site-level setting: test-and-restore only". A safer way exists: a NEW profile option of my own (definition + 3 levels + site value in one package), which no program reads. No existing option or value is sent.
- Search Facility Schedules is not a search-only page: its export holds the schedule package, and a new schedule loads (REST schedules reads it back).
- Default Classification Group exports the whole min-max package; a new classification group of my own loads (the default setting is not touched).
- Shared generator sentence fixed: the compare check now says `rows added N` (a profile option adds 3 level rows).
- A tester flagged "max N characters" in the placeholder table vs "GUESS" in Rules: kept as an instruction to stay within that length, not an Oracle claim (noted in the CHANGELOGs).

## What is left
29 open tasks (see MODULE_TRACKER.csv): item-based tasks (UOM usages, item-specific UOM conversions, item transaction defaults, consumption rules, packing configurations: need a test item of my own), flexfield tasks, organization associations and parameters, output preferences, business events, attribute configuration, e-signature preferences, lot/serial attribute mapping, data access for users (REST), subinventories (naming decision).
