# Batch 09 result: Inventory Management (sitting 5)

## Time log (UTC, 2026-12-04)
| Time | Step |
|---|---|
| 19:34–19:37 | Test items created by REST itemsV2 (master + organization): ITM1, ITM2 (transaction-enabled), CNT1 (container) |
| 19:37–19:40 | 5 packages, imports, diagnoses (item defaults: 3 tries; packing: 2 tries; exports after each refusal), after-exports, compares |
| 19:40–19:42 | 5 SKILL.md written |
| 19:42–19:45 | Fresh tests F (5 in parallel) |
| 19:45–19:48 | Fixes (organization choice, order note, column values, row key, placeholders); retests R |
| 19:48–19:51 | Fixes (order of export vs item creation, prefix-item lookup); retests R2 |
| 19:51–19:55 | STATUS, CHANGELOG, evidence, tracker, reports |

## Tasks
| Task | Status | Working min | Waiting min | Own test (ProcessId) | Fresh tests (ProcessId) |
|---|---|---|---|---|---|
| ORA_INV_MANAGE_UNITS_OF_MEASURE_USAGES | tested | 20 | 9 | usage of item FSCRT_HF_GF_ITM1 (100004744542244) | F UU1F (100004743574289), R UU1R (100004743575475), R2 UU1R2 (100004744543036) |
| ORA_MANAGE_ITEM_SPECIFIC_UOM_CONVERSIONS | tested | 19 | 9 | EA→Doz for ITM1 (100004743575338) | F UC1F (100004743575449), R UC1R (100004743573472), R2 UC1R2 (100004744542662) |
| INV_MANAGE_ITEM_TRANSACTION_DEFAULTS | tested | 21 | 11 | default for ITM2 (100004743574233; tries 100004743573259, 100004743571877 refused) | F ITD1F (100004743571926), R ITD1R (100004743571980), R2 ITD1R2 (100004743575560) |
| ORA_INV_MANAGE_INVENTORY_CONSUMPTION_RULES | tested | 19 | 9 | rule for ITM1 (100004743574206) | F CR1F (100004743574298), R CR1R (100004744542519), R2 CR1R2 (100004744543045) |
| WSH_MANAGE_DEFAULT_PACKING_CONFIGURATIONS | tested | 22 | 10 | CNT1 for ITM2 (100004743575403; try 100004743575386 refused) | F CNT1F (100004744542418), R CNT1R (100004743575484), R2 CNT1R2 (100004744542646) |

Each fresh tester created its own test item(s) by REST itemsV2 (HTTP 201 in the master and the organization; count 2 afterwards). All records read back by Claude with the export compare (only prefix rows added, existing changed 0).

## Problems and findings
- One own test item unlocks the item-scoped tasks: items are data, created by REST itemsV2 (GET first, POST in the item master, then in the organization). PrimaryUOMValue takes the UOM code (EA), not the name.
- Item transaction defaults need a transaction-enabled item (MaterialTransactionEnabledFlag) and an active storage subinventory.
- Packing configurations need ObjectVersionNumber 1 (JBO-26041 otherwise; the lesson from earlier batches applied).
- The FSCR REST client printed an unreadable (compressed) error body for HTTP 400 on POST; a small local helper decoded it for the diagnosis (not part of the skills).
- Tester notes left as suggestions: add a `limit` to the prefix-item lookup, move the Order note to the top of Prerequisites, separate placeholders for the two packing items.

## What is left
24 open tasks (see MODULE_TRACKER.csv), 4 screen-only.
