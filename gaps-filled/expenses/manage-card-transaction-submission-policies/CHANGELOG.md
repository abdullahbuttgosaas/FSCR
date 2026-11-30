# Changelog: Manage Corporate Card Transaction Submission Policies (GoSaaS gap fill)

- own test: `GAPFILL_AB_B15_BU3 (CC_TRX_AGE_LIMIT 45)` ProcessId 100004743497296
- fresh F (v1.0.0): `GAPFILL_AB_B15_BU4F (40)` ProcessId 100004743499088
- re-test R (v1.0.1): `GAPFILL_AB_B15_BU5R (35)` ProcessId 100004744457165
- Version 1.0.1 is final. Round F (v1.0.0) PASS but reported 2 wrong/unclear sentences: the RUN git check passes on a folder that does not exist yet (no 'create RUN first'), and Step 4 PASS did not prove the value. Fixed in v1.0.1 (mkdir first; value check with bu_rows.py on the second export; 'Total Objects Processed' line listed). Round R (v1.0.1) PASS, value check 1 row, no wrong sentence.
- Tester suggestions not applied: say whether --key BuName may be used when the unit has no other settings; say RUN must be empty is not checked; note the metadata XML is listed but never opened.
