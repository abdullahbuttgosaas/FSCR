# CHANGELOG - Manage Payables Document Sequences

## 2026-11-26 (sitting 2, batch 03)
- Export (ProcessId 100004744435657): FND_APP_DOCSEQ.csv 0 rows, assignment 0 rows (headers only). Read-only
  exports of FND_MANAGE_DOCUMENT_SEQUENCES (100004743459713) and FND_MANAGE_DOCUMENT_SEQUENCE_CATEGORIES
  (100004744435751) had no Payables rows.
- Own test FSCRT_AK_GF_DS1: try 1 ProcessId 100004743459633 refused, JBO-27014 "Attribute ModuleId in
  DocumentSequencesEO is required"; ModuleId found live in REST genericLookups (PAY GROUP / AP); try 2
  ProcessId 100004743460416, 1 row processed, 0 failed; compare 0 -> 1; REST documentSequences 1 item.
- Fresh test F: FSCRT_AK_GF_DS1F, ProcessId 100004743462078, PASS (1 -> 2, REST 1 item).
- Fix after F (tester): `<APPLICATION_ID>` was used in rows.json but missing from the Placeholders table;
  added. Also: name length wording (maximum not tested); note that the export may hold earlier test rows and
  that "(unknown)" statuses are normal.
- Retest R: FSCRT_AK_GF_DS1R, ProcessId 100004743462154, PASS (2 -> 3, REST 1 item), no wrong sentence.
- Tester suggestions not applied: exact sign-in command; full 12-column assignment header; Windows
  `python` + PYTHONUTF8=1 variant; server vs local date for StartDate; pass line for inspect_export; note
  that test sequences stay (no delete).
