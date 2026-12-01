# CHANGELOG - journal-sources
- 26/11/2026 Own live test FSCRT_SS_GF_JS1: FSM ProcessId 4489745, Succeeded 1/1, compare PASS, REST journalSourcesLOV found it.
- 26/11/2026 Fresh test FSCRT_SS_GF_JS1F: ProcessId 4489798, PASS.
- Fixes after JS1F: python -> python3; mkdir of the run folder; sign-in only when needed; `<RUN>/before/*.zip`; full read-back commands with the exact PASS line; flags checked in the after export (the LOV shows names only); screen options mapped to columns (GUESS); status written with an icon.
- 26/11/2026 Re-test FSCRT_SS_GF_JS1R: ProcessId 4489838, PASS, no wrong sentence reported.
- Tester suggestions not applied (no error): filter `links[].href` from REST output before showing it (server address); the export script prints the environment name; mention XlaApprovalFlag; F/L effective date rules and the 25-character limit stay GUESS.
- Records read back by the filler with REST (FSCRT_SS_GF_JS1, JS1F, JS1R: count 3).
