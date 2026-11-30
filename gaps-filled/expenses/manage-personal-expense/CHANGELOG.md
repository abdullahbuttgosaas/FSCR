# Changelog: Manage Personal Expense Categorization (GoSaaS gap fill)

- own test: `EXM_CARD_EXPENSE_TYPE+GAPFILL_AB_E1_CET1` ProcessId 100004743494530
- fresh F (v1.0.0): `EXM_CARD_EXPENSE_TYPE+GAPFILL_AB_E1_CET2F` ProcessId 100004743491767
- re-test R (v1.0.1): `EXM_CARD_EXPENSE_TYPE+GAPFILL_AB_E1_CET3R` ProcessId 100004743492687
- Version 1.0.1 is final. Round F (v1.0.0) PASS but reported wrong/unclear sentences: Step 1 second block lacked the export line; builder key LookupCode vs real key LookupType+LookupCode not explained; '93 rows' wording. Fixed in v1.0.1; round R (v1.0.1): PASS, no wrong sentence.
- Tester suggestions not applied: say what to do when the prerequisite REST check gives rc not 0; wrap the conditional in the file-count script in brackets.
