# Manage Manufacturing Plant Data Access for Users: changelog

- 2026-12-03 v1.0.0 (AB): own test user GAPFILL_AB_MF1_U1 + Production Supervisor; POST try 1 (Seattle Manufacturing) refused LOV_SecurityContextValue; try 2 TEST-WO HTTP 201, read back by Userrf.
- 2026-12-03 fresh F GAPFILL_AB_MF1_U2F (GoSaaS Inventory): PASS. Wrong: 'each plant twice, by code and by name'; unclear: name vs code advice, no print command for the answer, read commands without cd/timeout, prerequisite skill Step 1 skipped, Step 5 success line.
- 2026-12-03 v1.0.1: fixed. R GAPFILL_AB_MF1_U3R (Test Inv Org N01): PASS; wrong: 'not in clear pairs' (the list does hold code and name of each plant).
- 2026-12-03 v1.0.2: fixed. R2 GAPFILL_AB_MF1_U4R (SCM Mfg - 002): PASS; wrong: 'two entries per plant' (one entry when code = name, 36 x 2 + 8 x 1 = 80).
- 2026-12-03 v1.0.3: fixed. R3 GAPFILL_AB_MF1_U5R (SCm Mfg Spark 02): PASS, no wrong sentence.
- Suggestions not applied: a plant made minutes ago may not be in the list yet; python in code blocks; timeout on reads; repeat the full call in Step 2; name both rest_call.py copies; the list-is-context-wide GUESS is still untested.
