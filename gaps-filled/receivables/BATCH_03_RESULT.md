# Batch 03 result: Receivables gap fill (sitting 2, initials AM, prefix FSCRT_AM_GF_)

| Start | Finish | Working minutes | Waiting minutes |
|---|---|---:|---:|
| 02/12/2026 16:12 | 02/12/2026 16:24 | 50 | 22 |

Before the batch: sign-in 16:08 to 16:12 (waiting, the person signed in in Chrome).

| # | Task | Status | Working min | Waiting min | Test records | Own import ProcessId | Fresh test ProcessId |
|---:|---|---|---:|---:|---|---|---|
| 1 | AR_MANAGE_STANDARD_MEMO_LINES | tested | 10 | 4 | FSCRT_AM_GF_ML1, _MLF | 100004744496118 | 100004743537826 |
| 2 | ORA_IEX_MANAGE_COLLECTIONS_SCORING_DATA_POINTS | tested | 10 | 4 | FSCRT_AM_GF_DP1, _DPF | 100004744495604 | 100004744496295 |
| 3 | IBY_MANAGE_LOOKUPS:_FUNDS_CAPTURE | tested | 10 | 6 | FSCRT_AM_GF_FL2, _FLF (FL1 refused) | 100004743537691 (refused), 100004744494670 | 100004744495982 |
| 4 | IEX_MANAGE_DUNNING_CONFIGURATIONS | tested | 10 | 4 | FSCRT_AM_GF_DN1, _DNF | 100004744494609 | 100004744494738 |
| 5 | AR_MANAGE_RECEIVABLES_CUSTOMER_PROFILE_CLASSES | tested | 10 | 4 | FSCRT_AM_GF_PC1, _PCF | 100004743538201 | 100004743537814 |

Every own test and fresh test was read back by a fresh before/after task export: only FSCRT_AM_GF_ rows added, 0
removed or changed. The memo lines were also read back by REST (memoLinesLOV, read-only).

## Problems and findings
- Funds capture lookup codes: the first try was refused with "JBO-27014: Attribute ChangeSinceLastRefresh ... is
  required" for both the code and its translation; nothing was created (after-export 0 added). With
  ChangeSinceLastRefresh `N` in both rows the code loaded. This matches the batch-1-to-4 lesson "read required values
  from JBO-27014".
- Dunning detail rows load with the template NAME only (XdoTemplateId left empty); internal IDs were not copied.
- Profile classes link to an existing collector and payment term by name; neither is changed.
- `rest_read.py` printed part of the server address in its error text; it now replaces any `https://host` with
  `<host>` (fixed in every skill folder's copy; no SKILL.md wording changed).
- Live tests now take a fresh before-export per task (`before/` in each run folder) instead of the 2-day-old survey.

## What is left
54 of 74 missing tasks. Next: batch 04.
