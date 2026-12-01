# Project Financial Management, batch 02 result (AB, sitting 1)

5 Grants Management tasks: 2 standard lookups and 3 small stand-alone tables (each with a translation row). Prefix `GAPFILL_AB_PF2_`.

## Time log

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Read-only exports (5 tasks) | 18:40 | 18:42 | 2 |
| REST type reads, REST name probes | 18:42 | 18:43 | 1 |
| Own imports try 1 (5 in parallel) | 18:47 | 18:49 | 2 |
| Log recovery (official types), proof-exports for the 3 refused rows | 18:49 | 18:50 | 1 |
| Own imports try 2 (3 tables, with a start date) | 18:50 | 18:51 | 1 |
| Read-back (REST + second exports) | 18:51 | 18:52 | 1 |
| Skills written (v1.0.0, 2 templates) | 18:52 | 18:55 | 3 |
| Sign-in renewed (waiting, not task time) | 18:55 | 18:55 | 0.5 |
| Fresh F tests (5 agents in parallel) | 18:56 | 19:00 | 4 |
| Cards, evidence, tracker | 19:03 | 19:06 | 3 |

## Table

| Task | Status | Route | Own test | Fresh F | Write / test / wait min |
|---|---|---|---|---|---|
| ORA_GMS_MANAGE_AWARD_PURPOSE_CODES | tested | FSM CSV standard lookup ORA_GMS_AWARD_PURPOSE_CODE + REST read | GAPFILL_AB_PF2_AP1 (100004744483403) | AP2F (100004744482342) PASS | 2 / 4 / 4 |
| ORA_GMS_MANAGE_INSTITUTION_CONTACT_OFFICIAL_TYPES | tested | FSM CSV standard lookup ORA_GMS_OFFICIAL_TYPE + REST read | GAPFILL_AB_PF2_OT1 (100004744482193, log recovered) | OT2F (100004743526975) PASS | 2 / 4 / 6 |
| ORA_GMS_MANAGE_CERTIFICATIONS | tested | FSM CSV ORA_GMS_GRANTS_CERTIFICATION (+ translation) | GAPFILL_AB_PF2_CE2 (try 2, 100004744484294) | CE3F (100004744483591) PASS | 4 / 5 / 5 |
| ORA_GMS_MANAGE_KEYWORDS | tested | FSM CSV ORA_GMS_GRANTS_KEYWORD (+ translation) + REST grantsKeywords | GAPFILL_AB_PF2_KW2 (try 2, 100004744483539) | KW3F (100004744484401) PASS | 4 / 5 / 5 |
| ORA_GMS_MANAGE_REFERENCES (Manage Grants Reference Types) | tested | FSM CSV ORA_GMS_GRANTS_REFERENCE (+ translation) | GAPFILL_AB_PF2_RF2 (try 2, 100004744484285) | RF3F (100004744482354) PASS | 3 / 5 / 5 |

No R re-tests were needed: every fresh tester passed and reported suggestions only, no wrong sentence.

## Problems and findings

- **StartDateActive is required** on certifications, keywords and reference types, although the export shows it as an ordinary column. Try 1 without it: `Completed with errors`, `JBO-27014: Attribute StartDateActive in CertificationEO / KeywordEO / ReferenceEO is required`. New exports proved nothing was created. Try 2 with `2026/01/01` (format `YYYY/MM/DD`) passed for all 3.
- **Network drop after the ProcessId** (official types): the import still completed in Oracle. Not imported again; the log was fetched with FSCR's `get_setup_task_csv_import_result.py`, then read with `read_import_log.py`: 2 rows, 0 failed.
- **ORA_GMS_AWARD_PURPOSE_CODE** had no codes at all (seeded type with 0 codes, level E). A new code was accepted.
- **REST:** `grantsKeywords` exists (read; `q=KeywordName='<NAME>'` proven both ways; the start date shows as `FromDate`). `grantsCertifications`, `grantsReferences`, `grantsReferenceTypes`, `awardKeywords`, `awardCertifications`, `awardReferences` gave HTTP 404 (award certifications and references are children of an award). For those two tasks the export compare is the read-back.
- The lookup template now gives the after-export as a full block (all batch-01 testers asked for it).

## What is left

Nothing in this batch. All 5 tasks are tested.
