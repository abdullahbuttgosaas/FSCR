task_code: OKC_MANAGE_CONTRACTS_CANCELLATION_REASONS
task_name: Manage Contract Cancellation Reasons
module: Project Financial Management
status: tested
filled_by: AB
date: 2026-12-01
minutes_to_write: 4
minutes_to_test: 4
waiting_minutes: 14
fresh_claude_pass: yes (fresh F PASS on v1.0.1, no wrong sentence; v1.0.1 already had the wording fixes the other 4 testers asked for)
route: FSM CSV (FND_APP_SET_ENABLED_LOOKUP + ORA_FND_APP_SET_ENABLED_LOOKUP_CODE); read-back REST setEnabledLookups/OKC_CANCEL_REASON/child/lookupCodes
depends_on: none (seeded lookup type OKC_CANCEL_REASON, CustomizationLevel E)
test_records: GAPFILL_AB_PF1_CR2 (100004744482178, own test); GAPFILL_AB_PF1_CR3F (100004744482227, fresh F (v1.0.1))
notes: PFM batch 01 (sitting 1). New code in the seeded set-enabled lookup type OKC_CANCEL_REASON (export scope = this one type). Own test PASS: 2 rows processed (type row unchanged + code), 0 failed; REST setEnabledLookups codes 1 -> 2, type unchanged: READBACK PASS; export compare PASS. Own try 1 GAPFILL_AB_PF1_CR1: the network dropped (WinError 10060) before Oracle gave a ProcessId. Nothing was created: REST codes and a new export checked at 18:35, 18:39 and 18:43 (10 minutes) still showed only the seeded code. Try 2 with the new code CR2 imported fine. Suggestions NOT applied: give a ready after-export block in Step 4 instead of 'repeat Step 1'; set shell variables (CODE, MEANING, DESC) once per block; add the export line to the row-count block; check MEANING/DESC length and | or = in the builder; show a second worked-example row for a repeat run; cross-check the REST code count with the export code rows; a command to check RUN is empty and outside git.
