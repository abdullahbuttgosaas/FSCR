# Cash Management, batch 03 result (AB, sitting 2)

## Time log (2026-12-01)

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Read context, plan, sign-in (waiting 1) | 16:30 | 16:38 | 8 |
| 5 read-only exports + REST probes (waiting) | 16:38 | 16:41 | 3 |
| Bank accounts: 4 tries, network wait, data access check | 16:41 | 16:55 | 9 working + 5 waiting |
| Creation rule own test (first try) | 16:43 | 16:45 | 2 working + 2 waiting |
| Own payment method (2 tries) + mapping own test | 16:45 | 16:50 | 4 working + 3 waiting |
| Payment instrument own test (first try) | 16:58 | 17:00 | 2 working + 2 waiting |
| Skills written (5) | 16:50 | 17:05 | 15 |
| Fresh F tests (3 agents in parallel) | 17:01 | 17:06 | 5 |
| Mapping: network drop in F, 10-minute check, wording fix, fresh F2, fix, re-test R | 17:05 | 17:21 | 4 working + 12 waiting (fresh runs and checks) |
| Cards, evidence, tracker | 17:10 | 17:15 | 5 |

## Table

| Task | Status | Route | Working min | Waiting min | Test records / ProcessIds |
|---|---|---|---:|---:|---|
| CE_MANAGE_BANK_STATEMENT_TRANSACTION_CREATION_RULES | tested | FSM CSV | 9 | 4 | GAPFILL_AB_C3_TR1 (100004744470145); fresh F TR2F (100004743512857) PASS |
| CE_MANAGE_CASH_TRANSACTION_TYPE_MAPPING | tested | FSM CSV (+ own payment method by FSM CSV) | 12 | 6 | own method GAPFILL_AB_C3_PM1 (try 1 100004743512496 refused; try 2 100004744460983) + mapping (100004743512507); F PM2F network drop, nothing created; F2 PM3F (method 100004743514077, mapping 100004743514087) PASS, 1 wrong sentence; re-test R PM4R (method 100004743514097, mapping 100004744470756) PASS |
| ORA_CE_MANAGE_PAYMENT_INSTRUMENTS | tested | FSM CSV | 11 | 4 | GAPFILL_AB_C3_PI1 (100004743512663); fresh F PI2F (100004744470504) PASS |
| CE_MANAGE_BANK_ACCOUNTS | failed | FSM CSV; REST tried | 16 | 14 | none created; CSV tries 100004743506456, 100004743506599 refused; REST 400 |
| ORA_CE_MANAGE_CASH_POSITIONING_AND_FORECASTING_TRANSACTION_GROUPING | written (unsafe to test) | FSM CSV | 6 | 2 | none (not loaded) |

## Problems and findings

- **Bank accounts, failed.**
  - Oracle refuses our own legal entity `GAPFILL_AB_B14_LE1` as the account owner:
    - REST: `HTTP 400 AccountOwnerOrgId isn't valid`.
    - CSV: `JBO-27014 AccountOwnerOrgId / AccountOwnerPartyId required`. This stays even with `AccountClassification=INTERNAL`, `BankBranchNameT`, and the legal entity name in `Name` and `LegalEntityNameT`.
  - The same legal entity works as owner of a payment instrument, so the check is specific to bank accounts.
  - `dataSecurities` shows 0 grants on that legal entity, while others hold Cash Manager grants.
  - The test user sees 0 bank accounts, while 20 exist in `cashBankAccountsLOV`, so a read-back is impossible too.
  - Next step: AB decides on a Cash Manager data grant for the test user on the test legal entity. Granting a real user data access is outside our rules.
- **Bank account try 1** hit a network connect timeout. `cashBankAccountsLOV` lists all 20 accounts, and the filter was proven on a known row. NAME was absent for over 10 minutes before try 2.
- **Creation rules:** a rule with `AccountingFlag=N` needs no business unit, ledger or GL segments. Built on our own legal entity and our own transaction code.
- **Mapping:**
  - Needs our own payment method. It is made by FSM CSV (`IBY_MANAGE_PAYMENT_METHODS`) with Cash Management use only. `EndDate` is required (`FND_CMN_TO_ERLY_EQ_FRM_DATE`).
  - The first fresh test lost its connection before a ProcessId ("Remote end closed connection without response"). Nothing was created: methods stayed at 45 in 3 exports up to about 10 minutes later.
  - The next run used a new name, so even a late landing could not be a second load of the same record.
  - F2 found one wrong sentence ("compare prints --key warnings"). It was fixed in v1.0.2 and re-tested.
  - The skill header said 1.0.0 while F2 ran on the 1.0.1 text (generator version list); fixed.
- **Payment instruments:**
  - VISA / CARD were accepted and stored.
  - Their lookups (`ORA_CE_PAYMENT_NETWORK_TYPE`, `ORA_CE_PAYMENT_INSTRUMENT_TYPE`) return 0 rows by REST, so the codes are labelled GUESS.
  - Payables use, pooling and business unit uses are off.
- **Grouping, written-unsafe:** it is a dimension of the environment's one cash positioning cube. There is no CSV delete and no old value, and the slot and source codes are not published.
- **Stray file:** a REST describe call with `--output /dev/null` wrote `E:\dev\null` (about 300 KB of describe JSON). The safety check blocked deleting it: AB to delete `E:\dev` by hand.

## What is left

Nothing in this batch: all 5 tasks have a final status.
