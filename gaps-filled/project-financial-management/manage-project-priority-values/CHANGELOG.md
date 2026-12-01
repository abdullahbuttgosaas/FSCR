# Changelog: Manage Project Priority Values (GoSaaS gap fill)

- 1.0.0 (2026-12-01, AB): written after own test `GAPFILL_AB_PF1_PR1` ProcessId 100004743526771. Fresh F `GAPFILL_AB_PF1_PR2F` ProcessId 100004743526891: PASS with wording notes.
- 1.0.1 (2026-12-01, AB): Step 1 describes both export cases (empty before the first import; type row + all codes after); MEANING/DESC defaults; row-count and code-count commands; scope line output stated; worked example counts made plain. Re-test R `GAPFILL_AB_PF1_PR3R` ProcessId 100004744484193: PASS, no wrong sentence.
- Tester suggestions not applied: give a ready after-export block in Step 4 instead of 'repeat Step 1'; set shell variables (CODE, MEANING, DESC) once per block; add the export line to the row-count block; check MEANING/DESC length and | or = in the builder; show a second worked-example row for a repeat run; cross-check the REST code count with the export code rows; a command to check RUN is empty and outside git.
