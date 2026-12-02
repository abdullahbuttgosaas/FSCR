# CHANGELOG - Manage Order Attributes That Identify Change (DOO_MANAGE_ORDER_ATTRIBUTES_IDENTIFYING_CHANGE)

## 2026-12-01 (sitting 2, batch 04)
- Own test FSCRT_AK_GF_TT1: export 100004743527407, import 100004743528074 (TlsAttributeDetailSetupVO 1 row, 0 failed), after-export 100004744484659: 1 new row, 0 changed.
- Fresh test F (FSCRT_AK_GF_TTF): import 100004744486136, after-export 100004743528128: 1 new row, 0 changed. PASS. Unclear: CSV column list left out the audit columns; the task type check folder <RUN>/tt was not named in the folder note.
- Wording fixed (column list names CreatedBy/LastUpdatedBy; folder note lists <RUN>/tt). Re-test R (FSCRT_AK_GF_TTR): import 100004744484794, after-export 100004744487056: 1 new row, 0 changed. PASS, no wrong sentence.
- Tester R suggestions (not applied): say that --find on the task type also lists matches in other task type CSVs, which can be ignored; say the package file name printed is safe.
