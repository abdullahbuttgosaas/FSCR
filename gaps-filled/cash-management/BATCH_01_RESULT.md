# Cash Management, batch 01 result (AB, sitting 1)

## Time log

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Exports and own tests (5 tasks) | 23:50 (2026-11-30) | 23:56 | 6 |
| Skills written (v1.0.0) | 23:56 | 23:58 | 2 |
| Fresh F tests (5 agents in parallel) | 23:58 | 00:03 (2026-12-01) | 5 |
| Wording fix (v1.0.1) and R re-tests (3) | 00:04 | 00:08 | 4 |
| Cards, evidence, tracker | after batch 02 own tests | | 3 |

## Table

| Task | Status | Route | Own test | Fresh F | Re-test R |
|---|---|---|---|---|---|
| CE_MANAGE_BANKS | tested | FSM CSV + REST read | GAPFILL_AB_C1_BK1 (100004744458104) | BK2F (100004744458673) PASS, wording notes | BK3R (100004744460058) PASS |
| CE_MANAGE_BANK_BRANCHES | tested | FSM CSV + REST read | GAPFILL_AB_C1_BR1 (try 2, 100004744459011) | BR2F (100004743499896) PASS, wording notes | BR3R (100004743505678) PASS |
| CE_MANAGE_BANK_STATEMENT_TRANSACTION_CODES | tested | FSM CSV | GAPFILL_AB_C1_TC1 (100004743505101) | TC2F (100004743499792) PASS, wording notes | TC3R (100004743500928) PASS |
| CE_MANAGE_BANK_STATEMENT_RECONCILIATION_MATCHING_RULES | tested | FSM CSV | GAPFILL_AB_C1_MR1 (100004743500828) | MR2F (100004743500917) PASS | not needed |
| CE_MANAGE_BANK_STATEMENT_RECONCILIATION_TOLERANCE_RULES | tested | FSM CSV | GAPFILL_AB_C1_TL1 (100004743499694) | TL2F (100004744458682) PASS | not needed |

## Problems and findings

- Branches try 1 (100004744458240) was refused: Branch Number is required for US. Nothing was created. Try 2 used a made-up 9-digit number that passes the US check digit.
- REST cashBanks with `fields=CountryCode` returns HTTP 400. Without `fields` it works (the bank shows CountryName).
- Transaction codes, matching rules and tolerance rules have no REST resource (all names tried gave 404). The export compare is the read-back.
- The fresh testers found wording problems in 3 skills (partial log-line quotes, a key described two ways, a wrong length example, row counts that grow). Fixed in v1.0.1 and re-tested.

## What is left

Nothing in this batch. All 5 tasks are tested.
