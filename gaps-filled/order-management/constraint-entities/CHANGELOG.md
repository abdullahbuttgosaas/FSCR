# CHANGELOG - Manage Constraint Entities (DOO_MANAGE_CONSTRAINT_OBJECTS)

## 2026-12-01 (sitting 2, batch 03)
- Skill written from the live export; own test FSCRT_AK_GF_CE1 (PRTSK, seeded DOO_BillOnlyGenericProcess / DOO_Invoice / DOO_Create_Billing_Lines, only referenced): export 100004743506919, import 100004743516077 (1 row, 0 failed), after-export 100004743517112: 2 new rows, 0 existing changed.
- Fresh test F: FSCRT_AK_GF_CEF: export 100004743517196, import 100004743514421, after-export 100004743515801: 2 new rows, 0 changed. PASS, no wrong sentence.
- Tester suggestions, not applied (no wrong step): ProcessId is the first line of read_import_log.py; judge by the last Request ID status line; export folders also hold a .txt; add a mkdir line; leave the Context column empty; reword the prerequisite sentence about copying process values.
