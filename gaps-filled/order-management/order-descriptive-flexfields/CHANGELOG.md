# CHANGELOG - Manage Order Descriptive Flexfields (DOO_MANAGE_ORCHESTRATION_DESCRIPTIVE_FLEXFIELDS)

## 2026-12-01 (sitting 2, batch 04)
- Own test FSCRT_AK_GF_C1: export 100004744485687, import 100004743527493 (DescriptiveFlexfieldSD.xml 2 rows, 0 failed), after-export 100004743528107: 1 new context, 0 changed.
- Fresh test F: export 100004744485962, import 100004743527525, after-export 100004744486313: 1 new context, 0 changed. PASS. Wording fixed after F (both flexfield skills): the build tool may print the two CSVs in either order; a narrow command lists only flexfield codes instead of --samples 3 on every CSV; which flexfield to pick if several; 'existing context rows' plural; dropped the ProcessId hedge.
- Re-test R: export 100004744484835, import 100004744487201, after-export 100004744486349: 1 new context, 0 changed. PASS, no wrong sentence.
- Tester suggestions (not applied): say whether 14 characters is a limit (it is only the tested length, as the table says); say export_task.sh needs or creates the folders.
