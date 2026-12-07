# Demo result: Manage Freight Terms Lookup (2026-12-08, AB)

| Item | Value |
|---|---|
| Task | PO_MANAGE_FREIGHT_TERM_LOOKUP - Manage Freight Terms Lookup |
| Skill | `gaps-filled/procurement/manage-freight-terms-lookup/SKILL.md` |
| Test record | lookup code `GAPFILL_AB_DEMO_FRT1` ("GAPFILL AB Demo Freight Terms 1") on type `FREIGHT TERMS` |
| ProcessId | 100004743603090 (2 rows processed, 0 failed, IMPORT: PASS) |
| Read-back | REST: codes 2 -> 3, added only my code, removed 0, changed 0, type unchanged; second export holds the code: PASS |
| Screen path | Setup and Maintenance > Procurement (offering) > Procurement Foundation > Manage Freight Terms Lookup > search type FREIGHT TERMS > code GAPFILL_AB_DEMO_FRT1 in the list. Also the Freight Terms list on a purchase order's Terms. |
| Screenshots | demo-screens/01_export.png, demo-screens/02_skill.png (03/04 skipped at AB's request; 05_fusion skipped: no Fusion browser sign-in) |

fresh test, evidence, card, tracker and index still to do
