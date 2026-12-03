# CHANGELOG

- 2026-12-03 v1.0.0 written by AB from the live export and own test GAPFILL_AB_CM5_VU1 under own structure GAPFILL_AB_CM2_VS1 (MANUAL, AGCOST-AGINVORG on the cost organization the account has a grant on), ProcessId 100004744525877.
- 2026-12-03 fresh test F: GAPFILL_AB_CM5_VU2F; first try refused CST_VUNIT_DUP_SEGMENT_E (100004743560732), PASS under VS2F (100004744526849); step order, <TODAY> twice.
- 2026-12-03 v1.0.1: one unit per segment combination per structure and how to find a free structure; AUTO structure takes a MANUAL unit; Step 1 export first; one <TODAY>; CalledFrom column.
- 2026-12-03 R re-test: GAPFILL_AB_CM5_VU3R (+ own structure GAPFILL_AB_CM5_VS3R, 100004743561513), ProcessId 100004743562128, PASS, no wrong sentence.
- Tester suggestions not applied (each would need a re-test): cost_org_access.py should show rest_call's last error line (hidden addresses) or check the FSCR path; say which structure combinations are left; the compare prints two codes for one row.
