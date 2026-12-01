task_code: ORA_GMS_MANAGE_INSTITUTION_CONTACT_OFFICIAL_TYPES
task_name: Manage Institution Contact Official Types
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 2
minutes_to_test: 4
waiting_minutes: 6
fresh_claude_pass: yes (fresh F PASS on v1.0.0; notes were suggestions only, no wrong sentence)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE); read-back REST standardLookups/ORA_GMS_OFFICIAL_TYPE/child/lookupCodes
depends_on: none (seeded lookup type ORA_GMS_OFFICIAL_TYPE, CustomizationLevel E)
test_records: GAPFILL_AB_PF2_OT1 (100004744482193, own test); GAPFILL_AB_PF2_OT2F (100004743526975, fresh F (v1.0.0))
notes: PFM batch 02 (sitting 1). GAPFILL_AB_PF2_OT1, ProcessId 100004744482193: the connection dropped after the ProcessId line; not imported again; the log was fetched with FSCR's get_setup_task_csv_import_result.py: 2 rows processed, 0 failed. REST codes 11 -> 12, type unchanged: READBACK PASS; export compare PASS. Own import: network drop after the ProcessId; the log was recovered (the import had completed); never imported twice. Suggestions NOT applied: say the row count prints the 2 CSVs and the XML is the third file; stop the block when a REST read rc is not 0; name the ProcessId line in Step 3; a REST check for earlier PREFIX codes; echo rc after the export; set CODE/MEANING/DESC as shell variables; a worked-example row for a repeat run.
