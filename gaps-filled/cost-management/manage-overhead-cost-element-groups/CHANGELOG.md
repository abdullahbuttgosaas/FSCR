# CHANGELOG

- 2026-12-03 v1.0.0 written by AB from the live export and own test GAPFILL_AB_CM2_OG1 (cost organization with the account's grant, element GAPFILL_AB_CM1_CE1), ProcessId 100004743560139.
- 2026-12-03 fresh test F: GAPFILL_AB_CM2_OG2F (element GAPFILL_AB_CM1_CE2F), ProcessId 100004743560231, PASS.
- 2026-12-03 v1.0.1: Prerequisite 2 now checks the cost element in the CST_MANAGE_COST_ELEMENTS export (with the command and a retry rule); the F tester found that this task's own export lists only elements already in a group.
- 2026-12-03 re-test R: GAPFILL_AB_CM2_OG3R (element GAPFILL_AB_CM1_CE1), ProcessId 100004743560253, PASS; no wrong sentence.
- Notes: own try 1 on a cost organization without a grant (ProcessId 100004744524864) refused FND_CMN_INVALID_ATTRB_API_SERV 'CostOrganizationId isn't valid' (nothing created); the account's dataSecurities show one Cost Accountant grant; try 2 on that cost organization passed. Fresh F PASS but found a wrong sentence: Prerequisite 2 said a new element can be checked in this task's own export (it lists only elements already in a group). Fixed in v1.0.1 (check in the cost elements export, with the command); R re-test PASS, no wrong sentence.
- Tester suggestions not applied (each would need a re-test): code blocks write python3 (the placeholder line says python on Windows); counts in Step 1 read as fixed.
