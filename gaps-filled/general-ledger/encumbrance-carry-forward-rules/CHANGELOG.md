# CHANGELOG - encumbrance-carry-forward-rules
- 26/11/2026 Try 1 FSCRT_SS_GF_CF1 with ApplicationShortName SQLGL: ProcessId 4489896, refused: JBO-27014 "Attribute ChartOfAccountsId in EncCarryForwardRulesEO is required". Export after: 0 rows (nothing created).
- Diagnosis: the chart is resolved from StructureInstanceCode + KeyFlexfieldCode + ApplicationShortName; Fusion's GL short name is GL. One change.
- Try 2 with GL: ProcessId 4489905, Succeeded 2/2, compare PASS (added 1, 0 changed).
- Fresh test FSCRT_SS_GF_CF1F: ProcessId 4489924, PASS, no wrong sentence.
- Tester suggestions not applied: add <LEDGER NAME> to the placeholders with a ledgersLOV listing; grep ChartOfAccountsId; 16 characters also load; the export may already hold earlier test rules.
