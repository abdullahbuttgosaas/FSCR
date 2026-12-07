# CHANGELOG: Manage Collections Note Type (IEX_MANAGE_COLLECTIONS_NOTE_TYPE)

## 1.0.0 (2026-12-07, AB, batch 07)
- Skill written (GoSaaS gap fill, not official FSCR).
- Own live test: GAPFILL_AB_AR7_CNT1, ProcessId 100004743592195. REST READBACK PASS (codes 74 -> 75, type unchanged); log 2 rows, 0 failed; export compare RESULT PASS.
- Fresh test (Sonnet, no context): GAPFILL_AB_AR7_CNT2F, ProcessId 100004744559897. PASS (Sonnet, no help): codes 76 -> 77, READBACK PASS, compare RESULT PASS (its first export made no ZIP after WinError 10060; re-run worked as the skill says).
- Tester notes applied as notes (no re-test needed, tester passed): create RUN with mkdir; use the new export folder name in later steps after a NO ZIP re-run; Bash line for the MEANING default.
