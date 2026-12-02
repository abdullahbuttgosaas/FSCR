# Changelog

- 2026-12-02 v1.0.0 written and tested by AB (batch 02).
- Own try 1: ProcessId 100004743540122 refused, FA_API_SHARED_INVALID_NOTNULL (Calendar Name); nothing created.
- Prerequisites: fiscal year GAPFILL_AB_F2_FY1 (ProcessId 100004743540423) and calendar GAPFILL_AB_CA1 (24 periods, ProcessId 100004744497410).
- Own try 2 GAPFILL_AB_F2_PI1 on GAPFILL_AB_CA1: ProcessId 100004744499412, PASS; compare indexes 0 -> 1.
- Fresh test GAPFILL_AB_F2_PI1F: ProcessId 100004744497562, RESULT PASS (reused GAPFILL_AB_CA1). No wrong sentence.
- Tester suggestions not applied: say a handed new FY/CAL may go unused when a PREFIX calendar exists; before count now at least 1; print exit codes; an 18-character name was also accepted; say the builder key on FA_CALENDAR.csv checks CAL is new.
