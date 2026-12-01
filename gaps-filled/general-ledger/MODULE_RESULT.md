# General Ledger - gap fill result (tester SS, prefix FSCRT_SS_GF_)

## Sitting 2 - 01/12/2026 (batches 03-04)

### Counts this sitting
| Status | Count |
|---|---:|
| tested | 7 |
| written (unsafe to test) | 2 |
| failed | 1 |
| screen-only | 0 |

### Tasks
| Task | Status | Working min | Waiting min |
|---|---|---:|---:|
| GL_MANAGE_GENERAL_LEDGER_LOOKUPS | tested (REST) | 18 | 8 |
| FUN_MANAGE_APPLICATION_LOOKUP | tested | 22 | 12 |
| GL_MANAGE_ACCOUNTING_AND_REPORTING_SEQUENCES | tested | 16 | 8 |
| ORA_GL_MANAGE_ACCOUNTING_AUTOMATION | written (unsafe) | 10 | 6 |
| FUN_MANAGE_INTERCOMPANY_BALANCING_RULES | tested | 18 | 8 |
| FUN_MANAGE_INTERCOMPANY_PERIOD_STATUS | failed | 10 | 8 |
| GL_MANAGE_STORAGE_PARAMETERS | tested | 13 | 6 |
| FUN_MANAGE_INTERCOMPANY_RECEIVABLES_ASSIGNMENT | tested | 20 | 10 |
| FUN_MANAGE_INTERCOMPANY_ORGANIZATIONS | tested | 16 | 8 |
| FUN_MANAGE_INTERCOMPANY_CUSTOMER_SUPPLIER_ASSOCIATION | written (unsafe) | 10 | 4 |
| **Total** | | **153** | **78** |

Minutes are approximate (tasks ran in parallel). Sign-in (about 3 minutes, two attempts) is waiting time.
Also worked on, not counted: GL_CREATE_REVALUATION_DEFINITION (open, 2 of 3 tries).

### Failed tasks
- FUN_MANAGE_INTERCOMPANY_PERIOD_STATUS: import accepts the row (ProcessId 4502967, 1 processed, 0 failed) but it cannot be
  read back - the task export lists no row and no REST resource exists (404); the system options hold no intercompany
  calendar. Next step: test where an intercompany calendar is set (test-owned environment) or confirm on the page, then
  run the fresh test.

### Written (unsafe to test)
- ORA_GL_MANAGE_ACCOUNTING_AUTOMATION: child rows load only with the environment's single setup row (re-send = update of
  a shared record). Safe with an owned setup or a REST exclusion resource.
- FUN_MANAGE_INTERCOMPANY_CUSTOMER_SUPPLIER_ASSOCIATION: keyed by a shared legal entity. Safe with a test-owned legal entity.
- Re-judged: GL_MANAGE_STATISTICAL_UNITS_OF_MEASURE - still no test-owned chart of accounts (REST count 0); stays written.

### Left for the next sitting
- 135 open tasks. Next: revaluations try 3 once the option codes are known; clearing accounts reconciliation; close
  monitor (needs a person - check what is allowed); FX transfer/revaluation accounts (ledger-level, judge); then the
  subledger accounting (XLA) chain, joint venture and U.S. Federal tasks.
- 38 "neither" tasks still need a read-only REST check before they can be called screen-only.

### Test records created this sitting (all new, never updates)
GL lookup types FSCRT_SS_GF_LT1 (code C1), LT1F (C1F); FUN lookup types FSCRT_SS_GF_LT2 (C2, REST probe), LT4 (C4), LT4F (C4F);
sequences FSCRT_SS_GF_SQ1 (+ _V1), SQ1F (+ _V1); balancing rules for test sources JS1/JS1F with categories JC1/JC1F;
period status Dec-26 for FSCRT_SS_GF_ITR (accepted, not readable); storage parameters FSCRT_SS_GF_SP1, SP1F;
intercompany types FSCRT_SS_GF_IT2, IT3 (ENABLED, needed for receivables mapping) and their mappings in one business unit;
intercompany organizations (disabled) FSCRT_SS_GF_IO1, IO1F.

## Sitting 1 - 26/11/2026 (batches 01-02)

### Counts this sitting
| Status | Count |
|---|---:|
| tested | 9 |
| written (unsafe to test) | 1 |
| failed | 0 |
| screen-only | 0 |
| left (open) | 145 |

### Tasks
| Task | Status | Working min | Waiting min |
|---|---|---:|---:|
| GL_MANAGE_JOURNAL_CATEGORIES | tested | 18 | 12 |
| GL_MANAGE_JOURNAL_SOURCES | tested | 18 | 12 |
| GL_MANAGE_AUTOMATIC_POSTING_CRITERIA_SETS | tested | 20 | 16 |
| GL_MANAGE_JOURNAL_REVERSAL_CRITERIA_SETS | tested | 22 | 16 |
| FUN_MANAGE_INTERCOMPANY_TRANSACTION_TYPES | tested | 20 | 14 |
| ORA_GL_MANAGE_ENCUMBRANCE_TYPES | tested | 14 | 8 |
| GL_MANAGE_PROCESSING_SCHEDULES | tested | 14 | 8 |
| GL_DEFINE_BUDGET | tested (REST) | 16 | 6 |
| ORA_GL_ENCUMBRANCE_CARRY_FORWARD_RULES | tested | 18 | 10 |
| GL_MANAGE_STATISTICAL_UNITS_OF_MEASURE | written (unsafe) | 12 | 4 |
| **Total** | | **172** | **106** |

Minutes are approximate: tasks ran in parallel, split from the batch time logs. Sign-in (2 min) is waiting time.

### Failed tasks
None. One own try and one fresh test were refused along the way, each with a proven cause that was fixed in the same
sitting: carry forward rule (ApplicationShortName SQLGL -> GL) and intercompany type (16 characters -> max 15).

### Written (unsafe to test)
- GL_MANAGE_STATISTICAL_UNITS_OF_MEASURE: the unit attaches to an existing shared account value; it cannot be removed
  through CSV. Own account value with the test prefix is impossible (account value sets allow at most 4 characters here).
  Would be safe with a tester-owned chart of accounts.

### Left for the next sitting
- 145 open tasks. Next easiest: GL and intercompany lookups (try standardLookups/commonLookups REST), clearing accounts
  reconciliation rules, revaluations, then the subledger accounting (XLA) chain, joint venture and U.S. Federal tasks.
- 38 "neither" tasks: run a read-only REST GET for each before marking them screen-only.

### Test records created (all new, never updates)
Journal categories FSCRT_SS_GF_JC1, JC1F, JC1R; journal sources FSCRT_SS_GF_JS1, JS1F, JS1R; AutoPost sets (disabled)
FSCRT_SS_GF_AP1, AP1F, AP1R, AP2R; reversal criteria sets FSCRT_SS_GF_RV1, RV1F, RV1R, RV2R (Oracle adds one default
line per category; each new category also added one line to every existing set); intercompany types (disabled)
FSCRT_SS_GF_IT1, ITR; encumbrance types (disabled) FSCRT_SS_GF_ET1, ET1F; processing schedules (disabled)
FSCRT_SS_GF_PS1, PS1F; budget scenario values FSCRT_SS_GF_BS1, BS1F, BS1R; carry forward rules FSCRT_SS_GF_CF1, CF1F.

## Cumulative counts (all sittings)
| Status | Count |
|---|---:|
| tested | 16 |
| written (unsafe to test) | 3 |
| failed | 1 |
| screen-only | 0 |
| left (open) | 135 |
| **missing tasks in module** | **155** |
