# Batch 13 result: Inventory Management (sitting 7, AB, prefix GAPFILL_AB_)

## Time log (UTC, 2026-12-07; batches 13 and 14 ran together)
| Time | Step |
|---|---|
| 19:20-19:27 | Sign-in (the saved one had expired; new sign-in in the browser, no user action needed): waiting |
| 19:27-19:31 | Read-only exports of the 8 tasks of this sitting (all 8 have an FSM CSV) |
| 19:32-19:40 | Own tests of the 4 batch-13 tasks (e-signature: 3 tries), customer account search, after-exports |
| 19:40-19:52 | SKILL.md written (template generator), helper esign_rows.py, fresh tests F started (2 at a time) |
| 19:52-20:04 | Fresh tests F, customer fix 1.0.1 and re-test R, read backs, cards |

## Tasks
| Task | Status | Working min | Waiting min | Own test (ProcessId) | Fresh tests (ProcessId) |
|---|---|---|---|---|---|
| ORA_MANAGE_INVENTORY_BUSINESS_EVENT_CONFIGURATIONS | tested | 6 | 3 | GAPFILL_AB_IN6_O1, ORA_PICK_CONFIRM (100004743591498) | F O3 (100004743590485) |
| ORA_EDR_ELECTRONIC_SIGN_PREF | tested | 8 | 4 | GAPFILL_AB_IN6_O1 (tries 100004744559718, 100004743591527 refused; 100004744557705 OK) | F O3 (100004744557735) |
| INV_MANAGE_INTERORGANIZATION_PARAMETERS | tested | 6 | 3 | GAPFILL_AB_IN6_O1 -> O2 (100004743590414) | F O3 -> O4 (100004743591676) |
| ORA_RCS_ASSOCIATE_CUSTOMER_WITH_INVENTORY_ORGANIZATION | tested | 9 | 4 | GAPFILL_AB_IN6_O1 + test account (100004743591567) | F O3 (100004743591799, 2nd try); R O4 (100004744557872) |

Every load was for an own GAPFILL_AB_ organization; every record read back by Claude (export compare: only prefix rows added, existing changed 0; REST where the card says so). Fresh tests ran on Sonnet, at most 2 at a time.

## Problems and findings
- Electronic signature: Oracle refuses the organization with `ORA-01400: cannot insert NULL` when the transaction rows have no ObjectVersionNumber; with 1 it loads (try 3). New helper `scripts/esign_rows.py`. Rows are per organization, so this is not a shared setting (the tracker's earlier "test-and-restore only" guess was wrong).
- Business events: rows are per organization too (not shared).
- Customer link: no REST route creates a customer account (3 names, HTTP 404); the skill reuses a company-type TEST account linked to no organization and proves the account unchanged (LastUpdateDate). Tester F found a person-type account is refused (`Valid PartyId is not available so skipping the row`) -> 1.0.1, re-test R passed first try. R used a ZZ_TEST_ test account because the FSCRT_ company accounts were used up -> data note 1.0.2 (no re-test needed).
- Shipping network O1 -> O2 now exists: this is the next step named on the failed card of source organization association (not touched in this sitting).
- Sign-in on Git Bash: FSCR paths must be Windows paths and `MSYS_NO_PATHCONV=1` must be set, or REST paths are turned into file paths.

## What is left
4 open tasks (batch 15, next sitting): ORA_RCS_ASSOCIATE_FABOOK_WITH_INVENTORY_ORGANIZATION, INV_MANAGE_INVENTORY_ACCOUNT_ALIAS_KEY_FLEXFIELD, INV_MANAGE_INVENTORY_LOCATOR_KEY_FLEXFIELD, ORA_RCS_COPY_INVENTORY_ORGANIZATIONS. 1 failed (source organization association), 4 screen-only.
