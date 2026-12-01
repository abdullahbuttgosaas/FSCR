task_code: ORA_GMS_MANAGE_CERTIFICATIONS
task_name: Manage Certifications
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 4
minutes_to_test: 5
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0; notes were suggestions only, no wrong sentence)
route: FSM CSV (ORA_GMS_GRANTS_CERTIFICATION + ORA_GMS_GRANTS_CERTIFICATION_TRANSLATION); read-back = export compare (no REST resource found)
depends_on: none (stand-alone record)
test_records: GAPFILL_AB_PF2_CE1 (100004743526925, own try 1, refused, nothing created); GAPFILL_AB_PF2_CE2 (100004744484294, own test); GAPFILL_AB_PF2_CE3F (100004744483591, fresh F (v1.0.0))
notes: PFM batch 02 (sitting 1). Try 1 GAPFILL_AB_PF2_CE1, ProcessId 100004743526925: refused, JBO-27014 Attribute StartDateActive in CertificationEO is required; a new export showed 0 rows (nothing created). Try 2 GAPFILL_AB_PF2_CE2 with StartDateActive 2026/01/01, ProcessId 100004744484294: 1 row processed, 0 failed; compare 0 -> 1 record + 1 US translation: RESULT PASS. Try 1 without a start date was refused (JBO-27014 StartDateActive required); nothing created. No REST resource found (grantsCertifications 404; awards children are per award). Suggestions NOT applied: say later runs see at least the worked example's record; a one-line command to list the names in the export; a command to check RUN is empty and outside git; test the GUESS 30-character limit; ProcessIds are not in time order.
