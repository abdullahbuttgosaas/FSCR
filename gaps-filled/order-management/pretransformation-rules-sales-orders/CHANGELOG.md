# CHANGELOG - Manage Pretransformation Rules for Sales Orders (ORA_DOO_MANAGE_PRETRANSFORMATION_VIB_RULE_SETS)

## 2026-12-03 (sitting 3, batch 05)
- Read-only export 100004744535715: 4 CSVs, one PreDefault row each; 0 rules; the export of this task holds exactly the same dictionary as Manage Pretransformation Defaulting Rules (VERIFIED: identical XML).
- Safe ways tried: a new PREFIX record is not possible (one fixed dictionary per task; rules are XML inside it); test-and-restore disproven by the round trip on the same package type (Manage Product Transformation Rules): unchanged import 100004743566145, after-export 100004744540088 not identical (internal UpdateNumber counters rewritten).
- SKILL.md written in full (export VERIFIED; build/import/read back GUESS, using rule_dictionary_tool.py); not loaded. Status written (unsafe to test).
