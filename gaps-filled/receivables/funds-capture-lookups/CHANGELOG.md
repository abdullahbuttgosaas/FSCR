# CHANGELOG: Manage Funds Capture Lookups

- 2026-12-02 first try FSCRT_AM_GF_FL1, ProcessId 100004743537691: refused, JBO-27014 ChangeSinceLastRefresh is required (both CSVs); after-export 0 added. Fix: ChangeSinceLastRefresh N in both rows.
- 2026-12-02 written; own test FSCRT_AM_GF_FL2, import ProcessId 100004744494670: 1 row processed (top object), 0 failed; after-export only FSCRT_AM_GF_FL2 rows added, 0 removed or changed.
- 2026-12-02 fresh test (FSCRT_AM_GF_FLF): PASS, ProcessId 100004744495982; no wrong sentence reported.
- Suggestions not applied: name a safe lookup type directly; Oracle fills UpdateStartDate, ModuleKey, ModuleType, ModuleId itself.
