# CHANGELOG: Associate Source Organization with Inventory Organization (GoSaaS gap fill)

## 1.0.0 (2026-12-06, AB, sitting 6 batch 12): FAILED
- Skill written in full (CSV route, REST read-back fields VERIFIED).
- Try 1 CSV O1 <- Test Inv Org N01: refused SourceOrganizationId isn't valid (ProcessId 100004743578600).
- Second own organization GAPFILL_AB_IN6_O2 created with MasterOrgCode O1 (ProcessId 100004743589467); Oracle made it self-mastered.
- Try 2 CSV O2 <- O1 (same business unit): same refusal (ProcessId 100004744556262).
- Try 3 REST PATCH invOrgParameters of O2: HTTP 400, same text.
- After-export: no row added, existing changed 0. Next step in STATUS.md notes.

## 1.1.1 (2026-12-07)
- Notes only, from the fresh tester (no re-test needed, the run passed): the export row count grows (5 before our load); for own organizations the name equals the code.
- Tester suggestions not applied: note that `--grep <ORG>` also matches rows where `<ORG>` is the From side; note export wait times.

## 1.1.0 (2026-12-07, AB, sitting 8 batch 15): TESTED
- Cause found: the source needs a shipping network from source to destination. Prerequisite 3 now checks it (export of INV_MANAGE_INTERORGANIZATION_PARAMETERS) and points to the interorganization-parameters skill.
- Try 4 (same row as try 2, O2 <- O1, network O1 -> O2 now present): OK, ProcessId 100004744563078; REST SourceType 1, source O1; export compare PASS (5 -> 6).
- Fresh test F (Sonnet): PASS, O4 <- O3, ProcessId 100004743590807; Claude read back by REST.
