# CHANGELOG - subledger-supporting-references
- 01/12/2026 Built by a builder agent: FSCRT_SS_GF_SR1 with the values of a working FA reference, disabled; ProcessId 4503428, Succeeded; compare PASS (added 3, 0 changed).
- Fresh test FSCRT_SS_GF_SR1F: ProcessId 4503477, PASS. Wrong sentence reported: Prerequisite 1 said "round trip of an existing row" (would re-send that row = update). Fixed: copy the VALUES into rows for the new code. Example codes changed to the FSCRT_ pattern; <SOURCE_APP> placeholder added.
- Re-test FSCRT_SS_GF_SR1R: ProcessId 4503513 (import ran during a pause; read back after resume), PASS, no wrong sentence.
- Tester suggestions not applied: substring name check; filter export output; merge the two sentences in Prerequisite 1; count detail rows of the source.
