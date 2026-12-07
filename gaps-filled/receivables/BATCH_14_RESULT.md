# Receivables batch 14 result (AB, sitting 7, 2026-12-07)

Prefix `GAPFILL_AB_`, records `GAPFILL_AB_AR14_*`. Route: REST (crm accounts) where it exists; FSM CSV checked by read-only export first.

## Time log
| Item | Time |
|---|---|
| Start: sign-in, read-only exports, REST probes | 05:39 - 05:44 |
| Create Customer and Manage Customers: own tests | 05:44 - 05:47 |
| Decisions (unsafe, screen-only) and skills | 05:42 - 05:48 |
| Fresh tests F (create, manage) and R (manage) | 05:47 - 05:51 |
| Finish (cards, tracker, evidence, screen-only.csv) | 05:53 |

## Tasks
| Task | Status | Working min | Waiting min | Test records |
|---|---|---:|---:|---|
| AR_CREATE_CUSTOMER | tested | 14 | 6 | GAPFILL_AB_AR14_CUST1 (party 133379), _CUST2F (133380) |
| AR_MANAGE_CUSTOMERS | tested | 12 | 5 | Comments on _CUST1 (own, F) and _CUST2F (R) |
| AR_MANAGE_REVENUE_POLICIES | written (unsafe to test) | 6 | 3 | none |
| AR_MANAGE_SALESPERSON_ACCOUNT_REFERENCES | written (unsafe to test) | 6 | 3 | none |
| AR_MANAGE_RECEIVABLES_SPECIALIST_ASSIGNMENT_RULES | screen-only | 3 | 3 | none |
| **Total** | 2 tested, 2 written, 1 screen-only | **41** | **20** | |

## Problems and findings
- **Customers:** catalog CSV flag N. REST `crmRestApi accounts` POST makes the party (type ZCA_CUSTOMER) with one primary address; the address field is `AddressLine1` (`Address1` refused HTTP 400, nothing made). No REST for customer account or account sites (404), so those stay on the page.
- **Manage Customers:** PATCH of `Comments` on own PREFIX customers only. F found one wrong sentence (old Comments "usually None"); fixed, R passed.
- **Revenue policies (unsafe):** columns of `AR_SYSTEM_OPTIONS`, one row per live business unit (19 rows).
- **Salesperson account references (unsafe):** REST resource exists (0 rows) but needs an existing salesperson; no salesperson REST (5 names 404).
- **Specialist assignment rules:** screen-only, proof in card and `screen-only.csv`.
