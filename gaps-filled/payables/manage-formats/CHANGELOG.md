# CHANGELOG - Manage Formats

## 2026-11-26 (sitting 2, batch 03)
- Export (ProcessId 100004743459585): IBY_FORMAT.csv 213, translation 213, validation assignments 219, values 20.
- Own test FSCRT_AK_GF_FM1 (IBY_FD_PAYMENT, seeded wire template): ProcessId 100004743460387, 1 row processed,
  0 failed; compare formats 213 -> 214, translations 213 -> 214, validations unchanged.
- Fresh test F: FSCRT_AK_GF_FM1F, ProcessId 100004743461090, PASS (214 -> 215).
- Fix after F (tester): the template lookup could pick an earlier TEST format listed first; the skill now says
  to copy the template from a SEEDED row (SeededFlag Y). The uniqueness check now says the match must be
  exact and that a re-used code would update an existing format. "(unknown)" statuses noted as normal.
- Retest R: FSCRT_AK_GF_FM1R, ProcessId 100004743462139, PASS (215 -> 216), no wrong sentence.
- Tester suggestions not applied: sign-in command; maximum code/name length; which start date; validations
  and CodeMapGroupCode untested (GUESS); Windows variant; label worked-example counts as historical.
