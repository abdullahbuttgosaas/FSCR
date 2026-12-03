# CHANGELOG

- 2026-12-03 v1.0.0 written by AB from the live export and own test row for own project-tracked plant GAPFILL_AB_MF_O3F + an active project, ProcessId 100004744526554 (try 1 on a plant without project tracking, 100004744527038, refused); helper check: own organization GAPFILL_AB_CM4_O1 (100004743560476) and its row (100004744525524).
- 2026-12-03 own try 1 (100004744527038) refused: organization without project tracking; try 2 GAPFILL_AB_MF_O3F (100004744526554) PASS; helper check GAPFILL_AB_CM4_O1 (org 100004743560476, row 100004744525524).
- 2026-12-03 fresh test F: GAPFILL_AB_CM4_O2F (org 100004744525588, row 100004743560516) PASS; Step 1 used undefined <NAME>; helper picked a non-prefix template by default.
- 2026-12-03 v1.0.1: <NAME> defined; project_plant_row.py --prefix; notes on 4 objects, project number format, REST flag.
- 2026-12-03 R re-test: GAPFILL_AB_CM4_O3R (org 100004744527397, row 100004743560563) PASS, no wrong sentence (one after-export dropped the connection, re-run into a new folder).
- Tester suggestions not applied (each would need a re-test): repeat the 're-run the export into a new folder when there is no ZIP (also after a dropped connection)' rule in Step 4; helpers could print 'no zip' instead of a traceback; mention the ORA_INV_ORG_PARENT_FOR_INVORG.csv file name.
