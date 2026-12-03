# CHANGELOG: Manage Contract Types: Intercompany Billing Indicator

## 1.0.0 (2026-12-03, AA)
- First version. Own test `FSCRT_AA_GF_CTIC1`, ProcessId 100004744519418: PASS.
- Fresh F: `FSCRT_AA_GF_CTICF`, ProcessId 100004744523077: PASS, no wrong sentence.

## Tester suggestions (not applied)
- Step 4 could use the full business object names of the log ("Contract Type Additional Party" ...).
- The Step 5 one-liner breaks if the block is nested inside another quoted `bash -c '...'`; run it as written.
