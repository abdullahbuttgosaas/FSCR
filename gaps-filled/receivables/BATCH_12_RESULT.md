# Receivables batch 12 result (AB, sitting 6, 2026-12-07)

Prefix `GAPFILL_AB_`, records `GAPFILL_AB_AR12_*`. Route: FSCR task-level FSM CSV export and import; read back by export and REST.

## Time log
| Item | Time |
|---|---|
| Start (exports made with batch 11) | 04:32 |
| Sign-in waits (browser page; not counted per task) | 04:45 - 05:04 |
| Profile options (Receivables, Funds Capture): build, load, REST, export | 05:02 - 05:12 |
| Fresh tests F (both), R (Receivables) | 05:13 - 05:24 |
| Approval limits: 2 tries, proof | 05:15 - 05:20 |
| Paying relationship assignments: judged and written (unsafe) | 05:20 - 05:26 |
| Finish (cards, tracker, evidence) | 05:28 |

## Tasks
| Task | Status | Working min | Waiting min | Test records | ProcessIds |
|---|---|---:|---:|---|---|
| AR_MANAGE_APPROVAL_LIMITS | failed (2 tries) | 14 | 6 | none created | 100004743592950, 100004743595487 |
| AR_MANAGE_CUSTOMER_PAYING_RELATIONSHIP_ASSIGNMENTS | written (unsafe to test) | 6 | 2 | none | none |
| AR_MANAGE_RECEIVABLES_PROFILE_OPTIONS | tested | 10 | 8 | options GAPFILL_AB_AR12_PO1, _PO4F, _PO7R (no value) | 100004743596159, 100004744564437 (F), 100004743596348 (R) |
| IBY_MANAGE_PROFILES:_FUNDS_CAPTURE | tested | 10 | 8 | options GAPFILL_AB_AR12_PO2, _PO5F (no value) | 100004744564354, 100004744565296 (F) |
| **Total** | 2 tested, 1 written, 1 failed | **40** | **24** | | |

## Problems and findings
- **Profile options:** one helper (`scripts/profile_option_rows.py`) makes a new option with 3 levels and no value for any application; the module id decides which task lists it. Receivables: the export holds 2 module ids for application 222 (the F tester found it; the skill now names the one of `AR_USE_INV_ACCT_FOR_CM_FLAG`; R passed). Payments: module id from REST flexfield `IBY_PAYMENT_METHODS` (673).
- **Approval limits (failed):** both tries (own test user, ADJ, USD 0-1; second with audit columns filled) gave `JBO-26041` with no detail in the full log; export proves nothing created. One try left for after a screen-made limit is exported.
- **Paying relationship assignments (unsafe):** a row switches paying relationships on for a whole customer hierarchy type; no own key, no delete.
- **Sign-in:** the browser sign-in no longer completed on its own (twice timed out); it completed at 05:04 after the person finished the page.
