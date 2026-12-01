task_code: ORA_GMS_MANAGE_REFERENCES
task_name: Manage Grants Reference Types
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 3
minutes_to_test: 5
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0; notes were suggestions only, no wrong sentence)
route: FSM CSV (ORA_GMS_GRANTS_REFERENCE + ORA_GMS_GRANTS_REFERENCE_TRANSLATION); read-back = export compare (no REST resource found)
depends_on: none (stand-alone record)
test_records: GAPFILL_AB_PF2_RF1 (100004744484152, own try 1, refused, nothing created); GAPFILL_AB_PF2_RF2 (100004744484285, own test); GAPFILL_AB_PF2_RF3F (100004744482354, fresh F (v1.0.0))
notes: PFM batch 02 (sitting 1). Try 1 GAPFILL_AB_PF2_RF1, ProcessId 100004744484152: refused, JBO-27014 StartDateActive in ReferenceEO required; new export 0 rows. Try 2 GAPFILL_AB_PF2_RF2 (start 2026/01/01), ProcessId 100004744484285: 1 row processed, 0 failed; compare 0 -> 1 + translation PASS. Try 1 without a start date was refused; nothing created. No REST resource found (grantsReferences, grantsReferenceTypes 404). Suggestions NOT applied: say later runs see at least the worked example's record; a one-line command to list the names in the export; a command to check RUN is empty and outside git; test the GUESS 30-character limit; ProcessIds are not in time order.
