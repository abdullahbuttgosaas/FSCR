# CHANGELOG: Manage Releases

## 1.0.2 (2026-12-03, AA)
- v1.0.2: the front-matter description said 'with lookup codes read live by REST' for a skill that reads no lookup (reported by the Products F tester; true for all rows-written skills of this template without lookups).
- Re-test R: `FSCRT_AA_GF_RL2R`, ProcessId 100004743567605: PASS, no wrong sentence.

## 1.0.1 (2026-12-03, AA)
- Template wording fixed in v1.0.1 after the fresh tests (one tester's report, same template): the sentence 'the audit columns are left empty (VERIFIED: Oracle accepts them empty)' was wrong (these exports have no audit columns) and the JBO-26041 audit note did not apply; DESC/START placeholders listed but unused; the NO ZIP retry folder added to Step 5; row_check wording for runs without columns.
- Re-test R: `FSCRT_AA_GF_RLR`, ProcessId 100004744540882: PASS, no wrong sentence.

## 1.0.0 (2026-12-03, AA)
- First version. Own test `FSCRT_AA_GF_RL1`, ProcessId 100004744540628: PASS.
- Fresh F: `FSCRT_AA_GF_RLF`, ProcessId 100004743568029: PASS (no wrong sentence).

## Tester suggestions (not applied)
- Say near the top that a shared environment's export already holds earlier test rows (the 'Counts grow' note covers it).
- List the CSV columns in the export's own header order.
- Check one more column in row_check where it adds proof (e.g. MultiplierNum, NumOfPeriods).
