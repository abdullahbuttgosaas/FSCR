# Expenses batch 07 result (sitting 4, 2026-11-30)

Module: Expenses. Filled by AB with Claude. Prefix `GAPFILL_AB_E7_`; unit rows on own test units `GAPFILL_AB_B15_BU*` (Common Features). Work folder outside the repo (`gw\expgf\s4`).

## Time log
| Step | Start | Finish | Minutes |
|---|---|---|---:|
| Tracker rebuild, sign-in (waiting) | 21:28 | 21:29 | 1 |
| 3 read-only exports (waiting), REST lists | 21:29 | 21:31 | 2 |
| Own test: travel partner (try 1 refused, try 2 pass), read back | 21:31 | 21:34 | 3 |
| Policy link route search, own test on BU3, read back | 21:34 | 21:38 | 4 |
| Corporate cards REST checks | 21:38 | 21:40 | 2 |
| 3 skills, cards card, evidence | 21:38 | 21:43 | 5 |
| Fresh round F (2 in parallel) | 21:42 | 21:45 | 3 |
| Travel partner fix v1.0.1, re-test R | 21:45 | 21:48 | 3 |
| Cards, tracker, reports, index | 21:48 | 21:55 | 7 |

## Tasks
| Task | Status | Working min | Waiting min | Test records (ProcessId) |
|---|---|---:|---:|---|
| Manage Travel Partner Integrations | tested | 21 | 6 | TP1 THIRD_PARTY (100004743500452; try 1 100004743497521 refused), TP2F (100004743498985, F), TP3R (100004743500558, R) |
| Link Corporate Expense Policies | tested | 13 | 4 | BU3 (100004743500477), BU4F (100004743497557, F) |
| Manage Corporate Cards | failed | 9 | 2 | none (read-only checks) |

## Problems and findings
1. **Travel Partner Integrations is not unsafe:** the key is partner code + name, so an own PREFIX name is a new record. No real partner addresses, account or sign-on link are sent, and no booking sites are made. `ContactPerson` is required.
2. **Rows of one partner code share partner-level columns:** in round F, the new `THIRD_PARTY` row (empty `SSOLink`) cleared the placeholder `SSOLink` of the own row TP1. The live `GET_THERE` row did not change (column check). v1.0.1 stops when a live row uses the chosen code. Round R PASS with changed 0.
3. **Link Corporate Expense Policies has a route** (flag N, no REST): option `ENABLE_TA_URL` + setting `TERMS_AGREEMENTS_URL` per business unit, loaded through the cash advance settings package. Test links use `https://example.invalid/...`. It is still a GUESS that the page saves these two codes, because the page was not opened.
4. **Manage Corporate Cards failed (proven cause):**
   - No CSV (flag N).
   - REST `expenseCreditCardTransactions` is GET only (describe), and 6 other names return 404.
   - The file route needs an own card program (card programs failed) and a file upload (refused for the test user).
   - Next step: a person makes a test issuer, the card programs skill is rerun, then a test file is uploaded.
5. **Wording:** the travel partner skill had one wrong sentence (Step 4 expected changed 0). It was fixed and passed R. The link skill passed F with no wrong sentence. Suggestions are in each CHANGELOG.

## What is left
Nothing open. Two tasks are failed with a cause and a next step for a person: Manage Corporate Card Programs and Manage Corporate Cards (both need a test card issuer made on the page).
