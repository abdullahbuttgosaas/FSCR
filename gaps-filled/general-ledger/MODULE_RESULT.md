# General Ledger - gap fill result (tester SS, prefix FSCRT_SS_GF_)

## Sitting 5 - 03/12/2026 (batch 10)

12 tasks: the non-Joint-Venture, non-Federal tasks left (profile options, subledger application family, descriptive
flexfields, close monitor, FX accounts, attribute defaulting, cross validation rules). See BATCH_10_RESULT.md.

### Counts this sitting
| Status | Count |
|---|---:|
| tested | 3 |
| written (unsafe to test) | 6 |
| failed | 2 |
| screen-only | 1 |

### Tasks
| Batch | Task | Status | Working min | Waiting min |
|---|---|---|---:|---:|
| 10 | GL_MANAGE_GENERAL_LEDGER_PROFILE_OPTIONS | tested | 7 | 3 |
| 10 | XLA_MANAGE_SUBLEDGER_ACCOUNTING_PROFILE_OPTIONS | tested | 7 | 3 |
| 10 | XLA_MANAGE_SUBLEDGER_APPLICATION | tested | 22 | 16 |
| 10 | XLA_MANAGE_SUBLEDGER_APPLICATION_TRANSACTION_OBJECTS | written (unsafe to test) | 8 | 0 |
| 10 | XLA_MANAGE_ACCOUNTING_ATTRIBUTES | failed | 18 | 6 |
| 10 | XLA_MANAGE_SUBLEDGER_ACCOUNTING_DESCRIPTIVE_FLEXFIELD | written (unsafe to test) | 9 | 2 |
| 10 | GL_MANAGE_GENERAL_LEDGER_DESCRIPTIVE_FLEXFIELDS | written (unsafe to test) | 8 | 2 |
| 10 | FUN_MANAGE_APPLICATION_DESCRIPTIVE_FLEXFIELD | written (unsafe to test) | 8 | 2 |
| 10 | GL_MANAGE_CLOSE_MONITOR_SETUP | written (unsafe to test) | 5 | 0 |
| 10 | ORA_MANAGE_ACCOUNTS_FOR_FX_TRANSFER_AND_FX_REVALUATION_IN_SPREADSHEET | written (unsafe to test) | 5 | 0 |
| 10 | ORA_ATTRIBUTE_DEFAULTING_RULES | failed | 14 | 4 |
| 10 | ORA_GL_CREATE_CROSS_VALIDATION_RULES_IN_SPREADSHEET | screen-only | 4 | 1 |

What is left (58): 32 Joint Venture tasks (Joint Venture Management is not enabled here: JV_FEATURE_DISABLED), 13 U.S.
Federal tasks, 5 data-access tasks (need a test user, waiting for a yes), Budgetary Control enablement / control budgets /
encumbrance accounting (environment-wide switches), Intercompany system options (single settings row), Subledger
Accounting options (ledger options rows), and 3 Brazil localization tasks.

## Sittings 3-4 - 01/12/2026 and 02/12/2026 (batches 05-09)

Sitting 3 ran batches 05-08 and was stopped (usage limit, then Stop) with runs uploaded but unread. Sitting 4 read
every interrupted run back without re-importing, finished the cards, and ran batch 09 to reach 50 final statuses.

### Counts these sittings
| Status | Count |
|---|---:|
| tested | 22 |
| written (unsafe to test) | 4 |
| failed | 5 |
| screen-only (classified, see screen-only.csv) | 34 |

### Tasks
| Batch | Task | Status | Working min | Waiting min |
|---|---|---|---:|---:|
| 05 | ORA_FUN_MANAGE_INTERCOMPANY_FLEXFIELD_VALUE_SET | tested | 7 | 3 |
| 05 | ORA_FV_MANAGE_AGENCY_LOCATION_CODES | written (unsafe to test) | 6 | 3 |
| 05 | ORA_FV_MANAGE_BUSINESS_EVENT_TYPE_CODES | written (unsafe to test) | 6 | 2 |
| 05 | ORA_FV_MANAGE_FEDERAL_LOOKUPS | tested | 7 | 4 |
| 05 | XLA_MANAGE_SUBLEDGER_ACCOUNTING_LOOKUPS | tested | 8 | 4 |
| 06 | ORA_FIN_JV_MANAGE_MEASURE_TYPES | failed | 6 | 4 |
| 06 | ORA_FIN_JV_MANAGE_PERIODIC_ADJUSTMENT_FACTORS | failed | 6 | 3 |
| 06 | ORA_FIN_JV_OPERATIONAL_MEASURE_TYPES | failed | 6 | 4 |
| 06 | ORA_FIN_JV_PERIODIC_ADJUSTMENT_FACTORS | failed | 6 | 3 |
| 06 | XLA_MANAGE_DESCRIPTION_RULE | tested | 7 | 3 |
| 06 | XLA_MANAGE_MAPPING_SET | tested | 7 | 3 |
| 07 | ORA_XLA_MANAGE_FORMULA | tested | 7 | 3 |
| 07 | XLA_MANAGE_ACCOUNT_RULE | tested | 7 | 3 |
| 07 | XLA_MANAGE_SUPPORTING_REFERENCE | tested | 10 | 5 |
| 07 | XLA_MANAGE_TRANSACTION_ACCOUNT_DEFINITION | tested | 7 | 3 |
| 08 | FUN_MANAGE_LEDGER_BALANCING_OPTIONS | tested | 30 | 15 |
| 08 | GL_MANAGE_ACCOUNTING_PERIODS | tested | 30 | 15 |
| 08 | GL_MANAGE_HISTORICAL_RATES | tested | 23 | 12 |
| 08 | GL_MANAGE_SUSPENSE_ACCOUNTS | tested | 25 | 12 |
| 08 | ORA_XCC_MANAGE_BUDGETS_CALENDARS | tested | 18 | 12 |
| 08 | XLA_MANAGE_ACCOUNTING_CLASS_USAGES | tested | 23 | 12 |
| 08 | XLA_MANAGE_JOURNAL_LINE_RULE | tested | 32 | 15 |
| 08 | XLA_MANAGE_SOURCES | tested | 25 | 12 |
| 08 | XLA_MANAGE_SUBLEDGER_JOURNAL_ENTRY_RULE_SET | tested | 30 | 15 |
| 09 | GL_CREATE_REVALUATION_DEFINITION | tested | 35 | 20 |
| 09 | ORA_FIN_JV_MANAGE_ACCOUNT_SETS | failed | 11 | 5 |
| 09 | ORA_FUN_MANAGE_FISCAL_DOCUMENT_SEQUENCES | written (unsafe to test) | 10 | 5 |
| 09 | ORA_FV_MANAGE_FEDERAL_GROUPS | tested | 18 | 5 |
| 09 | ORA_FV_MANAGE_TREASURY_ACCOUNT_SYMBOLS | written (unsafe to test) | 10 | 3 |
| 09 | ORA_GL_MANAGE_CLEARING_ACCOUNTS_RECONCILIATION | tested | 23 | 10 |
| 09 | XLA_MANAGE_ACCOUNTING_METHOD | tested | 18 | 6 |
| | **Total** | | **464** | **224** |

Minutes are approximate (tasks ran in parallel). Details per batch: BATCH_05..09_RESULT.md; per task: STATUS.md.

### Failed tasks
- Four JV tasks in batch 06 and ORA_FIN_JV_MANAGE_ACCOUNT_SETS in batch 09: Joint Venture Management is not enabled on
  this environment (JV_FEATURE_DISABLED / JV_OH_FEATURE_DISABLED). Next step: an environment where JV is opted in.

### Written (unsafe to test)
- ORA_FV_MANAGE_AGENCY_LOCATION_CODES, ORA_FV_MANAGE_BUSINESS_EVENT_TYPE_CODES: codes max 8 characters (< prefix).
- ORA_FUN_MANAGE_FISCAL_DOCUMENT_SEQUENCES: SeriesCode max 12 characters or fewer (< prefix); 2 tries refused on length.
- ORA_FV_MANAGE_TREASURY_ACCOUNT_SYMBOLS: needs a parent Federal Account Symbol (keys 3 + 4 characters, cannot carry the prefix).
- Each is safe with an agreed shorter test prefix or an approved test parent record.

### Left for the next sitting
- 70 open tasks: mostly Joint Venture (blocked while JV is not enabled), U.S. Federal, profile options, descriptive
  flexfields, budgetary control enablement, and 5 "data access for users" tasks (need a test user; account creation
  needs the person's explicit yes).

### Test records created (all new, never updates)
Journal entry rule sets JE1/JE1F; journal line rules JL1/JL1F/JL1R; rate types RT1/RT1F; calendars CA1, CA2, CAR, CBR;
class usages CU2, CU3F (CU1 created nothing); sources SO1, SO1F, SO1R (disabled); suspense rules and ledger balancing
options for test sources/categories JS1/JC1, JS1F/JC1F, JS1R/JC1R; accounting methods AM1, AM1F (disabled, no ledger);
federal groups FG1, FG1F (+ levels BL1, BL1F); reconciliation types CR2, CR1F (disabled, start 2099); revaluation
definitions RE4, RE5F (never run); plus the batch 05-07 records listed in BATCH_05..07_RESULT.md. All names start with FSCRT_SS_GF_.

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
| Status | Count | Sheet column |
|---|---:|---|
| tested | 41 | Written & Tested |
| written (unsafe to test) | 13 | Written (Not tested) |
| failed | 8 | Failed |
| screen-only | 35 | Screen-only |
| left (open) | 58 | Left |
| **missing tasks in module** | **155** | Total gaps |

Final statuses (tested + written-unsafe + failed): 62.
