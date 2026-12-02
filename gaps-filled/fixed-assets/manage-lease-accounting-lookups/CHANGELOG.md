# Changelog

- 2026-12-02 v1.0.0 written and tested by AB (batch 01).
- Own test GAPFILL_AB_F1_LL1 on ORA_FLA_OBLIGATION_TYPE_CODE: ProcessId 100004744496903, PASS; REST codes 3 -> 4; export code + translation added.
- Fresh test GAPFILL_AB_F1_LL1F: ProcessId 100004744498168, READBACK PASS, compare PASS. Tester reported a real fault: Step 4 compare printed the translation row (with the creating user name) as its key.
- v1.0.1: Step 4 compare gets --key FUN_APP_GENERIC_LOOKUP_TRANSLATION.csv=LookupCode+Language (checked on own run: prints CODE+US only).
- R re-test v1.0.1 GAPFILL_AB_F1_LL1R: ProcessId 100004744498377, PASS; tester found a literal 
 in the compare command. v1.0.2: real line break.
- R re-test v1.0.2 GAPFILL_AB_F1_LL2R: ProcessId 100004744499579, PASS; tester reported misleading sentences (export said empty before; meaning not compared by the script; "before" label). v1.0.3: export can hold fewer codes than REST, meaning checked by eye, counts wording.
- R re-test v1.0.3 GAPFILL_AB_F1_LL3R: ProcessId 100004744499769, READBACK PASS (7 -> 8), compare PASS. No wrong sentence.
- Tester suggestions not applied: before-counts grow (snapshots in the text); payload check after Step 2; rotate types / avoid ORA_FLA_OPTIN_OPTIONS; list Total Objects Processed in the word-for-word list; check RUN is empty; grep .out for HTTP 401/403; say rest_call.py uses the cached sign-in.
