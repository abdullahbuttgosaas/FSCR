# Batch 06 result: Receivables gap fill (sitting 3, initials AM, prefix FSCRT_AM_GF_)

| Start | Finish | Working minutes | Waiting minutes |
|---|---|---:|---:|
| 03/12/2026 14:58 | 03/12/2026 15:12 | 64 | 24 |

| # | Task | Status | Working min | Waiting min | Test records | Own import ProcessId | Fresh test ProcessId |
|---:|---|---|---:|---:|---|---|---|
| 1 | AR_MANAGE_STANDARD_MESSAGES | tested | 11 | 4 | FSCRT_AM_GF_MS1, _MSF | 100004743560934 | 100004743562413 |
| 2 | AR_MANAGE_LATE_CHARGE_SCHEDULES | tested | 13 | 4 | FSCRT_AM_GF_LC1, _LCF | 100004743561924 | 100004743561000 |
| 3 | ORA_AR_MANAGE_CREDIT_CASE_FOLDER_TEMPLATES | tested | 11 | 4 | FSCRT_AM_GF_CF1, _CFF | 100004743562339 | 100004743561988 |
| 4 | ORA_AR_MANAGE_CREDIT_SCORING_MODELS | tested | 12 | 4 | FSCRT_AM_GF_SM1, _SMF | 100004743563413 | 100004743563666 |
| 5 | AR_MANAGE_RECEIVABLES_DISTRIBUTION_SETS | tested | 17 | 8 | FSCRT_AM_GF_DS1, _DSR (DSF stopped before import) | 100004743560957 | retest 100004744527778 |

All loads: 1 row processed (top object), 0 failed, on the first try; after-export compare: only FSCRT_AM_GF_ rows
added (288 detail rows for the case folder template, 2 lines for the late charge schedule), 0 removed or changed.

## Problems and findings
- Four of the five exports were empty before the test (no customer data of that kind); the CSV headers were enough
  to build the rows.
- Late charge schedules reuse the test interest tier FSCRT_AM_GF_IT1 from batch 01 (one line per tier line).
- Credit case folder templates: copied a seeded template with its 288 data-point rows, disabled and not default.
- Distribution sets: the account is sent as segment values joined by line breaks (30 slots), the same form the
  Receivables activities export uses. The first fresh tester stopped before importing because the business unit's
  primary ledger (from REST) had no revenue accounts; the skill now takes the BU and ledger pair from the Receivables
  activities export and reads the chart and account live. Retest passed.
- `rest_read.py` could still show part of the server address when an error message was cut; it now hides the
  address before cutting (all copies updated). Nothing was written to any file.

## What is left
44 of 74 missing tasks open (28 tested, 2 failed). Sitting limit (10 tasks this sitting) reached.
