task_code: ORA_GMS_MANAGE_AWARD_PURPOSE_CODES
task_name: Manage Award Purpose Codes
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 2
minutes_to_test: 4
waiting_minutes: 4
fresh_claude_pass: yes (fresh F PASS on v1.0.0; notes were suggestions only, no wrong sentence)
route: FSM CSV (FND_APP_STANDARD_LOOKUP + ORA_FND_APP_STANDARD_LOOKUP_CODE); read-back REST standardLookups/ORA_GMS_AWARD_PURPOSE_CODE/child/lookupCodes
depends_on: none (seeded lookup type ORA_GMS_AWARD_PURPOSE_CODE, CustomizationLevel E)
test_records: GAPFILL_AB_PF2_AP1 (100004744483403, own test); GAPFILL_AB_PF2_AP2F (100004744482342, fresh F (v1.0.0))
notes: PFM batch 02 (sitting 1). GAPFILL_AB_PF2_AP1, ProcessId 100004744483403: 2 rows processed, 0 failed. REST codes 0 -> 1 (the type had no seeded code), type unchanged: READBACK PASS; export compare PASS. Suggestions NOT applied: say the row count prints the 2 CSVs and the XML is the third file; stop the block when a REST read rc is not 0; name the ProcessId line in Step 3; a REST check for earlier PREFIX codes; echo rc after the export; set CODE/MEANING/DESC as shell variables; a worked-example row for a repeat run.
