# Changelog: Manage Terms and Conditions of Expense Reimbursement (GoSaaS gap fill)

- own test: `GAPFILL_AB_E5_TC1 code (100004743499051) + GAPFILL_AB_B15_BU1 option and setting` ProcessId 100004743499066
- fresh F (v1.0.0): `GAPFILL_AB_E5_TC2F code (100004743500248) + GAPFILL_AB_B15_BU2F` ProcessId 100004744457073
- re-test R (v1.0.1): `GAPFILL_AB_E5_TC3R code (100004743500336) + GAPFILL_AB_B15_BU5R` ProcessId 100004743498650
- Version 1.0.1 is final. Round F (v1.0.0) PASS but reported 2 wrong sentences: the RUN git check before the folder exists proves nothing, and the own-task check printed 'NO ZIP: run again into a new folder' while the skill says do not retry. Fixed in v1.0.1 (mkdir first; own message 'NO ZIP (expected for this task: do not retry)'; sub-folders made right after RUN). Round R (v1.0.1) PASS, no wrong sentence.
- Tester suggestions not applied: put the sub-folder mkdir inside the Placeholders RUN line; start the RUN commands with the export line; list the unzipped files in B1.
