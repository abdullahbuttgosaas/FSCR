# CHANGELOG - subledger-application
- 03/12/2026 Try 1 FSCRT_SS_GF_SA1 with JeSourceKey = new short name: ProcessId 4509757 Failed FND_CMN_CMPLT_FLDS; nothing created.
- 03/12/2026 Try 2 FSCRT_SS_GF_SA2 with own journal source FSCRT_SS_GF_JS1: ProcessId 4509773 Succeeded 16/16, compare PASS added 32 changed 0.
- 03/12/2026 Fresh test 1 FSCRT_SS_GF_SA3F: ProcessId 4509867 Failed XLA_AB_JESOURCE_NOT_UNIQUE (brief reused JS1, already taken by SA2); nothing created.
- 03/12/2026 Fix: one unused journal source per application is now VERIFIED, with an export check; worked example notes JS1 is taken.
- 03/12/2026 Fresh test 2: journal source FSCRT_SS_GF_JS2F (4509890, PASS), application FSCRT_SS_GF_SA4F (4509908, Succeeded 16/16, compare PASS added 32 changed 0).
- 03/12/2026 Small fixes from the tester: list of custom applications command, compare by --prefix <APP>, 16 characters loaded, harmless "Formula" 0-row log line.
