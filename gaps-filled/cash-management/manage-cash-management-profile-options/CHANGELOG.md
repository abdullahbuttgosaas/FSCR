# Changelog: Manage Cash Management Profile Options (GoSaaS gap fill)

- 1.0.0 (2026-12-01, AB): written after own test (try 1 ProcessId 100004743505566 refused FND-4686 with the user name; try 2 ProcessId 100004744460075 PASS with the SCIM id). Fresh F user GAPFILL_AB_B11_U2F ProcessId 100004744459416: PASS, 1 wrong sentence.
- 1.0.1 (2026-12-01, AB): builder sentence corrected (it cannot see USER values; REST check is the only guard); 'would update it' labelled GUESS; REST reads use limit=500 and print hasMore; Step 4 sets PYTHONUTF8. Script docstring and usage fixed the same way. Re-test R USER GAPFILL_AB_B11_U3R = N (100004744459461, re-test R (v1.0.1)); CE_DISABLE_BANK_VAL USER GAPFILL_AB_B11_U1 = N (100004743500990, re-test R2 (v1.0.2)).
- 1.0.2 (2026-12-01, AB): recovery line reads REST, not the export; Step 4 filter prints hasMore; placeholder list fixed. Re-test R2 CE_DISABLE_BANK_VAL USER GAPFILL_AB_B11_U1 = N, ProcessId 100004743500990: PASS, no wrong sentence.
- Tester suggestions not applied: extra Step 4 count check; mention the PRODUCT level row; unattended-approval note; add R runs to the worked example.
