# Changelog: Manage Contract Cancellation Reasons (GoSaaS gap fill)

- 1.0.0 (2026-12-01, AB): written from the template of this batch after own test `GAPFILL_AB_PF1_CR2` ProcessId 100004744482178 (try 1 `CR1` lost to a network drop before a ProcessId; nothing created, checked for 10 minutes).
- 1.0.1 (2026-12-01, AB): same wording fixes as the other batch-01 lookup skills (both export cases, defaults for MEANING/DESC, row counts, code count, worked example counts). Fresh F `GAPFILL_AB_PF1_CR3F` ProcessId 100004744482227: PASS, no wrong sentence.
- Tester suggestions not applied: give a ready after-export block in Step 4 instead of 'repeat Step 1'; set shell variables (CODE, MEANING, DESC) once per block; add the export line to the row-count block; check MEANING/DESC length and | or = in the builder; show a second worked-example row for a repeat run; cross-check the REST code count with the export code rows; a command to check RUN is empty and outside git.
