task_code: ORA_EXM_MANAGE_TRAVEL_PARTNER_INTEGRATIONS
task_name: Manage Travel Partner Integrations
module: Expenses
status: tested
filled_by: AB
date: 2026-11-30
minutes_to_write: 9
minutes_to_test: 12
waiting_minutes: 6
fresh_claude_pass: yes (fresh F (v1.0.0) import PASS but compare showed a change on an own earlier row (wrong sentence); fixed in v1.0.1; re-test R (v1.0.1) PASS, no wrong sentence)
route: FSM CSV (ORA_EXM_MANAGE_TRAVEL_PARTNER_INTEGRATIONS: ORA_EXM_TRAVEL_PARTNER_INTEGRATION, one new row, --only); REST standardLookups ORA_EXM_TRVL_INTEGRAT_PARTNER and ORA_EXM_BOOKING_LINK_LEVEL (read only); no REST for partners
depends_on: ORA_EXM_MANAGE_TRAVEL_ITINERARY_VALIDATION_RULES (an own validation rule set GAPFILL_AB_E3_TVR*)
test_records: GAPFILL_AB_E7_TP1 (THIRD_PARTY) try 1 refused (100004743497521, ContactPerson required, nothing created), try 2 (100004743500452, own test); GAPFILL_AB_E7_TP2F (100004743498985, fresh F (v1.0.0)); GAPFILL_AB_E7_TP3R (100004743500558, re-test R (v1.0.1))
notes: Expenses batch 07 (sitting 4). Assessment said WRITTEN ONLY (partner credentials). Judged NOT unsafe: key is TravelPartnerCode + TravelPartnerName, so an own PREFIX name is a new record; no real partner addresses, account or sign-on link are sent; no booking sites, so no employee sees it. Finding (VERIFIED by round F): rows of the same partner code share partner-level columns: the new THIRD_PARTY row with empty SSOLink cleared the placeholder SSOLink of own row TP1; the live GET_THERE row did not change. v1.0.1: Step 1 STOPS when a live row uses PARTNER; no placeholder SSOLink; Step 4 explains a change on own earlier rows and checks no live row changed. Round R PASS (added 1, changed 0). Own row TP1 now has an empty SSOLink (own test row, left as is). Suggestions NOT applied: count the unzipped files in Step 1; echo rc after the import; add the R run to the worked example; say backslash ZIP paths are fine.
