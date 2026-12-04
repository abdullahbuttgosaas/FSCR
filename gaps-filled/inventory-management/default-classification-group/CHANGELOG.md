# CHANGELOG: Default Classification Group

## 2026-12-04 (sitting 5, batch 08)
- Read-only export: min-max planning package (10 CSVs); 1 group before.
- Own test FSCRT_HF_GF_CG1: ProcessId 100004743570856, 0 failed objects; after-export 2 groups, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- The task exports the whole min-max package; the object it owns is the classification group. A NEW group of my own is created; the default setting is not changed.
- Fresh test F (FSCRT_HF_GF_CG1F, ProcessId 100004743574099): PASS. Reported: package list mismatch (ASSIGNMENT_ORG is not a translation), the import log's 0-row line, and an unused <TODAY> placeholder. Fixed.
- Fresh test R (FSCRT_HF_GF_CG1R, ProcessId 100004743571835): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): show a glob form for the export zip in commands.
