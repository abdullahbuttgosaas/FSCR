# CHANGELOG: Manage Capitalized Interest Rates

## 1.0.0 (2026-12-08, AA)
- First version (template `scripts/gen/gen_s11_skills.py`). Own test `FSCRT_AA_GF_CIR1`, ProcessId 100004744569844: PASS. Wording: 'rate name name' corrected to 'rate name' before the fresh test.
- First fresh test (stopped session, did not finish, not counted): FSCRT_AA_GF_CIRF (ProcessId not kept by the stopped session).
- Fresh F: `FSCRT_AA_GF_CIR2F`, ProcessId 100004744582182: PASS; reported wrong sentence: the Step 2 expenditure-type check could not print its NOT FOUND branch (r[0] was read before the 'if r' test, so a missing type raised IndexError); 'held 0 rows before the test' read as the expected count.

## 1.0.1 (2026-12-08, AA)
- Fixed: the Step 2 check now tests 'if r' before reading r[0] (prints 'ETYPE NOT FOUND: make it first' for a missing type); the 0-rows line now says later runs add rows.
- Fresh R: `FSCRT_AA_GF_CIR2R`, ProcessId 100004744582358: PASS, no wrong sentence.

## Tester suggestions (not applied)
- Name the verified ETYPE (an own test expenditure type) as the default in Placeholders, or say to reuse your own.
- Say counts are 0 or more rows from earlier runs.
- R tester: say the one 'A total of 1 rows were processed' line sits under the Excluded Expenditure Type object.
- R tester: python3 3.9 also ran every step (kept as a note).
