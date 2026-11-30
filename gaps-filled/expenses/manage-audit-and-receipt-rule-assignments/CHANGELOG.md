# Changelog: Manage Expense Report Audit and Receipt Rule Assignments (GoSaaS gap fill)

- own test: `GAPFILL_AB_E5_RA1 assigned to GAPFILL_AB_B15_BU1` ProcessId 100004743500170
- fresh F (v1.0.0): `GAPFILL_AB_E5_RA2F -> GAPFILL_AB_B15_BU2F` ProcessId 100004743497354
- re-test R (v1.0.1): `GAPFILL_AB_E5_RA3R -> GAPFILL_AB_B15_BU5R` ProcessId 100004744457154
- Version 1.0.1 is final. Round F (v1.0.0) PASS with no wrong sentence. The shared RUN wording (create RUN before the git check) and row-count wording were changed in v1.0.1 for all batch 05 skills, so round R ran: PASS, no wrong sentence.
- Tester suggestions not applied: '6 / 2 or more'; say why the builder key (BuName) and the compare key (BuName+RuleName) differ; ProcessIds are not in time order.
