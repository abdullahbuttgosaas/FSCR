# CHANGELOG: Manage Shipping Document Sequences

## 2026-12-01 (sitting 4, batch 07)
- Read-only export: FND_APP_DOCSEQ.csv, ORA_FND_APP_DOCSEQ_ASSIGNMENT.csv; 0 sequences before.
- Own test FSCRT_HF_GF_SDS1: ProcessId 100004744491854, 0 failed objects; after-export 1 sequence, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- Try 1 without ModuleId refused (JBO-27014 ModuleId required, ProcessId 100004743535561); export confirmed nothing created. ModuleId found live: lookup ORA_WSH_ASN_STATUS carries the same ModuleId as the existing legal entity shipping sequences. Try 2: ProcessId 100004744491854, OK.
- Fresh test F (FSCRT_HF_GF_SDS1F, ProcessId 100004744492385): PASS. Reported: where to read ModuleId in module.json; 17-character name loaded; generic wording (compare list, name-check line, today). Fixed.
- Fresh test R (FSCRT_HF_GF_SDS1R, ProcessId 100004743536728): PASS. Reported wrong sentence: the values were said to come from 'the shipping sequences Oracle shows', but this task's export held none (they came from the legal entity sequences). Fixed.
- Fresh test R2 (FSCRT_HF_GF_SDS1R2, ProcessId 100004744492448): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): read the ProcessId from the 'Started setup task CSV import process' line first; check load.zip with inspect_export.py before importing.
