# Batch 05 - Payables gap fill (sitting 3, 2026-12-07, initials AK)

## Time log

| Time | Step |
| --- | --- |
| 19:51-19:56 | sign-in (first try timed out after 5 min without a callback; second try OK at 19:56) - waiting |
| 19:57 | read-only exports of 4 tasks in parallel (about 1 minute) |
| 19:58-20:00 | defaulting rules: BU id by REST, rows, import (OK first try), after-export compare |
| 20:00-20:03 | defaulting rules SKILL.md, fresh F started; reporting entity prerequisites by REST (ledger, location, balancing value) |
| 20:02-20:04 | reporting entity import (OK first try), compare; builder/compare got --prefix-exempt |
| 20:04-20:06 | defaulting rules wording fix + retest R; reporting entities SKILL.md + fresh F |
| 20:04-20:07 | user-defined rules (2 tasks): Oracle docs, judged unsafe, SKILL.md written for both |
| 20:07-20:08 | read-only exports of the 9 remaining open tasks (ranking) |
| 20:08-20:13 | PPR templates: import (OK first try), compare, SKILL.md, fresh F; own read-backs and cards |

## Tasks

| Task code | Task | Status | Working min | Waiting min | Test records | Import ProcessIds |
| --- | --- | --- | --- | --- | --- | --- |
| IBY_MANAGE_PAYMENT_METHOD_DEFAULTING_RULES | Manage Payment Method Defaulting Rules | tested | 12 | 4 | FSCRT_AK_GF_PMR1, _PMR1F, _PMR1R | 100004743596639, 100004743596660, 100004744564885 |
| AP_MANAGE_REPORTING_ENTITIES | Manage Reporting Entities | tested | 13 | 3 | FSCRT_AK_GF_RE1, _RE1F | 100004744564854, 100004744566155 |
| ORA_AP_MANAGE_PAYMENT_PROCESS_REQUEST_TEMPLATE | Create Payment Process Request Templates | tested | 9 | 3 | FSCRT_AK_GF_PPR1, _PPR1F | 100004744564951, 100004744564970 |
| ORA_MANAGE_PAYABLES_QUEUE_DEFINITIONS | Manage User-Defined Rules for Payables | written (unsafe to test) | 7 | 1 | none | none (export 100004744565851) |
| ORA_IBY_MANAGE_USER_DEFINED_RULES_FOR_EMP_BANK_ACCT_APPROVALS | Manage User-Defined Rules for Employee Bank Account Approvals | written (unsafe to test) | 5 | 1 | none | none (export 100004744566123) |

Sign-in waiting: 5 minutes (19:51-19:56), not counted in task minutes.

## Problems and findings

- Defaulting rules: 5 condition rows per rule; PAYER_ORG holds the BU id (read live). New rules go at the
  lowest priority; the existing priority-2 rule has all conditions "any", so test rules are never reached.
- Reporting entities: the CSV key is BU + location code, so a new entity must use a pair not in the export
  (a known pair would update that entity). The line rows carry no name: the GF builder and compare helpers
  got an opt-in `--prefix-exempt FILE.csv` (default behaviour unchanged). The same balancing value under a
  different BU of the same ledger was accepted (fresh F).
- PPR templates: several columns hold display values (e.g. "Pay date", "Reject all documents for payee");
  copied from an existing row.
- User-defined rules (both tasks): one rule set per seeded workflow (top key WorkflowCode), empty here;
  creating it switches on hold rules for every invoice / opts the environment in to employee bank account
  approvals, and an import cannot remove it. Written in full, not loaded (reasons in the cards).
- Interest rates (written, sitting 2) re-judged: still written (no name column; pack rule 2).

## Left after this batch

Open: IBY_MANAGE_PAYMENT_PROCESS_PROFILES (own test already passed in batch 06 start), ORA_IBY_MANAGE_VIRTUAL_CARD_PROGRAMS,
AP_MANAGE_TAX_CODES, AP_MANAGE_WITHHOLDING_GROUPS, AP_MANAGE_WITHHOLDING_CERTIFICATES,
AP_MANAGE_TAX_REPORTING_AND_WITHHOLDING_TAX_OPTIONS, ORA_MANAGE_INTELLIGENT_DOCUMENT_RECOGNITION_OPTIONS,
IBY_MANAGE_DISBURSEMENT_SYSTEM_OPTIONS. Sitting count after this batch: 5 of 10.
