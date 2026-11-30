# Cash Management: module result

Filled by AB with Claude. Prefix `GAPFILL_AB_C<batch>_`. Gap list: 19 Cash Management rows of `gaps-filled\gap_index.csv` (17 route only, 2 neither; see `my_gaps.csv`). Order and first judgement from the read-only assessment `CASH_MANAGEMENT_ASSESSMENT.md` (2026-11-30).

## Cumulative counts (all sittings)
| Status | Tasks |
|---|---:|
| tested | 10 |
| written (unsafe to test) | 0 |
| failed | 0 |
| screen-only | 0 |
| open (left) | 9 |
| **Total** | **19** |

Working minutes all sittings: **77** (10 tasks, about 8 per task); waiting minutes: **33**.

## Sitting 1 (2026-11-30 to 2026-12-01, batches 01 and 02)

### Counts this sitting
10 tasks worked: **10 tested**, 0 written, 0 failed, 0 screen-only. Sitting limit (10) reached.

### Tasks
| Batch | Task | Status | Working min | Waiting min |
|---|---|---|---:|---:|
| 01 | Manage Banks | tested | 7 | 3 |
| 01 | Manage Bank Branches | tested | 10 | 4 |
| 01 | Manage Bank Statement Transaction Codes | tested | 6 | 3 |
| 01 | Manage Bank Statement Reconciliation Matching Rules | tested | 6 | 3 |
| 01 | Manage Bank Statement Reconciliation Tolerance Rules | tested | 6 | 3 |
| 02 | Manage Bank Statement Reconciliation Rule Sets | tested | 6 | 3 |
| 02 | Manage Cash Management Lookups | tested | 6 | 3 |
| 02 | Manage Cash Management Profile Options | tested | 9 | 3 |
| 02 | Manage Parse Rule Sets | tested | 13 | 5 |
| 02 | Manage Cash Management Descriptive Flexfields | tested | 8 | 3 |
| | **Total** | | **77** | **33** |

Wall clock 23:50 (2026-11-30) to about 00:35 (2026-12-01). Details: `BATCH_01_RESULT.md`, `BATCH_02_RESULT.md`.

### Test records created (all new, nobody uses them)
- Banks `GAPFILL_AB_C1_BK1/BK2F/BK3R` (US). Branches `GAPFILL_AB_C1_BR1/BR2F/BR3R` (made-up branch numbers that pass the US check digit).
- Transaction codes `GAPFILL_AB_C1_TC1/TC2F/TC3R` (type MSC).
- Matching rules `GAPFILL_AB_C1_MR1/MR2F` and tolerance rules `GAPFILL_AB_C1_TL1/TL2F`.
- Rule sets `GAPFILL_AB_C2_RS1/RS2F/RS3R`, each with one item made from the rules above. They are on no bank account.
- Lookup codes `GAPFILL_AB_C2_LK1/LK2F` on CE_INTERNAL_BALANCE_CODES (disabled).
- USER-level profile values N:
  - CE_USE_EXISTING_BANK_BRANCH for test users `GAPFILL_AB_B11_U1/U2F/U3R`.
  - CE_DISABLE_BANK_VAL for `GAPFILL_AB_B11_U1`.
  - SITE values were not touched.
- Parse rule sets `GAPFILL_AB_C2_PR1/PR2F`, one rule each (uses TC1 and TC2F).
- DFF contexts `GAPFILL_AB_C2_CX1/CX2F`, with segments SG1 (ATTRIBUTE15) and SG2F (ATTRIBUTE14), on CE_EXTERNAL_TRANSACTIONS. They are disabled and were not deployed.

### Findings
1. **Silent child-row drop.** A parse rule with no TrxCode is dropped without any error, and the log still says PASS. Always compare the child file as well.
2. **USER-level profile values need the user's SCIM id.** The user name gives FND-4686. The task export lists SITE values only, so REST is the only read-back.
3. **NextRuleOrder changes on import.** Oracle stores 3 when you send 2 for a one-item rule set. This is not a change to your record.
4. **US branches need a branch number.** It must be 9 digits that pass the check digit.
5. **The parse rule set needed 5 imports, over the 3-try limit.** Tries 4 and 5 each followed a cause I had found, from the error text and then from the export.
6. **Fresh testers found wrong sentences in 5 skills.** Banks, Branches and Codes were fixed in v1.0.1. Rule Sets was fixed in v1.0.1. Profile Options needed v1.0.1 and then v1.0.2. Every fix was re-tested, and the last test of each skill found no wrong sentence.

## What is left (9 tasks, open)
| Task | Why later / next step |
|---|---|
| Manage Bank Accounts | Held back: the test user sees no bank accounts, so the read-back may fail. It needs our own bank and branch (made), a legal entity and bank account access. |
| Manage Bank Statement Transaction Creation Rules | Needs a BU, a legal entity, a ledger with account segments, and our own code. |
| Manage Payment Instruments | Many fields and GL segments; needs our own bank and legal entity. |
| Manage Cash Transaction Type Mapping | Needs our own payment or receipt method. Never re-map an existing one. |
| Manage Cash Positioning and Forecasting Transaction Grouping | Check what the cash positioning options need first. |
| Specify Cash Positioning and Forecasting Options | Held back: likely written only (one global row). |
| Review Predictive Cash Forecasting Data Extraction Options | Likely written only (depends on the options row). |
| Manage Financing Programs | Held back: REST financingPrograms GET gives 403 (missing privilege). Write the skill and record the cause. |
| Create Cash Positioning Report | Likely screen-only; the proof goes on the card. |
