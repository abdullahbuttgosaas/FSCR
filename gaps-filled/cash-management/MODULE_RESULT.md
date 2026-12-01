# Cash Management: module result

Filled by AB with Claude. Prefix `GAPFILL_AB_C<batch>_`. Gap list: 19 Cash Management rows of `gaps-filled\gap_index.csv` (17 route only, 2 neither; see `my_gaps.csv`). Order and first judgement from the read-only assessment `CASH_MANAGEMENT_ASSESSMENT.md` (2026-11-30).

## Cumulative counts (all sittings)
| Status | Tasks |
|---|---:|
| tested | 13 |
| written (unsafe to test) | 3 |
| failed | 2 |
| screen-only | 1 |
| open (left) | 0 |
| **Total** | **19** |

Working minutes all sittings: **150** (19 tasks); waiting minutes: **72**. **Module finished: every task has a final status.**

## Sitting 2 (2026-12-01, batches 03 and 04)

### Counts this sitting
9 tasks worked (the last 9 open): **3 tested**, **3 written (unsafe to test)**, **2 failed**, **1 screen-only**. 0 left.

### Tasks
| Batch | Task | Status | Working min | Waiting min |
|---|---|---|---:|---:|
| 03 | Manage Bank Statement Transaction Creation Rules | tested | 9 | 4 |
| 03 | Manage Cash Transaction Type Mapping | tested | 12 | 6 |
| 03 | Manage Payment Instruments | tested | 11 | 4 |
| 03 | Manage Bank Accounts | failed | 16 | 14 |
| 03 | Manage Cash Positioning and Forecasting Transaction Grouping | written (unsafe) | 6 | 2 |
| 04 | Specify Cash Positioning and Forecasting Options | written (unsafe) | 5 | 2 |
| 04 | Review Predictive Cash Forecasting Data Extraction Options | written (unsafe) | 4 | 2 |
| 04 | Manage Financing Programs | failed | 6 | 2 |
| 04 | Create Cash Positioning Report | screen-only | 4 | 3 |
| | **Total** | | **73** | **39** |

Wall clock 16:30 to about 17:25. Details: `BATCH_03_RESULT.md`, `BATCH_04_RESULT.md`.

### Failed tasks: cause and next step
| Task | Proven cause | Next step |
|---|---|---|
| Manage Bank Accounts | Our own legal entity is refused as account owner: REST `HTTP 400 AccountOwnerOrgId isn't valid`; CSV `JBO-27014 AccountOwnerOrgId / AccountOwnerPartyId required` (2 CSV tries, ProcessIds 100004743506456, 100004743506599). The legal entity exists and is accepted for payment instruments. It has 0 data grants, while others have Cash Manager grants. The test user sees 0 bank accounts (the LOV shows 20), so no read-back either. | AB decides whether the test user may get a Cash Manager data grant on `GAPFILL_AB_B14_LE1`. Then re-run skill Step 3 once and read back by REST. |
| Manage Financing Programs | REST `financingPrograms` GET gives HTTP 403 (2026-11-30 and 2026-12-01); the CSV export flag is N. No POST was sent, as AB asked. | AB asks the environment owner for the financing programs privilege for the test user. Then run the skill from Prerequisite 1. |

### Written (unsafe to test): why
All three are environment-wide cash positioning setup with no CSV delete and no old value to restore (all exports are empty: cash positioning is not set up).
- **Options:** one global row.
- **Forecasting extraction:** one global row, tied to the options row.
- **Transaction grouping:** a dimension of the one cube.

They need an environment where cash positioning is ours, or the owner's written OK.

### Test records created (all new, nobody uses them)
- Transaction creation rules `GAPFILL_AB_C3_TR1/TR2F`: no accounting, on own legal entities `GAPFILL_AB_B14_LE1/LE2F` and own codes `GAPFILL_AB_C1_TC1/TC2F`, on no bank account.
- Payment methods `GAPFILL_AB_C3_PM1/PM3F/PM4R`: Cash Management use only, Payables and Receivables use N, no usage rules. Each has a DISBURSEMENT mapping to MSC. (`PM2F` was never created: network drop.)
- Payment instruments `GAPFILL_AB_C3_PI1/PI2F`: VISA / CARD, USD, own legal entity and own bank, Payables use N, no business unit use.
- Nothing was created for bank accounts, financing programs, options, grouping or the report.

### Findings
1. Bank account owner needs data access: the owner check fails for a legal entity with no Cash Manager data grant, and bank account reads (REST and export) are filtered the same way. `cashBankAccountsLOV` still lists accounts and is the fallback existence check.
2. Payment methods by CSV need `EndDate`. Without it the row is refused with `FND_CMN_TO_ERLY_EQ_FRM_DATE`.
3. Network drops happened twice (a REST connect timeout, and an import with no ProcessId). Each time we checked for about 10 minutes that nothing was created, then retried with a new name (or after proof).
4. The payment instrument lookups (`ORA_CE_PAYMENT_NETWORK_TYPE`, `ORA_CE_PAYMENT_INSTRUMENT_TYPE`) cannot be read by REST. VISA / CARD were accepted, but the skill marks them GUESS.
5. Fresh testers found 1 wrong sentence, in the mapping skill (fixed in v1.0.2 and re-tested). Creation rules and payment instruments passed with no wrong sentence.

### What is left
No open task. Later, each needing AB first:
- the 2 failed tasks (data grant; financing privilege);
- the 3 written-unsafe tasks (an environment we own).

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
