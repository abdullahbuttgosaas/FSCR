# Expenses batch 03 result (sitting 2, 2026-11-30)

Module: Expenses. Filled by AB with Claude. Prefix `GAPFILL_AB_E3_` (personal expense uses own card expense type codes `GAPFILL_AB_E1_CET*`). Work folder outside the repo (`gw\expgf\s2`).

## Time log
| Step | Start | Finish | Minutes |
|---|---|---|---:|
| Sign-in and read-only exports of the 10 sitting tasks (waiting) | 17:54 | 17:57 | 3 |
| Own live tests: travel rules (2 tries), 2 lookups, personal expense, mapping rule | 17:57 | 18:04 | 7 |
| Skills (5) from the shared template | 18:00 | 18:07 | 7 |
| Fresh round F (5 in parallel) | 18:07 | 18:11 | 4 |
| Wording fixes v1.0.1 (shared export line, travel, personal), re-tests R, travel R2 (v1.0.2) | 18:11 | 18:20 | 9 |
| Read back of all batch-03 records (3 exports, 2 REST reads); cards, evidence | 18:20 | 18:33 | 4 |

## Tasks
| Task | Status | Working min | Waiting min | Test records (ProcessId) |
|---|---|---:|---:|---|
| Manage Travel Itinerary Validation Rules | tested | 15 | 4 | TVR1 (100004743493321), TVR2 (100004743492636), TVR3F (100004743493345), TVR4R (100004743494795), TVR5R (100004744454941) |
| Manage Expense Report Auditing Lookup Types | tested | 8 | 3 | ARS1 (100004743491667), ARS2F (100004743491754) on EXM_AUDIT_REASON |
| Manage Corporate Card Issuer Product Codes | tested | 8 | 3 | MPC1 (100004743494512), MPC2F (100004743494779) on EXM_MC_PRODUCT_CODE |
| Manage Personal Expense Categorization | tested | 11 | 3 | E1_CET1 (100004743494530), E1_CET2F (100004743491767), E1_CET3R (100004743492687) marked personal |
| Manage Corporate Card Expense Type Mapping Rules | tested | 12 | 3 | MAP1 (100004744454829), MAP2F (100004743491740), MAP3R (100004743491953) |

All travel rule sets hold disabled rules and no travel partner. Minutes are each task's share of the batch.

## Problems and findings
1. **Keep every file in the ZIP.** Travel try 1 sent only the 2 rule files (`--only`): `Completed with errors` (`getChildNodes() ... element is null`), yet the set and its 7 rules were created. Try 2 with all files: clean.
2. Auditing lookup types and product codes are seeded extensible types found by REST `standardLookups q=LookupType LIKE '%EXM%'`; the export is the Financials generic package with module scope EXM (all Expenses types in one file).
3. Personal expense: the real key is LookupType + LookupCode; only own test codes were marked personal.
4. **Wording:** round F 5 of 5 PASS; wrong sentences found in travel (2), personal (2) and the shared export block (Step 1 second block lacked the export line). Fixed (v1.0.1, travel v1.0.2); the final rounds found no wrong sentence.

## What is left
See BATCH_04_RESULT.md.
