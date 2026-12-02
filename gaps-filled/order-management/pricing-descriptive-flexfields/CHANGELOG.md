# CHANGELOG - Manage Pricing Descriptive Flexfields (ORA_QP_MANAGE_PRICING_DESCRIPTIVE_FLEXFIELDS)

## 2026-12-01 (sitting 2, batch 04)
- Own test FSCRT_AK_GF_C1: export 100004744482967, import 100004743528090 (DescriptiveFlexfieldSD.xml 2 rows, 0 failed), after-export 100004744485871: 1 new context, 0 changed.
- Fresh test F: export 100004744486201, import 100004744484768, after-export 100004744487045: 1 new context, 0 changed. PASS. Wording fixed after F (both flexfield skills): the build tool may print the two CSVs in either order; a narrow command lists only flexfield codes instead of --samples 3 on every CSV; which flexfield to pick if several; 'existing context rows' plural; dropped the ProcessId hedge.
- Re-test R: export 100004743527559, import 100004743528320, after-export 100004744487218: 1 new context, 0 changed. PASS, no wrong sentence.
- Tester suggestions (not applied): say whether 14 characters is a limit (it is only the tested length, as the table says); say export_task.sh needs or creates the folders.
