# Manage Maintenance Value Sets: changelog

- 2026-12-02 v1.0.0 (AB): export try 1 HTTP 500, try 2 OK; own test GAPFILL_AB_M1_VS1 (ProcessId 100004743537440) with the Maintenance ModuleId read live: compare PASS, REST count 1.
- 2026-12-02 fresh F GAPFILL_AB_M1_VS2F (100004744495360): PASS. Unclear: "leave them empty" (the export files hold rows); one row listed with two codes.
- 2026-12-02 v1.0.1: both fixed. R GAPFILL_AB_M1_VS3R (100004744494544): PASS, no wrong sentence.
- Suggestions not applied: show the `single:` output form of rest_read.py for one-item reads; say whether Description needs the prefix (it does not).
