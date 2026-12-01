# CHANGELOG - storage-parameters
- 01/12/2026 Judged first as possibly unsafe (Oracle's rows drive GL process storage); safe way used instead: a new row with a test object name. Own test FSCRT_SS_GF_SP1: ProcessId 4502980, Succeeded 1/1, compare PASS (added 1, 0 changed).
- Fresh test FSCRT_SS_GF_SP1F: ProcessId 4503012, PASS, no wrong sentence.
- Tester suggestions not applied: skip FSCRT_ rows when copying sizes; 16 characters also load; --match is a substring match; PctFree may stay blank.
