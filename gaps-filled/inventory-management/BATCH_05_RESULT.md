# Batch 05: Inventory Management gap fill (sitting 3)

| Start | Finish | Working minutes | Waiting minutes |
|---|---|---:|---:|
| 01/12/2026 17:46 | 01/12/2026 18:17 | 94 (sum over 5 tasks, incl. re-tests) | 45 (sum over 5 tasks; tasks ran in parallel) |

Sign-in: 01/12/2026 17:33 (still valid for the whole batch; no 401/403).

| Task | Status | Working min | Waiting min | Own test record (ProcessId) | Fresh tests (ProcessId) |
|---|---|---:|---:|---|---|
| ORA_MANAGE_MIN_MAX_CLASSIFICATION_GROUPS | tested | 17 | 8 | FSCRT_HF_GF_MMC1 (100004743518951) | MMC1F 100004744477555, MMC1R 100004744480396 |
| INV_MANAGE_ABC_CLASSES | tested | 15 | 8 | FSCRT_HF_GF_ABC1 (100004744476644) | ABC1F 100004744479119, ABC1R 100004744478345 |
| WSH_MANAGE_TRANSPORTATION_SCHEDULES | tested | 30 | 14 | assignment for carrier FSCRT_HF_GF_CAR1 (carrier 100004744475285; assignment 100004743519680) | CAR1F 100004744479385, CAR1R 100004744479786, CAR2R 100004743524214, CAR3R 100004743526691 |
| PO_MANAGE_INVENTORY_ORG_LOCATIONS | tested | 19 | 8 | FSCRT_HF_GF_LOC1 (100004743519257) | LOC1F 100004744477590, LOC1R 100004743520353 |
| INV_MANAGE_ABC_CLASSIFICATION_SETS | tested | 13 | 7 | FSCRT_HF_GF_ACS1 (100004744473889) | ACS1F 100004744478931 |

Also re-tested: WSH_MANAGE_SHIPPING_EXCEPTIONS (batch 03) after the shared wording fix below: EXC1R 100004743520335, PASS.

## Problems and findings
- Hierarchical package (min-max classifications): the seeded Default group row was copied unchanged into the ZIP
  with the new build option --keep-parent; after-export shows it changed 0.
- Locations: four CSVs with composite keys (GroupingKey); template_row.py got --substr and --drop to copy a
  location under a new code and drop internal ids.
- Transportation schedules: the assignment code has no prefix (CARRIER-<party number>-CARRIER); an own test
  carrier is created first as a prerequisite; party number read by REST hubOrganizations.
- Shared template wording fix: Step 4 claimed "no REST resource exists (VERIFIED 404)" where Rules said "not
  checked". Fixed in the affected skills and re-tested (including Shipping Exceptions from batch 03).
- Subinventories (not loaded): subinventory codes are limited to 10 characters, so a new one cannot carry the
  FSCRT_HF_GF_ prefix. Left open with that reason in my_gaps.csv for a naming decision. Shipping zones were
  exported but not started (zone geographies are a long chain); left open.

## What is left
48 of 73 missing tasks.
