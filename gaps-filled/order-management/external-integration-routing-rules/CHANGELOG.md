# CHANGELOG - Manage External Integration Routing Rules for Sales Orders (ORA_DOO_MANAGE_EXTERNAL_INTEGRATION_VIB_ROUTING_RULES)

## 2026-12-03 (sitting 3, batch 06)
- Read-only export 100004744539116: 4 CSVs, one EILRouting row each; 9 rules, all active (they route fulfillment requests of real orders); the package also holds `DOO_WEB_SERVICE_DETAILS.csv` (the connectors, 2 rows).
- Safe ways tried: a new PREFIX record is not possible (one fixed dictionary per task; rules are XML inside it); test-and-restore disproven by the round trip on the same package type (Manage Product Transformation Rules): unchanged import 100004743566145, after-export 100004744540088 not identical (internal UpdateNumber counters rewritten).
- SKILL.md written in full (export VERIFIED; build/import/read back GUESS, using rule_dictionary_tool.py); not loaded. Status written (unsafe to test).
