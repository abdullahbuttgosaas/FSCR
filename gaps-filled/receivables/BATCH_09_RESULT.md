# Receivables batch 09 result (AB, sitting 5, 2026-12-07)

Prefix `GAPFILL_AB_`, records `GAPFILL_AB_AR9_*`. Route: FSCR task-level FSM CSV export and import; read back by a second export (and REST where a resource exists).

## Time log
| Item | Time |
|---|---|
| Start (cards read, 8 read-only exports started) | 03:17 |
| Sign-in (waiting time, not counted per task) | 03:17 - 03:18 |
| Exports of the 8 tasks of this sitting (one re-run after `WinError 10060`) | 03:17 - 03:26 |
| Own live tests, skills written | 03:26 - 03:36 |
| Fresh tests F (Sonnet, 2 at a time) | 03:31 - 03:40 |
| Finish (cards, tracker, evidence) | 03:42 |

## Tasks
| Task | Status | Working min | Waiting min | Test records | ProcessIds |
|---|---|---:|---:|---|---|
| IBY_MANAGE_FLEXFIELDS:_FUNDS_CAPTURE | tested | 14 | 7 | contexts GAPFILL_AB_AR9_FCX1, _FCX2F (+ FSG1, FSG2F) on IBY_PAYMENT_METHODS, disabled | 100004744562840, 100004743592354 |
| AR_MANAGE_RECEIVABLES_ACTIVITIES | tested | 14 | 8 | GAPFILL_AB_AR9_RA1, _RA2F (ADJUST, non-accounting, inactive) | 100004743594666, 100004744564082 |
| ORA_IEX_MANAGE_COLLECTIONS_SCORING_AND_STRATEGIES_ASSIGNMENTS | tested | 19 | 16 | GAPFILL_AB_AR9_SA3, _SA4F (disabled); SA1, SA2 refused, nothing created | 100004743594650 (refused), 100004744562854 (refused), 100004743594760, 100004744562901 |
| ORA_AR_MANAGE_RECEIVABLES_REVERSAL_REASON_TO_CATEGORY_MAPPING | tested | 15 | 8 | GAPFILL_AB_AR9_RR1, _RR2F (NSF, ISO20022, disabled) | 100004744564069, 100004743594800 |
| **Total** | 4 tested | **62** | **39** | | |

## Problems and findings
- **Strategy assignments:** the seeded rows leave business unit and profile class empty, but a new row needs both. Oracle named them one at a time (`FND_CMN_REQ_ATTRIB_API_SERV3`): column `Name` = business unit, `Name1` = profile class (`DEFAULT` accepted). Each refused try was proved empty by an export before the next.
- **Receivables activities:** an ADJUST activity with `AccountingAffectFlag N` needs no GL account; loaded inactive (`Status I`). No REST resource (`receivablesActivities` 404). One business unit name in the export ends with a space.
- **Funds capture flexfields:** the export shares its scope with the Payables disbursement and connectivity flexfield tasks (contexts of another colleague's tests are listed; left alone). `ATTRIBUTE1` is registered on `IBY_PAYMENT_METHODS`.
- **Reversal reason mappings:** the import does not check the reason code against a lookup (own code accepted); the reversal lookups are not visible by REST and Oracle's guide page could not be reached, so meaning and other values are GUESS in the skill.
- A fresh tester's after-export made no ZIP and no error; it re-ran into a new folder (shell rule). A ZIP check note was added to the skill.
- All 4 fresh tests passed first try. Notes added afterwards (no re-test needed, notes only): trailing space in BU names, DAY command, BU source, ZIP check, counts grow on later runs.

## What is left
Batch 10 (the other 4 tasks of this sitting) follows at once. Module: see MODULE_RESULT.md.
