# Batch 04 result: Receivables gap fill (sitting 2, initials AM, prefix FSCRT_AM_GF_)

| Start | Finish | Working minutes | Waiting minutes |
|---|---|---:|---:|
| 02/12/2026 16:24 | 02/12/2026 16:34 | 55 | 20 |

| # | Task | Status | Working min | Waiting min | Test records | Own import ProcessId | Fresh test ProcessId |
|---:|---|---|---:|---:|---|---|---|
| 1 | IBY_MANAGE_ACCEPTED_CREDIT_CARD_BRANDS | tested | 11 | 4 | FSCRT_AM_GF_CB1, _CBF | 100004743538513 | 100004743537937 |
| 2 | AR_MANAGE_RECEIPT_APPLICATION_EXCEPTION_RULES | tested | 11 | 4 | FSCRT_AM_GF_EX1, _EXF | 100004743537876 | 100004743538665 |
| 3 | AR_MANAGE_TRANSMISSION_FORMATS_FOR_LOCKBOX | tested | 11 | 4 | FSCRT_AM_GF_TF1, _TFF | 100004744496341 | 100004744494797 |
| 4 | IBY_MANAGE_FUNDS_CAPTURE_PAYMENT_METHODS | tested | 11 | 4 | FSCRT_AM_GF_PM1, _PMF | 100004744496329 | 100004743538676 |
| 5 | ORA_IEX_MANAGE_COLLECTIONS_STRATEGIES | tested | 11 | 4 | FSCRT_AM_GF_SG1, _SGF | 100004743539174 | 100004743539431 |

All loads: 1 row processed (top object), 0 failed; after-export compare: only FSCRT_AM_GF_ rows added (child rows
included: 10 field rows, 9 attribute rows ...), 0 removed or changed.

## Problems and findings
- Collections strategies form a hierarchical package: the new strategy was processed only with its parent strategy
  group in the same ZIP. The seeded group went in unchanged (`_parent_unchanged` in the builder) and the after-export
  shows the group file changed 0. Oracle filled the task's internal ID (WorkItemTempId1) from the task name.
- New helper `scripts/copy_record_rows.py` copies one record and its child rows under a new name (used for lockbox
  transmission formats).
- Test records that could be picked up by processes are created inactive or disabled (card brand not accepted,
  exception rule inactive, strategy disabled).
- A tester questioned a ProcessId because it was higher than his own; checked: ProcessIds come from more than one
  number range and are not in time order, and the value in the skill is the one the import printed.

## What is left
54 of 74 missing tasks. Sitting limit (10 tasks this sitting) reached.
