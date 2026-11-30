# Expenses batch 02 result (sitting 1, 2026-11-30)

Module: Expenses. Filled by AB with Claude. Prefix `GAPFILL_AB_E2_`. Work folder outside the repo (`gw\expgf\s1`).

## Time log
| Step | Start | Finish | Minutes |
|---|---|---|---:|
| Read-only exports of 4 tasks (waiting; ran during batch 01 round F) | 17:12 | 17:13 | 1 |
| Own live tests: audit list rule, receipt rule, audit rule (parallel), flexfield context | 17:13 | 17:18 | 5 |
| Travel policy lookups: export, own test, compare (after batch 01 round R: overlapping scope) | 17:19 | 17:21 | 2 |
| Skills: 3 rule skills from one template, travel lookup from the batch-01 template, flexfield skill | 17:16 | 17:23 | 7 |
| Fresh round F (5 in parallel) | 17:23 | 17:26 | 3 |
| Audit rule wording fix v1.0.1; re-test R | 17:26 | 17:28 | 2 |
| Read back of all batch-02 records (4 exports, 2 REST reads); cards, evidence, tracker | 17:27 | 17:32 | 5 |

## Tasks
| Task | Status | Working min | Waiting min | Test records (ProcessId) |
|---|---|---:|---:|---|
| Manage Travel Policy Lookup Types | tested | 9 | 3 | FT1 on EXM_FUEL_TYPE (100004744454508), VT2F on EXM_VEHICLE_TYPE (100004743492310) |
| Manage Expense Report Audit Rules | tested | 13 | 4 | AR1 (100004744454232), AR2F (100004743494047), AR3R (100004744454745) |
| Manage Expense Audit List Rules | tested | 9 | 3 | ALR1 (100004743490859), ALR2F (100004743493180) |
| Manage Expense Report Receipt and Notification Rules | tested | 9 | 3 | RCR1 (100004743493076), RCR2F (100004744454716) |
| Manage Descriptive Flexfields for Expense Reports | tested | 10 | 3 | CTX1 + SEG1 on ATTRIBUTE_CHAR2 (100004743491469), CTX2F + SEG2F on ATTRIBUTE_CHAR3 (100004743491602), both disabled |

All names start with `GAPFILL_AB_E2_`. Minutes are each task's share of the batch.

## Problems and findings
1. **Expenses rules are plain top-level rows keyed by `Name`**; the assignment files are their children. A new rule with no assignment row imports cleanly (`1 rows processed, 0 failed`; the assignment object reports "Completed successfully" with nothing in it) and changes no expense report. AB's read-back found no GAPFILL row in any of the 3 assignment files.
2. No REST resource exists for audit, audit list or receipt rules (assessment: guessed names HTTP 404; Oracle's 26D REST list has none): the second export is the read-back.
3. **Travel Policy Lookup Types has a module scope** (`APPLICATION` / `EXM`): its export holds every added Expenses lookup code (22 rows over 8 types before our test). Its import must not overlap with the other Expenses lookup tasks.
4. **Expenses flexfield columns are `ATTRIBUTE_CHARn`** (not `ATTRIBUTEn`); `EXM_EXPENSE_REPORT_HEADER` has a global segment on `ATTRIBUTE_CHAR1`. A disabled context needed no deployment (`DEPLOYED` before and after).
5. **Wording:** round F: 5 of 5 PASS; the audit rule tester found one wrong sentence (a progress line "may come first"; it came after). Fixed in v1.0.1, re-test R PASS with no wrong sentence. Suggestions not applied are on each card.

## What is left
Sitting limit reached (10 tasks). 23 tasks open for the next sittings: travel itinerary validation rules, audit lookup types, issuer product codes, personal expense categorization, card mapping rules, card issuers and programs, policies by category, delegations, the 9 business-unit tasks (first must prove an own test business unit accepts Expenses settings), travel partner integrations, corporate cards, link corporate expense policies, and 2 likely screen-only tasks (proof still needed on their own cards).
