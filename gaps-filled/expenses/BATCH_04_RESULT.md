# Expenses batch 04 result (sitting 2, 2026-11-30)

Module: Expenses. Filled by AB with Claude. Prefix `GAPFILL_AB_E4_`; business-unit rows on own test units `GAPFILL_AB_B15_BU*` (Common Features). Work folder outside the repo (`gw\expgf\s2`).

## Time log
| Step | Start | Finish | Minutes |
|---|---|---|---:|
| Issuers: 3 CSV tries + 1 REST try, proof | 18:04 | 18:12 | 8 |
| Card programs: 4 tries, round trip, compare | 18:08 | 18:20 | 12 |
| Own tests: policy, delegation (2 tries), cash advance (2 tries) | 18:06 | 18:16 | 10 |
| Skills (4) and the failed skill | 18:12 | 18:20 | 8 |
| Fresh round F (3), fixes v1.0.1 (delegations, cash advance), re-tests R | 18:20 | 18:31 | 11 |
| Read back (3 exports), cards, evidence, tracker | 18:28 | 18:36 | 6 |

## Tasks
| Task | Status | Working min | Waiting min | Test records (ProcessId) |
|---|---|---:|---:|---|
| Manage Corporate Card Issuers | screen-only | 12 | 4 | none created (refused tries ISS1-ISS3: 100004743493334, 100004743491793, 100004743491872; ISS4 REST HTTP 400) |
| Manage Corporate Card Programs | failed | 17 | 5 | none created (tries 100004743494834, 100004743492710; round trip CP2 100004743494903) |
| Manage Policies by Expense Category | tested | 11 | 4 | MP1 (100004743493405), MP2F (100004743492845): Draft miscellaneous policies, no lines |
| Manage Delegations | tested | 16 | 4 | DL1 (100004743493489), DL2F (100004743492783), DL3R (100004744454980); try 1 (100004743492723) created nothing |
| Manage Cash Advance and Authorization Policies | tested | 14 | 4 | B15_BU1 (100004743494963), B15_BU2F (100004743493593), B15_BU5R (100004743499003); try 1 100004743492734 |

## Problems and findings
1. **Issuers are screen-only:** the CSV only references an existing issuer party (`IncludeExternalDataFlag Y`); 3 imports processed 0 rows; REST `hubOrganizations` refuses usage `CREDIT_CARD_PROVIDER` (ZCH-105165). Proof on the card.
2. **Card programs failed:** a package from another task's export gives HTTP 400; with the issuer reference copied, the import still says `You must provide a value for the Card Issuer Site attribute`, even for a round trip of a working program. Nothing created. Cause (GUESS from the column compare): the only issuer's site name ends with a space. Next step: a person creates one test issuer on the page (PREFIX name, site without a trailing space), then rerun the skill.
3. **Delegations:** DelegateName = delegate ListName, AssignmentName = the owner's assignment name, AssignmentEmail = owner's work e-mail; the export shows the owner's ListName there. New helper `scripts/delegation_row.py` (builds the row; `--check-export` counts the matching row).
4. **Business-unit tasks work on an own test BU** (proved with cash advance). The option row must go in `EXM_SETUP_OPTION.csv`; in `EXM_CASH_ADV_SETUP_AND_POLICY.csv` it is skipped (0 rows).
5. **Wording:** round F 3 of 3 PASS; wrong or unclear sentences in delegations (no duplicate check, loose read-back) and cash advance (Step 3 row-count line). Fixed in v1.0.1; re-tests R PASS with no wrong sentence.

## What is left
13 open: 8 business-unit tasks (card transaction submission and usage policies, terms and conditions, report audit rules, audit rules by templates and types, audit rule assignments, card expense types mapping, cumulative mileage determinants), Travel Partner Integrations (judge against the unsafe rule), Corporate Cards and Link Corporate Expense Policies (flag N), Audit List Membership and Approval Rules (likely screen-only, proof needed). Card programs waits on a test issuer made on the page.
