# CHANGELOG - intercompany-balancing-rules
- 01/12/2026 Own live test: copied an existing rule on a test chart, source FSCRT_SS_GF_JS1, category FSCRT_SS_GF_JC1, start 2026/12/01 -> ProcessId 4502947, Succeeded 1/1, compare PASS (added 1, 0 changed).
- Fresh test (source JS1F, category JC1F): ProcessId 4502963, PASS, no wrong sentence.
- Tester suggestions not applied: the script takes rows[0] (filter on the chart is safer); --match/--prefix are substring matches (JS1 also matches JS1F); <DR>/<CR> unused in the copy route; "same key would update" not marked VERIFIED/GUESS.
