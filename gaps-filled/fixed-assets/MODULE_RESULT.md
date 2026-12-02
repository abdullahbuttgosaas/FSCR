# Fixed Assets: module result

Filled by AB with Claude. Prefix `GAPFILL_AB_F<batch>_`. Gap list: 18 Fixed Assets rows of `gaps-filled\gap_index.csv` (all route only; see `my_gaps.csv`).

## Cumulative counts (all sittings)
| Status | Tasks |
|---|---:|
| tested | 11 |
| written (unsafe to test) | 7 |
| failed | 0 |
| screen-only | 0 |
| open (left) | 0 |
| **Total** | **18** |

Working minutes: **133** (18 tasks); waiting minutes: **65**. **Module finished in one sitting: every task has a final status.**

## Sitting 1 (2026-12-02, batches 01 to 04)

Wall clock about 17:35 to 18:55. Details: `BATCH_01_RESULT.md` to `BATCH_04_RESULT.md`.

### Tasks
| Batch | Task | Status | Working min | Waiting min |
|---|---|---|---:|---:|
| 01 | Manage Bonus Rules | tested | 9 | 3 |
| 01 | Manage Ceilings | tested | 8 | 3 |
| 01 | Manage Depreciation Methods | tested | 11 | 4 |
| 01 | Manage Fixed Assets Lookups | tested | 7 | 3 |
| 01 | Manage Lease Accounting Lookups | tested | 9 | 3 |
| 02 | Manage Fixed Assets Profile Options | tested | 11 | 5 |
| 02 | Manage Fixed Assets Descriptive Flexfields | tested | 10 | 4 |
| 02 | Manage Lease Accounting Configuration Descriptive Flexfield | tested | 9 | 4 |
| 02 | Manage Lease Accounting Transaction Descriptive Flexfield | tested | 9 | 4 |
| 02 | Manage Asset Price Indexes | tested | 11 | 5 |
| 03 | Manage Payment Increase Configuration | written (unsafe) | 4 | 3 |
| 03 | Manage Property Configuration | written (unsafe) | 4 | 3 |
| 03 | Manage Asset Category Aliases | written (unsafe) | 4 | 3 |
| 03 | Manage Asset Key Aliases | written (unsafe) | 4 | 3 |
| 03 | Manage Asset Location Aliases | written (unsafe) | 4 | 3 |
| 04 | Manage Cash Generating Units | tested | 11 | 6 |
| 04 | Manage Lease Accounting Configuration | written (unsafe) | 4 | 3 |
| 04 | Manage Asset Distribution Sets | written (unsafe) | 4 | 3 |
| | **Total** | | **133** | **65** |

### Written (unsafe to test): why
Every one has a proof try that Oracle refused (nothing created); the reason is on its own card.
- **Lease Accounting (payment increase, property, configuration):** each needs a business unit with Lease Accounting system options. None exists (`ORA_FLA_SYSTEM_OPTION.csv` 0 rows). Own test business units have no ledger. Turning Lease Accounting on for a real business unit is a shared setting that cannot be put back.
- **Category, key and location aliases:** need a deployed Fixed Assets key flexfield structure instance named in System Controls. Both exports are empty; Oracle answers `Unable to find the StructureInstanceCode`. System Controls is one enterprise row with no delete: it uses up a permanent slot.
- **Distribution sets:** need a real asset book (`FA_SHARED_BOOK_NOT_EXIST`). A book needs System Controls first (permanent slot).

Next step for all 7: test on an environment where Fixed Assets and Lease Accounting are already set up.

### Test records created (all new, nobody uses them)
- Bonus rules `GAPFILL_AB_F1_BR1/BR1F`; ceilings `GAPFILL_AB_F1_CL1/CL1F`; depreciation methods `GAPFILL_AB_1/GAPFILL_AB_F` (12-character code limit).
- Lookup codes (disabled): `GAPFILL_AB_F1_LK1/LK1F` on FA_MASS_ADD_PREPARE_RULES; `GAPFILL_AB_F1_LL1/LL1F/LL1R/LL2R/LL3R` on ORA_FLA_OBLIGATION_TYPE_CODE.
- USER-level ORA_FA_ENABLE_GASB34 = Y for own test users `GAPFILL_AB_B11_U1/U2F/U3R/U4R` (U4R made in this sitting, no roles). SITE not touched.
- Disabled flexfield contexts, not deployed: `GAPFILL_AB_F2_CX1/CX1F` (FA_BONUS_RULES, ATTRIBUTE15), `CX2/CX2F` (FLA_PAYMENT_TEMPLATES_ALL, ATTRIBUTE_CHAR1), `CX3/CX3F` (FLA_LEASE_OBLIGATIONS_DFF, ATTRIBUTE_CHAR1).
- Fiscal year `GAPFILL_AB_F2_FY1`, calendar `GAPFILL_AB_CA1`, price indexes `GAPFILL_AB_F2_PI1/PI1F`.
- Disabled cash generating units `GAPFILL_AB_F4_CG1/CG1F/CG2R` on the non-book code `GAPFILL_AB_NOBOOK`.

### Findings
1. **Fixed Assets is not set up on this environment:** no System Controls, key flexfield structures, books, categories, keys or locations. Tasks that hang off those can only be written.
2. **Lease tables refuse ATTRIBUTE15** (FND-2637); use ATTRIBUTE_CHAR1. FA tables take ATTRIBUTE15.
3. **Cash generating units:** the import does not check the book code.
4. **False IMPORT: FAIL** from `read_import_log.py` when the last total line is "0 rows" (depreciation methods): every object "Completed successfully" is the pass.
5. **FA lookups** never show in the task export; REST is the proof. Lease lookup exports hold fewer codes than REST.
6. **Profile options:** the export lists an option only after a first import and never shows USER values.
7. Fresh testers found wrong sentences in 3 skills (lease lookups, profile options, cash generating units). Every fix was re-tested; the last test of each skill found no wrong sentence.

### What is left
No open task. The 7 written-unsafe tasks need an environment with Fixed Assets and Lease Accounting set up.
