# Batch 22 result (Project Financial Management, sitting 11, AA, 2026-12-08)

## Time log
| Time | Step |
|---|---|
| 00:30-00:49 | Own tests (stopped session): Requirement Statuses (RQS1), Contract Note Type Mappings (CNM1), Institutions (IN1 refused, IN2), Invoice Formats (IF1 to IF2 refused) |
| 00:58-01:04 | Own tests (stopped session): Invoice Formats IF3, Interproject Invoice Formats IPF1; skills written |
| 22:54-22:58 | Fresh F tests (2F / 4F names), in parallel. Invoice Formats ran first; Interproject Invoice Formats ran after it (same package and scope) |
| 22:58-23:06 | Wrong sentences fixed (CNM, IN, IF, IPF: v1.0.1); fresh R tests, one at a time for the two invoice format tasks: all PASS, no wrong sentence |
| 23:07-23:10 | Final read-back exports, cards, evidence |

## Tasks
| Task | Status | Own test record (ProcessId) | Fresh F (ProcessId) | Fresh R (ProcessId) | Write / test / wait min |
|---|---|---|---|---|---|
| Manage Project Requirement Statuses | tested | FSCRT_AA_GF_RQS1 (100004743604015) | RQS2F (100004744583003) | not needed | 2 / 6 / 4 |
| Manage Contract Note Type Mappings | tested | FSCRT_AA_GF_CNM1 (100004744569768) | CNM2F (100004744580871) | CNM2R (100004744580974, v1.0.1) | 3 / 7 / 5 |
| Manage Institutions | tested | FSCRT_AA_GF_IN2 (100004743605156; IN1 refused 100004743605023) | IN2F (100004743613765) | IN2R (100004744580994, v1.0.1) | 4 / 10 / 7 |
| Manage Invoice Formats | tested | FSCRT_AA_GF_IF3 (100004743604121; IF1 100004744569895 and IF2 100004743603550 refused) | IF4F (100004744582144) | IF4R (100004744582398, v1.0.1) | 4 / 11 / 8 |
| Manage Invoice Formats: Interproject Billing Formats | tested | FSCRT_AA_GF_IPF1 (100004743602688) | IPF2F (100004744580949) | IPF2R (100004743615505, v1.0.1) | 2 / 6 / 4 |
| **Total** | | | | | **15 / 40 / 28** |

## Problems and findings
1. **Institutions need a location**: without one the row is refused with `GMS_NO_INSTLOCATION` (IN1). An active HR location is read live by REST. The final export proves IN1 was never created.
2. **Invoice formats need a grouping option and at least one detail row.** IF1 was refused with `PJB_INV_FMT_GRP_MND` and IF2 with "You must enter a valid detail record". Both are absent in the final export.
3. **Wrong sentences found by testers and fixed**: Contract Note Type Mappings said every tester must make a new note type, but an existing PREFIX code is reused. Institutions and Invoice Formats said a refused row "creates nothing (VERIFIED in other tasks)", when this task's own tries proved it. Interproject Invoice Formats had the same claim with no own proof, and an imprecise `compare_exports.py` sentence (it prints the key for a file compared with `--key`, not the whole row). All four were re-tested: PASS.
4. **Dropped connection**: the IPF2R tester's import connection timed out after the ProcessId was printed. Following the skill, it did not import again: it fetched the log (IMPORT PASS), and the after-export showed exactly one new row.
5. The stopped session's testers created RQSF, CNMF, INF and IFF. All are present in the final exports and listed on the cards.

## What is left
Sitting limit reached (10 tasks tested). 89 open tasks; see `MODULE_RESULT.md`.
