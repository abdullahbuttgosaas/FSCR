# CHANGELOG - intercompany-lookups
- 01/12/2026 Probe by REST: FSCRT_SS_GF_LT2 / C2 created in the intercompany-transactions FUN sub-module; the task export did not list it (twice).
- Try 1 (CSV, rows copied from a working GL lookup type, ModuleKey FUN, no ModuleId): ProcessId 4502883, refused: JBO-27014 "Attribute ModuleId in LookupTypeEO is required". Export after: 0 rows.
- Diagnosis: the module id must be given; the refusal names "Financials Common Module"; FUN_TRANSACTION_CLASS / ORA_ERP_CONTROLLED_CONFIG sit in that module. One change.
- Try 2 FSCRT_SS_GF_LT4 / C4 with that module id: ProcessId 4502891, Succeeded; REST type and code count 1. Task export still lists no user types.
- Fresh test FSCRT_SS_GF_LT4F / C4F: ProcessId 4502910, PASS, no wrong sentence.
- Tester suggestions not applied: filter the code read-back output; one ZIP per folder; example values; the export only gives headers.
