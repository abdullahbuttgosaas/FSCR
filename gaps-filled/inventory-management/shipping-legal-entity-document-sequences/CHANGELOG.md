# CHANGELOG: Manage Shipping Legal Entity Document Sequences

## 2026-12-01 (sitting 4, batch 07)
- Read-only export: ORA_FND_APP_DOCSEQ_LEGAL.csv, ORA_FND_APP_DOCSEQ_LEGAL_ASSIGNMENT.csv; 28 sequences before.
- Own test FSCRT_HF_GF_LDS1: ProcessId 100004743536477, 0 failed objects; after-export 29 sequences, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Try 1 without ModuleId refused (JBO-27014, ProcessId 100004743536431); export confirmed nothing created. Try 2 with the ModuleId read by REST: ProcessId 100004743536477, OK.
- Fresh test F (FSCRT_HF_GF_LDS1F, ProcessId 100004743536588): PASS. Reported: name-check line wording; where ModuleId sits in module.json; whose 'today'. Fixed.
- inspect_export.py: --grep now ends with ONE total line `matching rows for '<text>': N` (a retester saw one count line per CSV while the skill says 'a final line'); the helper was changed to match the skill.
- Fresh test R (FSCRT_HF_GF_LDS1R, ProcessId 100004743535897): PASS, no wrong sentence left (the count-line point was fixed in the helper).
- Tester suggestions not applied (not errors): say the REST ModuleId should equal the ModuleId column of the exported rows; ProcessIds are not in time order.
