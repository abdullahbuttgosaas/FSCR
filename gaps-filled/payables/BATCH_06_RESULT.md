# Batch 06 - Payables gap fill (sitting 3, 2026-12-07, initials AK)

## Time log

| Time | Step |
| --- | --- |
| 20:07-20:08 | read-only exports of the 9 open tasks (ranking; shared with batch 05) |
| 20:10-20:13 | payment process profiles: clone script, import (OK first try), compare, REST; SKILL.md, fresh F |
| 20:14-20:18 | disbursement system options: round trip, change, restore (test-and-restore), SKILL.md, fresh F |
| 20:19-20:29 | tax reporting options: round trip; try 1 and 2 refused (paired options), try 3 OK with restore; helper test_restore_rows.py |
| 20:25-20:29 | IDR options: 3 refused extension tries (JBO-27041), judged unsafe, SKILL.md |
| 20:31 | re-sign (automatic, under 1 minute) - waiting |
| 20:31-20:34 | virtual card programs: lookups, import (OK first try), SKILL.md, fresh F |
| 20:31-20:37 | tax reporting options SKILL.md + fresh F (FAIL on another BU's data), wording fix, retest R (PASS) |
| 20:37-20:45 | own read-backs, cards, evidence, reports |

## Tasks

| Task code | Task | Status | Working min | Waiting min | Test records | Import ProcessIds |
| --- | --- | --- | --- | --- | --- | --- |
| IBY_MANAGE_PAYMENT_PROCESS_PROFILES | Manage Payment Process Profiles | tested | 14 | 4 | FSCRT_AK_GF_PPP1, _PPP1F | 100004744567148, 100004743598048 |
| IBY_MANAGE_DISBURSEMENT_SYSTEM_OPTIONS | Manage Disbursement System Options | tested (test-and-restore) | 11 | 5 | none (SavePaymentFileInDb N->Y->N, twice) | own 100004743597814 / 100004744567262 / 100004743597838; F 100004743596749 / 100004744567431 / 100004743598077 |
| AP_MANAGE_TAX_REPORTING_AND_WITHHOLDING_TAX_OPTIONS | Manage Tax Reporting and Withholding Tax Options | tested (test-and-restore) | 16 | 7 | none (2 paired flags N,N->Y,Y->N,N on one BU) | own rt 100004744567388, refused 100004743598067 / 100004743598095, ok 100004744567615 / restore 100004743598168; F refused 100004744567700 / restore 100004743597970; R 100004744568031 / restore 100004744566342 |
| ORA_MANAGE_INTELLIGENT_DOCUMENT_RECOGNITION_OPTIONS | Manage Intelligent Document Recognition Options | written (unsafe to test) | 9 | 3 | none (3 refused tries) | 100004743596797, 100004744567645, 100004743597915 (all refused) |
| ORA_IBY_MANAGE_VIRTUAL_CARD_PROGRAMS | Manage Virtual Card Programs | tested | 10 | 3 | FSCRT_AK_GF_VC1, _VC1F | 100004744566263, 100004744567712 |

## Problems and findings

- Payment process profiles: cloned with the new task script `manage-payment-process-profiles/scripts/clone_ppp_rows.py`;
  usage restricted to one own test payment method (`ApplicableValueTo`) so the profile is never picked for
  other payments.
- Disbursement system options and tax reporting options: single shared rows without a name -> test-and-restore
  (round trip, change, read back, restore at once, final export equal to the first). New helper
  `scripts/test_restore_rows.py`; builder and compare use `--prefix-exempt` for the unnamed row.
- Tax reporting options: `CombinedFilingFlag` and `IncomeTaxRegionFlag` must change together
  (AP_DEPENDENT_MANDATORY_PTO / AP_DEPENDENT_DISABLE_TAX). The full validation runs only on a real change:
  the fresh tester's BU refused with AP_PMT_TERM_SETUP_INCOMPLETE (incomplete payment-term set assignment
  of that BU). Two over-broad sentences fixed; retest R passed.
- IDR options: the global options row is absent (creating it cannot be put back); a new extension row is
  refused by Oracle: JBO-27041 "Value <19-digit number> for field ExtensionOptionId exceeds the number of
  decimal places allowed" (key derived from the row). Nothing created.
- Virtual card programs: `BankName` and `HomeCountry` are sent but come back empty in the export.

## Left after this batch

Sitting limit reached (10 tasks). Open: AP_MANAGE_TAX_CODES, AP_MANAGE_WITHHOLDING_GROUPS,
AP_MANAGE_WITHHOLDING_CERTIFICATES (withholding tax chain; exports taken read-only in WORK/runs).
