# Batch 11 result: Inventory Management (sitting 6, AB, prefix GAPFILL_AB_)

## Time log (UTC, 2026-12-06; whole sitting, 12 tasks in 3 batches)
| Time | Step |
|---|---|
| 13:13–13:20 | Sign-in, exports of the 12 tasks, flexfield and data-security reads |
| 13:20–13:30 | Own value set GAPFILL_AB_IN6_VS1, 5 own flexfield contexts, own data-access grant, own organization O1 |
| 13:30–13:56 | Own subinventories GFAB1/GFAB2, 4 parameter loads (diagnosis of refusals, column compare), source organization 3 tries (failed), O2 |
| 13:56–14:40 | 12 SKILL.md written, fresh tests F, R, R2 (wording fixes between rounds), cards, evidence script |
| 14:40–18:02 | Waiting: usage limit (4 testers stopped without importing; relaunched in clean folders after a new sign-in) |
| 18:02–18:21 | Final retests (flexfields to R6, parameters to R3/R4), read backs, cards, evidence, tracker, reports |

## Tasks
| Task | Status | Working min | Waiting min | Own test (ProcessId) | Fresh tests (ProcessId) |
|---|---|---|---|---|---|
| WSH_MANAGE_SHIPPING_DESCRIPTIVE_FLEXFIELDS | tested | 18 | 30 | GAPFILL_AB_IN6_CTX5/SEG5 (own, 100004743578362) | (F (100004743578448), R (100004743578562), R2 (100004744557017), R3 (100004744558839), R4 (100004744560388), R5 (100004744557226), R6 (100004744557496) |
| INV_MANAGE_SUBINVENTORIES_AND_LOCATORS | tested | 20 | 30 | GFAB1 + GFAB2 in GAPFILL_AB_IN6_O1 (100004743578466); GFAB5 in O2 for testers | (F (100004744559003), R (100004744559063), R2 (100004744560453), R3 (100004744561519), EL-R2 (100004744557410), EL-R3 (100004744560968), EL-R4 (100004743591117), EL-R5 (100004744557636) |
| ORA_INV_MANAGE_INTERSUBINVENTORY_PARAMETERS | tested | 20 | 30 | GAPFILL_AB_IN6_O1 GFAB1 -> GFAB2 (100004743589048; try 1 100004743578508 refused: StartDate required) | (F (100004744559017), R (100004744557086), R2 (100004744556884), R3 (100004744560830), R4 (100004743591026) |
| RCV_MANAGE_RECEIVING_PARAMETERS | tested | 20 | 30 | GAPFILL_AB_IN6_O1 (100004743579794) | (F (100004743578734), R (100004744559509), R2 (100004744561687), R3 (100004744559671) |
| WSH_MANAGE_SHIPPING_PARAMETERS | tested | 20 | 30 | GAPFILL_AB_IN6_O1 (100004744556253; tries 100004744550877, 100004743578549, 100004743589150 refused: WeightUomClass, PickSequenceRuleId, GroupByFobFlag required; then column compare with working row M000) | (F (100004743579989), R (100004744559488), R2 (100004744559595), R3 (100004744561962), R4 (100004743591409) |

Every load was for an own GAPFILL_AB_ record; all records read back by Claude (export compare: only prefix rows added, existing changed 0; REST where named in STATUS.md).

## Problems and findings
- Subinventory codes are at most 10 characters: code GFAB<n>, GAPFILL_AB_ name in the description.
- Testers made their own organizations O3-O6 with the subinventory skill (`plant_row.py`); a tester found the template's expired-lot quarantine columns were copied; the module `plant_row.py` now leaves them out.
- Shipping parameters needed WeightUomClass, PickSequenceRuleId and GroupByFobFlag (3 refusals, then column compare with a working row); intersubinventory parameters needed StartDate.
- Wrong sentences fixed and re-tested: a stop rule that does not hold for intersubinventory parameters (many rows per organization), 'the last lines of .out say why' (the error can be the first line).
- Tester points kept as suggestions are in each STATUS.md / CHANGELOG.md.

## What is left
12 open tasks (see MODULE_TRACKER.csv), 1 failed (source organization association, next step in its STATUS.md), 4 screen-only.
