task_code: PO_MANAGE_FREIGHT_TERM_LOOKUP
task_name: Manage Freight Terms Lookup
module: Procurement
status: tested
filled_by: AB
date: 2026-12-08
minutes_to_write: unknown (live demo, not timed; DEMO_RESULT.md has no times)
minutes_to_test: 3 (fresh test, about 160 seconds; own test time not recorded)
waiting_minutes: 2
fresh_claude_pass: yes (fresh Sonnet sub-agent, no help, first try; record GAPFILL_AB_DEMO_FRT1F read back by REST and second export)
route: FSM CSV (standard lookup package, type FREIGHT TERMS) + REST standardLookups read-back
depends_on: none (seeded extensible type FREIGHT TERMS)
test_records: code GAPFILL_AB_DEMO_FRT1 on FREIGHT TERMS (ProcessId 100004743603090); fresh code GAPFILL_AB_DEMO_FRT1F (ProcessId 100004743605480)
notes: Filled live for the demo, released from DEMO_RESERVE.md. Own test PASS: 2 rows processed, 0 failed; REST codes 2 -> 3, only the new code added, type unchanged. Fresh test PASS: codes 3 -> 4, compare_exports PASS. No wrong sentence found; minor suggestions NOT applied: Step 1 export row counts are from the first run, and the MEANING-unique check has no ready command. Test codes stay (no delete). Where it shows: Setup and Maintenance > Procurement > Procurement Foundation > Manage Freight Terms Lookup (type FREIGHT TERMS).
