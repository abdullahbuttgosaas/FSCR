# CHANGELOG: Manage Project Foundation Attachment Categories

## 1.0.1 (2026-12-01, AA)
- Step 4: success lines listed in the real order (In progress, 1 row, Completed successfully, 0 rows, totals) and a note that `read_import_log.py` exits 1 on its false FAIL. Reported by all 7 fresh F testers of the attachment-category skills.
- Step 1: after earlier runs only `FND_APP_ATTACHMENT_CATEGORY.csv` lists categories; the entity CSV stays 0. Reported by the PJF fresh tester.
- Re-test R: `FSCRT_AA_GF_PFAR`, ProcessId 100004744490476: PASS, no wrong sentence.

## 1.0.0 (2026-12-01, AA)
- First version. Own test `FSCRT_AA_GF_PFA2`, ProcessId 100004744489075: PASS. Earlier try FSCRT_AA_GF_PFA1 (ProcessId 100004744490045) with ModuleId empty: nothing created.
- Fresh F: `FSCRT_AA_GF_PFAF`, ProcessId 100004743530535: PASS.

## Tester suggestions (not applied)
- Add a one-line command that prints the existing CategoryName values in Step 1 (the builder refuses duplicates anyway).
- Say that GAPS is `<FSCR>/gaps-filled` in this pack; quote `--prefix`/`--name` values; add a closing "nothing left running" check.
- Mention that the worked example started from 0 rows, a shared environment shows earlier test categories.
