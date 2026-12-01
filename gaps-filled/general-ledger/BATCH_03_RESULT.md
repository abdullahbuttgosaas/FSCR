# Batch 03 - General Ledger gap fill (FSCRT_SS_GF_)

Date 01/12/2026, tester SS, test environment. Sitting 2.

## Time log
| Time | Step |
|---|---|
| 16:18 | Sign-in (second attempt; the first tab was closed by mistake) - waiting time |
| 16:19 | Tracker rebuilt from the 10 cards: matches; no retest pending. Unsafe card (statistical units) re-judged: still no test-owned chart (REST count 0) |
| 16:19-16:21 | Lookup probes: GL user lookup types are in standardLookups (GL module); type + code created by REST; task export lists them |
| 16:21-16:26 | Intercompany lookups: REST probe in an FUN sub-module not listed by the task; CSV try 1 refused (ModuleId), try 2 loaded with the Financials Common module id |
| 16:26-16:33 | Two skills; fresh tests LT1F / LT4F; exports of 5 more candidates; sequence header and automation exclusion loaded |
| 16:33-16:38 | Sequence: compare PASS, skill, fresh test. Automation: exclusion not processed without the shared setup row -> written (unsafe) |
| 16:38-16:43 | Revaluations: 2 tries refused (required codes unknown) -> left open. Balancing rule for own source/category loaded, compare PASS |
| 16:43-16:50 | Balancing rule skill + fresh test IB1F; cards and evidence |

## Tasks
| Task | Status | Working min | Waiting min | Test records (FSM ProcessId) |
|---|---|---:|---:|---|
| GL_MANAGE_GENERAL_LEDGER_LOOKUPS | tested (REST) | 18 | 8 | FSCRT_SS_GF_LT1/C1, LT1F/C1F |
| FUN_MANAGE_APPLICATION_LOOKUP | tested | 22 | 12 | LT2/C2 (REST probe), LT3 refused (4502883), LT4/C4 (4502891), LT4F/C4F (4502910) |
| GL_MANAGE_ACCOUNTING_AND_REPORTING_SEQUENCES | tested | 16 | 8 | FSCRT_SS_GF_SQ1 (4502912), SQ1F (4502923) |
| ORA_GL_MANAGE_ACCOUNTING_AUTOMATION | written (unsafe to test) | 10 | 6 | none (exclusion alone not processed, 4502911) |
| FUN_MANAGE_INTERCOMPANY_BALANCING_RULES | tested | 18 | 8 | rules for JS1/JC1 (4502947) and JS1F/JC1F (4502963) |

Also worked on, not counted: GL_CREATE_REVALUATION_DEFINITION, open after 2 of 3 tries (4502926, 4502932).
Minutes are approximate (tasks ran in parallel).

## Problems and findings
- Lookups: the FSM task export for GL lookups lists user lookup types of the GL module (ModuleKey GL); the intercompany
  lookups export lists none, even after a successful load through its own import. Proof there is REST.
- Lookup CSV rows need ModuleId (JBO-27014 without it); read it live from a seeded lookup type of the module.
- Accounting automation: child rows (exclusions) are processed only with the single setup row; re-sending that row is an
  update of a shared record -> written (unsafe).
- Sequences: GaplessFlag is stored as G whatever we send (N or nothing).
- Revaluations: required FromCurrencyOptionCode, ConversionRateOptionCode, RangeModeFlag; code values not found in any
  lookup resource and the docs index is script-loaded. Next: get the codes, then try 3.
- Balancing rules: a rule limited to a test journal source and category applies only to test journals (safe).

## What is left
See MODULE_TRACKER.csv.
