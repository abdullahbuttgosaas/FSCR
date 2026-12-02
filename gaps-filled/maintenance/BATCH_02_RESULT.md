# Maintenance, batch 02 result (AB, sitting 1, 2026-12-02)

## Time log

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Value sets export retry (try 1 HTTP 500), flexfield search by REST, org relationship reads | 15:49 | 15:51 | 2 working, 2 waiting |
| Own tests: work center, equipment instance, value set (3 imports in parallel), read-back | 15:51 | 15:53 | 2 working, 2 waiting |
| Own test organizations for relationships: 5 REST tries, all refused | 15:59 | 16:02 | 3 |
| Flexfield: probe load (refused, FND-2637), fixed load, REST read-back | 16:02 | 16:05 | 3 |
| Skills v1.0.0, fresh F tests (WC, RI, VS) | 15:54 | 16:00 | 6 |
| Wording v1.0.1, R re-tests (WC, RI, VS); DFF skill and fresh F | 16:08 | 16:16 | 8 |
| DFF fixes v1.0.1, R re-test (first run stopped by AB, second PASS), fixes v1.0.2, R2 PASS | 16:17 | 16:50 | 16 |
| Second sign-in (token age) | 16:08 | 16:08 | waiting, not counted |

## Table

| Task | Status | Own test (ProcessId) | Fresh F | R (v1.0.1) |
|---|---|---|---|---|
| ORA_MNT_MANAGE_MAINTENANCE_WORK_CENTERS | tested | GAPFILL_AB_M1_WC1 (100004744493832) | WC2F (100004743537520) PASS | WC3R (100004743537738) PASS |
| ORA_MNT_MAINT_RES_INSTANCES | tested | GAPFILL_AB_M1_EQ1 (100004744494352) | EQ2F (100004744494452) PASS | EQ3R (100004743538260) PASS |
| ORA_MNT_MANAGE_MAINTENANCE_VALUE_SETS | tested | GAPFILL_AB_M1_VS1 (100004743537440) | VS2F (100004744495360) PASS | VS3R (100004744494544) PASS |
| ORA_MNT_MANAGE_MAINTENANCE_DESCRIPTIVE_FLEXFIELDS | tested | GAPFILL_AB_M1_CTX1, disabled (try 1 100004744495438 refused; try 2 100004744495455 OK) | CTX2F (100004743537723) PASS on read-back | CTX3R stopped by AB; CTX4R (100004743538690) PASS; v1.0.2 R2 CTX5R (100004743538850) PASS |
| ORA_MAINTENANCE_ORGANIZATION_RELATIONSHIPSIONSHIPS | written (unsafe to test) | none created | n/a | n/a |

Prerequisite records made by testers: work areas WAX2F (100004744494414), WAP3R (100004744496055); resources RS4F (100004744492824), RSP3R (100004743538100); value set VS5F (100004744496032).

## Problems and findings

- Value sets export: HTTP 500 on the first try (Oracle side), fine on the retry.
- Flexfields: the task's export scope is the MNT application, but no MNT flexfield is visible by REST, and the export stays empty. The import accepts a new disabled context on the asset-tracking flexfield `CSE_FAILURE_EVENTS`. Column names there are `ATTRIBUTE_CHARn` (`ATTRIBUTE15`: FND-2637 not registered). The deployment status stayed DEPLOYED. REST `expand=contexts.segments` reads the segment back.
- Flexfield fresh tester: the connection dropped after the import started (no log). The skill now shows how to fetch the log later by ProcessId (`get_setup_task_csv_import_result.py`, `--output` must be a file); the recovered log showed the import OK.
- Organization relationships: linking two existing organizations changes other people's organizations, so it is unsafe. Own test organizations by REST were refused 5 times (business unit name read only; legal entity not valid for the user's data access; item grouping required; item definition organization not valid twice). Nothing was created. Written, with what would make it safe.

## What is left

- Organization relationships: needs two test organizations made on the page, or the owner's OK (see card).
