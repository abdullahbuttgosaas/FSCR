# Batch 05 result: Receivables gap fill (sitting 3, initials AM, prefix FSCRT_AM_GF_)

| Start | Finish | Working minutes | Waiting minutes |
|---|---|---:|---:|
| 03/12/2026 14:39 | 03/12/2026 14:58 | 78 | 32 |

| # | Task | Status | Working min | Waiting min | Test records | Own import ProcessId | Fresh test ProcessId |
|---:|---|---|---:|---:|---|---|---|
| 1 | AR_MANAGE_BALANCE_FORWARD_BILLING_CYCLES | tested | 12 | 4 | FSCRT_AM_GF_BF1, _BFF | 100004743562223 | 100004743563234 |
| 2 | ORA_IEX_MANAGE_COLLECTIONS_SCORING | tested | 15 | 4 | FSCRT_AM_GF_CS1, _CSF | 100004744527685 | 100004743561786 |
| 3 | AR_MANAGE_RECEIVABLES_LOOKUPS | tested | 21 | 8 | FSCRT_AM_GF_RL1, _RLF, _RLR | 100004743563157 | 100004743560905, retest 100004743562309 |
| 4 | IEX_MANAGE_COLLECTORS | failed | 19 | 12 | none created | 3 tries, all refused | n/a |
| 5 | IEX_MANAGE_COLLECTIONS_LOOKUPS | failed | 11 | 4 | none created | 1 try, refused | n/a |

Tested loads: 0 failed rows; compare 0 removed or changed everywhere; only FSCRT_AM_GF_ rows added (billing cycles
and scoring by task export; Receivables lookups by REST `standardLookups`, because this task's export lists no types).

## Problems and findings
- Balance forward billing cycles: RECURRING + MONTHLY + RepeatMonthly 1 + LastDay Y loaded on the first try.
- Collections scoring: copying a seeded score (with copy_record_rows.py) and disabling it loads the score and all
  its child rows in one import.
- New lookup types need a ModuleId (JBO-27014). ModuleKey does not fill it. For Receivables it is read live by REST
  from a seeded Receivables lookup type. No Advanced Collections lookup type is visible by REST, so Collections
  lookups FAILED (no module ID can be read, and an ID must never be guessed or copied).
- Collectors FAILED: every try was refused with EMP_GROUP_REQUIRED ("You must enter an employee name"), with no
  person and with a PersonNumber read live by REST. The CSV has no employee-name column.
- The collectors export holds e-mail addresses and person numbers: the card tool refused evidence that showed them,
  so that evidence holds column names only.
- Fresh testers asked for a warning that export file names show the environment name; noted as a suggestion.

## What is left
49 of 74 missing tasks open (23 tested, 2 failed). Batch 06 next in this sitting.
