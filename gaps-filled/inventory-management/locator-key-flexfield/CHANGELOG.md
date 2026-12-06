# CHANGELOG: Manage Inventory Locator Key Flexfield

## 1.0.1 (2026-12-07)
- Notes only, from the fresh tester (no re-test needed, the tester's run passed): structure counts grow as people add structures; the compare list holds structure, segment and value set codes; lower --wait-seconds to fit a shorter tool time limit.
- Tester suggestions not applied: import log dates can be a day behind local time; say how long an export takes (already covered: 1 to 5 minutes).

## 1.0.0 (2026-12-07, AB, sitting 8, batch 15)
- Own test: try 1 refused, FND-2567 segment identifier with underscores (100004744563040), nothing created; try 2 OK, structure GAPFILL_AB_IN8_LKS1 + segment GAPFILL_AB_IN8_LKG1 (identifier GfabIn8Lkg1) on MTLL, ProcessId 100004744557930; REST DEPLOYED 15; export compare PASS (14 -> 15).
- Fresh test F (Sonnet, no context): PASS, GAPFILL_AB_IN8_LKS1F, ProcessId 100004743590794; Claude read back DEPLOYED 16.
