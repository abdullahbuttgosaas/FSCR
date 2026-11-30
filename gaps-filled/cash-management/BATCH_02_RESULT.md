# Cash Management, batch 02 result (AB, sitting 1)

## Time log (2026-12-01)

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Exports and own tests (5 tasks; parse rule sets took 5 imports) | 00:00 | 00:14 | 14 |
| Skills written (v1.0.0) | 00:14 | 00:17 | 3 |
| Fresh F tests (5 agents in parallel) | 00:17 | 00:21 | 4 |
| Wording fixes and R re-tests (rule sets, profile options) | 00:22 | 00:27 | 5 |
| Second fix (profile options v1.0.2) and R2 re-test | 00:27 | 00:30 | 3 |
| Cards, evidence, tracker | | | 4 |

## Table

| Task | Status | Route | Own test | Fresh F | Re-test |
|---|---|---|---|---|---|
| CE_MANAGE_BANK_STATEMENT_RECONCILIATION_RULE_SETS | tested | FSM CSV | GAPFILL_AB_C2_RS1 (100004743505263) | RS2F (100004744460473) PASS, 1 wrong sentence | R: RS3R (100004744460555) PASS |
| CE_MANAGE_CASH_MANAGEMENT_LOOKUPS | tested | FSM CSV + REST read | GAPFILL_AB_C2_LK1 (100004744458797) | LK2F (100004743505825) PASS | not needed |
| CE_MANAGE_CASH_MANAGEMENT_PROFILE_OPTIONS | tested | FSM CSV + REST read | USER GAPFILL_AB_B11_U1 = N (try 2, 100004744460075) | U2F (100004744459416) PASS, 1 wrong sentence | R: U3R (100004744459461) PASS, 2 wrong sentences; R2: U1 on CE_DISABLE_BANK_VAL (100004743500990) PASS |
| CE_MANAGE_PARSE_RULE_SETS | tested | FSM CSV | GAPFILL_AB_C2_PR1 (set 100004744460259, rule 100004744459359) | PR2F (100004743505807) PASS | not needed |
| CE_MANAGE_CASH_MANAGEMENT_DESCRIPTIVE_FLEXFIELDS | tested | FSM CSV | context GAPFILL_AB_C2_CX1 (100004743505716) | CX2F (100004744459433) PASS | not needed |

## Problems and findings

- **Parse rule sets needed 5 imports** (over the 3-try limit). Tries 4 and 5 each followed a cause I had found:
  - Tries 1 and 2: rule syntax refused (CE_PR_INVALID_RULE). Try 3 used the syntax from the Oracle 26D doc, but SourceField ADDENDA was refused.
  - Try 4 used ADDENDA_TXT: the set was made, but the rule row was dropped with no error, because TrxCode was empty.
  - Try 5 added TrxCode (own test code): the rule was added.
  - Lesson: the import log counts only the top object. Always compare the child file too.
- **Profile options:** LevelValue must be the user's SCIM id; the user name gives FND-4686. The export lists SITE values only, so REST is the only read-back and the only guard against an update.
- **Rule sets:** Oracle saves NextRuleOrder as 3 when you send 2 (this is not a change to your record).
- **Lookups:** only CE_INTERNAL_BALANCE_CODES can take new codes (level E). New codes are added disabled.
- **DFF:** the export was empty, so the parent row came from REST. Contexts are disabled and nothing was deployed.

## What is left

Nothing in this batch. All 5 tasks are tested.
