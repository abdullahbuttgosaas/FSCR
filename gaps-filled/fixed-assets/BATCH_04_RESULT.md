# Fixed Assets, batch 04 result (AB, sitting 1)

## Time log (2026-12-02)

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Proof tries: cash generating unit, distribution set (in parallel) | 18:29 | 18:31 | 2 working + 3 waiting |
| Cash generating unit found saved: second export and compare | 18:31 | 18:33 | 1 working + 2 waiting |
| Lease Accounting configuration proof try (discount index) | 18:33 | 18:35 | 1 working + 2 waiting |
| Skills written (CGU + 2 written-unsafe) | 18:32 | 18:40 | 8 |
| Fresh F test CG1F, wording fix, re-test R CG2R | 18:34 | 18:50 | 4 working + 7 waiting |
| Cards, evidence, tracker | 18:45 | 18:52 | 5 |

## Table

| Task | Status | Route | Working min | Waiting min | Test records / ProcessIds |
|---|---|---|---:|---:|---|
| FA_MANAGE_CASH_GENERATING_UNITS | tested | FSM CSV | 11 | 6 | GAPFILL_AB_F4_CG1 (100004744498671); fresh CG1F (100004744499796); R CG2R (100004744497840) PASS |
| ORA_MANAGE_LEASE_ACCOUNTING_CONFIGURATION | written (unsafe to test) | FSM CSV | 4 | 3 | none; proof try 100004744498735 refused |
| FA_MANAGE_DISTRIBUTION_SET | written (unsafe to test) | FSM CSV | 4 | 3 | none; proof try 100004743540970 refused |

## Problems and findings
- **Cash generating units:** Oracle does not check `BookTypeCode`. A disabled CGU on the PREFIX non-book code `GAPFILL_AB_NOBOOK` was accepted and saved (no asset book exists here). The skill warns about this and says to check the book before a real load.
- The first fresh tester found one wrong sentence (the shared line about CreatedBy columns, which this file does not have). Fixed in v1.0.1 and re-tested clean.
- **Lease Accounting configuration:** Oracle refuses a discount index until the business unit has Lease Accounting system options (`FUN_FUNCON_DISC_IND_SYS_SET_ER`). None exist; making them is a shared setting that cannot be put back.
- **Distribution sets:** Oracle checks the book (`FA_SHARED_BOOK_NOT_EXIST`). A book needs System Controls (one enterprise row, uses up a permanent slot).

## What is left
Nothing in this batch.
