# Batch 03 - Payables gap fill (sitting 2, 2026-11-26, initials AK)

## Time log

| Time | Step |
| --- | --- |
| 18:47-18:48 | sign-in (browser, own Oracle login) - waiting time |
| 18:48 | read-only exports of the 5 tasks in parallel (different packages and scopes) |
| 18:49-18:51 | own imports: code map group, transmission configuration, format (all OK); document sequence try 1 refused |
| 18:51-18:54 | document sequence: ModuleId found (REST genericLookups), try 2 OK; REST read-back documentSequences |
| 18:54-18:56 | interest rates judged unsafe; skills written for 4 tested tasks + interest rates |
| 18:56-19:00 | fresh tests F (4 sub-agents in parallel): all PASS |
| 19:01-19:05 | wording fixes (document sequences, formats) and retests R: both PASS |

## Tasks

| Task code | Task | Status | Working min | Waiting min | Test records | Import ProcessIds |
| --- | --- | --- | --- | --- | --- | --- |
| IBY_MANAGE_CODE_MAP_GROUPS | Manage Code Map Groups | tested | 10 | 4 | FSCRT_AK_GF_CM1, _CM1F | 100004744435709, 100004743460618 |
| AP_MANAGE_PAYABLES_DOCUMENT_SEQUENCES | Manage Payables Document Sequences | tested | 16 | 6 | FSCRT_AK_GF_DS1, _DS1F, _DS1R | refused 100004743459633; ok 100004743460416, 100004743462078, 100004743462154 |
| AP_MANAGE_INTEREST_RATES | Manage Interest Rates | written (unsafe to test) | 6 | 1 | none | none (export 100004743460346 only) |
| IBY_MANAGE_TRANSMISSION_CONFIGURATIONS | Manage Transmission Configurations | tested | 11 | 4 | FSCRT_AK_GF_TC1, _TC1F | 100004743459617, 100004743459951 |
| IBY_MANAGE_FORMATS | Manage Formats | tested | 13 | 5 | FSCRT_AK_GF_FM1, _FM1F, _FM1R | 100004743460387, 100004743461090, 100004743462139 |

Sign-in waiting: about 1 minute (18:47-18:48); not task time.

## Problems and findings

- Document sequences: the export is empty and `ModuleId` is required (JBO-27014). The Payables ModuleId is
  read live from REST `genericLookups` (any AP lookup type). REST `documentSequences` reads sequences back.
  The category/ledger ASSIGNMENT was not loaded: it would change the voucher numbering of everyone's
  invoices in that ledger (described as GUESS in the skill).
- Transmission configurations: hierarchical package; the seeded protocol row is copied unchanged
  (`--parent-rows`) and the compare proves protocol and parameters changed 0. The log counts only the protocol.
- Formats: the template must be copied from a seeded row; earlier test formats can appear first in the list
  (found by the fresh tester, fixed, retested).
- Interest rates: written (unsafe to test). The period has no name/code column, so it cannot carry the
  FSCRT_AK_ name (pack rule 2), and it is a permanent row of the single global rate table (no delete
  allowed), so it cannot be put back. Safe when the environment owner approves one far-future test period.
- No REST resources for code map groups, transmission configurations, formats or interest rates (probes
  returned errors).

## Left after this batch

17 open tasks (see MODULE_TRACKER.csv). Sitting count so far: 4 tested + 1 written = 5 of 10. Next: batch 04
(Distribution Sets, Payables DFF, Disbursement flexfields, Connectivity flexfields, Profile options).
