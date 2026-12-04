# Project Financial Management, batch 18 result (AB, sitting 7)

Prefix `GAPFILL_AB_PF18_`. Labor costing rules, two descriptive flexfield tasks, invoice formats and capitalized interest rate schedules.

## Time log (2026-12-05, PC)

| Step | Minutes |
|---|---|
| Writing and own tests plus fresh tests (sum of the table, working) | 93 |
| Waiting (imports, exports, sub-agent runs; sign-in not counted) | 44 |

Minutes are estimates (batch shares); sign-in is never task time. Fresh tests ran as sub-agents.

## Table

| Task | Status | Route | Write+test min | Waiting min | Test records / ProcessIds |
|---|---|---|---:|---:|---|
| PJF_MANAGE_LABOR_COSTING_RULES | tested | FSM CSV (PJF_LABOR_COSTING_RULE | 16 | 8 | GAPFILL_AB_PF18_LC2; ProcessId 100004743574260 |
| ORA_PJT_MANAGE_PROJECT_DESCR_FLEX | tested | FSM CSV (FND_APP_DESCRIPTIVE_FLEXFIELD parent unchanged + context + context segment) | 14 | 6 | GAPFILL_AB_PF18_CTX1; ProcessId 100004743575505 |
| PJF_MANAGE_PROJECT_FOUNDATION_DESCRIPTIVE_FLEXFIELDS | tested | FSM CSV (FND_APP_DESCRIPTIVE_FLEXFIELD parent unchanged + context + context segment) | 14 | 6 | GAPFILL_AB_PF18_CTX2; ProcessId 100004744543006 |
| PJB_MANAGE_INVOICE_FORMATS | failed | FSM CSV (PJB_INVOICE_FORMAT + PJB_INVOICE_FORMAT_DETAIL) | 28 | 14 | (none: all 4 tries refused); ProcessId 100004743571887; 100004743573292; 100004744542303; 100004743573322 |
| PJC_MANAGE_CAPITALIZED_INTEREST_RATE_SCHEDULES | failed | FSM CSV (PJC_CAPINT_RATE_SCHEDULE + VERSION + MULTIPLIER) | 21 | 10 | (none: all 3 tries refused); ProcessId 100004743571915; 100004743574384; 100004743574410 |
| Total | 3 tested, 2 failed | | 93 | 44 | |

Test records: all names start with the batch prefix; none can be deleted by CSV.

## Problems and findings
- Labor costing rules: Oracle wants the lookup columns LookupType, LookupCode and Meaning filled as well as CostingMethod (try 1 refused, try 2 passed).
- Descriptive flexfields: new disabled contexts with one text segment, built with dff_context_package.py; the two tasks use different flexfields (project vs task structure).
- Manage Invoice Formats FAILED after 4 tries (cause and next step on its card): the grouping option and the detail row columns cannot be read (no REST, empty export).
- Manage Capitalized Interest Rate Schedules FAILED after 3 tries: no ACTIVE organization hierarchy exists (the only organization tree is DRAFT; the only active tree is a department tree).
- Lookup searches by name need an upper case `LIKE` in `q=`; lower case `like` returns 0 rows silently.

## What is left
Two failed tasks need one screen-made example (invoice format) or an active organization tree (capitalized interest) and then a retry.
