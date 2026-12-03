# CHANGELOG - Manage Product Transformation Rules (DOO_MANAGE_TRANSFORMATION_RULES)

## 2026-12-03 (sitting 3, batch 05)
- Re-opened (status written) and judged again against the unsafe rule. Read-only export 100004744538693.
- Safe way 1 (new PREFIX record): not possible; order processing reads only the ProdTransform dictionary; rules are XML in it.
- Safe way 2 (test-and-restore): unchanged round trip import 100004743566145 (RuleDictionarySetup 1 row, 0 failed), after-export 100004744540088: NOT identical (UpdateNumber 199->95 and linked UpdateNumber 950->969; rules 0->0, rest equal). Restore cannot give back the old value: stays written (unsafe).
- Side effect, reported: the seeded ProdTransform dictionary now carries those two new internal counter values; its rules and content are unchanged. No further import was made.
- SKILL.md rewritten: Build rows/Import/Read back with rule_dictionary_tool.py (add-rule, restore, compare), the round-trip proof, the new 'what would make it safe'.

## 2026-12-01 (sitting 2, batch 04)
- Read-only export; safe ways checked (new PREFIX record, test-and-restore) and none possible; SKILL.md written, not loaded. Unsafe to test: the import overwrites the one shared rule dictionary row (ProdTransform, held in 4 CSVs of the package, used by the transformation, pretransformation, process assignment and approval rules of every order). Rules are XML inside one cell, so no new PREFIX record exists. Test-and-restore not proven: unknown whether the import keeps version and id, and other people's orders would run through the changed dictionary meanwhile. Safe with: an environment of your own, or the dictionary owner's agreement plus a proven unchanged round trip first. Export 100004744484648.
