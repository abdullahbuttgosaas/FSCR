task_code: ORA_GMS_MANAGE_KEYWORDS
task_name: Manage Keywords
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 4
minutes_to_test: 5
waiting_minutes: 5
fresh_claude_pass: yes (fresh F PASS on v1.0.0; notes were suggestions only, no wrong sentence)
route: FSM CSV (ORA_GMS_GRANTS_KEYWORD + ORA_GMS_GRANTS_KEYWORD_TRANSLATION); read-back also REST grantsKeywords
depends_on: none (stand-alone record)
test_records: GAPFILL_AB_PF2_KW1 (100004744485028, own try 1, refused, nothing created); GAPFILL_AB_PF2_KW2 (100004744483539, own test); GAPFILL_AB_PF2_KW3F (100004744484401, fresh F (v1.0.0))
notes: PFM batch 02 (sitting 1). Try 1 GAPFILL_AB_PF2_KW1, ProcessId 100004744485028: refused, JBO-27014 StartDateActive in KeywordEO required; new export 0 rows. Try 2 GAPFILL_AB_PF2_KW2 (start 2026/01/01), ProcessId 100004744483539: 1 row processed, 0 failed; compare 0 -> 1 + translation PASS; REST grantsKeywords found 1 (FromDate 2026-01-01). REST grantsKeywords works for read-back; q=KeywordName='<NAME>' proven both ways (found 1 for a known name, 0 for an unknown one). Suggestions NOT applied: say later runs see at least the worked example's record; a one-line command to list the names in the export; a command to check RUN is empty and outside git; test the GUESS 30-character limit; ProcessIds are not in time order.
