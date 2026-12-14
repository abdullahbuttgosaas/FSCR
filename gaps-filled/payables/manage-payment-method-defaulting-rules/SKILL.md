---
name: manage-payment-method-defaulting-rules
task_code: IBY_MANAGE_PAYMENT_METHOD_DEFAULTING_RULES
task_name: Manage Payment Method Defaulting Rules
module: Payables
route: FSM setup CSV export/import (task level), ORA_IBY_PARENT_PYMT_METHOD_DEF_RULE.csv + IBY_FD_PAYMENT_METHOD_DEFAULTING_RULE.csv; no REST resource
---

# Manage Payment Method Defaulting Rules (CSV)

## What it is and when to use

Creates an Oracle Payments payment method defaulting rule (business objects "Payment Method Defaulting Rules"
and "Payment Method Defaulting Rule Usage") through the FSM setup CSV import of task
`IBY_MANAGE_PAYMENT_METHOD_DEFAULTING_RULES`. A rule says: when a payable (invoice) matches these conditions
(business unit, legal entity, transaction type, foreign currency, cross-border), default this payment
method. Rules are evaluated by priority (1 = first); supplier-level defaults win over rules.

Use it to add a rule; this skill never changes an existing rule.

There is no REST resource for these rules (GET `paymentMethodDefaultingRules` and
`disbursementPaymentMethodDefaultingRules` return 404, VERIFIED). Read-back is an export compare.

## Placeholders

| Placeholder | Meaning |
| --- | --- |
| `<FSCR_ROOT>` | FSCR repository root (run every command from there) |
| `<RUN>` | a run folder OUTSIDE the repository and outside any git repo |
| `<RULE_NAME>` | the new rule name (tested with 16-17 characters) |
| `<PM_CODE>` | an existing payment method code (prerequisite 3) |
| `<PRIORITY>` | highest existing `PaymentRulePriority` in the export + 1 (prerequisite 4) |
| `<BU_NAME>` / `<BU_ID>` | the business unit of the condition; `<BU_ID>` read live by REST (prerequisite 2) |
| `<GF_SCRIPTS>` | `gaps-filled/payables/scripts` inside the pack (helper scripts, standard library only) |
| `<YOUR_TEST_PREFIX>` | the common start of your new names (a safety check in the builder) |
| `<REST_VER>` | `11.13.18.05` |

Create `<RUN>` first (`mkdir -p <RUN>`). Do not share it: the raw export CSVs and logs in it hold user names.

## Sign-in

Use FSCR's `core/auth/fusion-oauth-authentication` (`fusion_login.py`, token cache `auto`). A sign-in lasts
about one hour. If you are not allowed to sign in yourself, stop and report on HTTP 401/403; otherwise
sign in again and continue. Never print tokens, server addresses or user names.

## Export (read only)

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code IBY_MANAGE_PAYMENT_METHOD_DEFAULTING_RULES --run <RUN> --label before
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip
```

"status (unknown)" is normal. Two CSVs (VERIFIED):

- `ORA_IBY_PARENT_PYMT_METHOD_DEF_RULE.csv` - one row per rule: PaymentRuleName, PaymentMethodCode,
  PaymentRulePriority, ApplicationShortName (`AP`), and optional PriorityDsp, AllLeFlag, AllBuFlag,
  AllTypeFlag, Currency, Loc (empty in every existing row, VERIFIED).
- `IBY_FD_PAYMENT_METHOD_DEFAULTING_RULE.csv` - the rule's conditions. Every existing rule has exactly FIVE
  condition rows, one per `RuleConditionTypeCode`: `CROSS_BORDER_FLAG`, `FOREIGN_CURRENCY_FLAG`, `PAYER_LE`,
  `PAYER_ORG`, `PAY_PROC_TRXN_TYPE` (VERIFIED). Each row repeats the parent's name, method code and priority
  in the three `ORA_IBY_PARENT_PYMT_METHOD_DEF_RULE.*` columns. `OperatorCode` is `EQ`. An empty
  `RuleConditionValue` means "any". For `PAYER_ORG`, `BuName` holds the BU name and `RuleConditionValue` the
  BU id (VERIFIED). For the two flags, `FOREIGN_AND_DOMESTIC` = any (VERIFIED); `DOMESTIC` / `FOREIGN` (GUESS).

## Prerequisites

1. Signed in (the export above worked).
2. The business unit id, read live (never copied from an export):
   ```bash
   python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/finBusinessUnitsLOV \
     --q "BusinessUnitName='<BU_NAME>'" --fields BusinessUnitId,BusinessUnitName --out <RUN>/bu.json
   ```
   `<BU_ID>` = `BusinessUnitId`. (To make a rule for all BUs, leave `PAYER_ORG` value and BuName empty.)
3. A payment method (task `IBY_MANAGE_PAYMENT_METHODS`; for a test, your own test method, created with the
   gap skill `manage-payment-methods`). Check it exists (`items: 1`):
   ```bash
   python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/disbursementPaymentMethodsLOV \
     --q "PaymentMethodCode='<PM_CODE>'" --fields PaymentMethodCode,PaymentMethodName --out <RUN>/pm.json
   ```
4. `<PRIORITY>`: the highest `PaymentRulePriority` in the export + 1:
   `python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip --file ORA_IBY_PARENT_PYMT_METHOD_DEF_RULE.csv --cols PaymentRuleName,PaymentRulePriority --rows 50`.
   NEVER reuse an existing priority: an existing rule must not move. A new LOWEST-priority rule only applies
   to payables that no earlier rule matches; when an earlier rule has all conditions "any", the new rule is
   never reached at run time (safe for a test on a shared environment).
5. The rule name must be new: it must not appear in the export:
   `python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip --file ORA_IBY_PARENT_PYMT_METHOD_DEF_RULE.csv --grep "<RULE_NAME>"`
   must show 0 rows.

## Build rows

`<RUN>/rows.json` (one rule row, five condition rows; empty values = any):

```json
{"ORA_IBY_PARENT_PYMT_METHOD_DEF_RULE.csv": [
  {"PaymentRuleName": "<RULE_NAME>", "PaymentMethodCode": "<PM_CODE>", "PaymentRulePriority": "<PRIORITY>",
   "ApplicationShortName": "AP"}],
 "IBY_FD_PAYMENT_METHOD_DEFAULTING_RULE.csv": [
  {"ORA_IBY_PARENT_PYMT_METHOD_DEF_RULE.PaymentRuleName": "<RULE_NAME>",
   "ORA_IBY_PARENT_PYMT_METHOD_DEF_RULE.PaymentMethodCode": "<PM_CODE>",
   "ORA_IBY_PARENT_PYMT_METHOD_DEF_RULE.PaymentRulePriority": "<PRIORITY>",
   "RuleConditionTypeCode": "CROSS_BORDER_FLAG", "OperatorCode": "EQ", "RuleConditionValue": "FOREIGN_AND_DOMESTIC"},
  {"...same three parent columns...": "", "RuleConditionTypeCode": "FOREIGN_CURRENCY_FLAG", "OperatorCode": "EQ",
   "RuleConditionValue": "FOREIGN_AND_DOMESTIC"},
  {"...same three parent columns...": "", "RuleConditionTypeCode": "PAYER_LE", "OperatorCode": "EQ", "RuleConditionValue": ""},
  {"...same three parent columns...": "", "RuleConditionTypeCode": "PAYER_ORG", "OperatorCode": "EQ",
   "BuName": "<BU_NAME>", "RuleConditionValue": "<BU_ID>"},
  {"...same three parent columns...": "", "RuleConditionTypeCode": "PAY_PROC_TRXN_TYPE", "OperatorCode": "EQ", "RuleConditionValue": ""}
 ]}
```

Write the three parent columns in full in EVERY condition row (the `"...same three parent columns..."` lines
above are shorthand; write a small script that builds the JSON, with `<BU_ID>` taken from `<RUN>/bu.json`).
Leave who/date columns out. Leave `StringValueFlag`, `RuleConditionEntrySequence` and `LegalEntity` out
(empty): they are empty in every existing row and empty worked (VERIFIED). A condition on one legal entity
(`PAYER_LE` with `LegalEntity` / value filled) was not tested (GUESS). Then:

```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export <RUN>/before.zip --rows <RUN>/rows.json \
  --prefix <YOUR_TEST_PREFIX> --max-len PaymentRuleName=80 --out <RUN>/load.zip
```

The builder keeps every other CSV header-only, so no existing rule is re-sent.

## Import

```bash
python3 <GF_SCRIPTS>/gf_import.py --task-code IBY_MANAGE_PAYMENT_METHOD_DEFAULTING_RULES --zip <RUN>/load.zip --run <RUN> --label imp1
```

Keep the printed ProcessId. "StatusCode: (no result yet)" / "(unknown)" lines are normal; the redacted
log decides pass or fail. Pass: "Payment Method Defaulting Rule Usage ... A total of 1 rows were
processed. 0 rows of them failed" (the log counts only the rule, not its 5 conditions; VERIFIED). If the
connection drops after the import started, never import again: wait 2 minutes and do the read-back.

## Read back

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code IBY_MANAGE_PAYMENT_METHOD_DEFAULTING_RULES --run <RUN> --label after
python3 <GF_SCRIPTS>/compare_fsm_exports.py --before <RUN>/before.zip --after <RUN>/after.zip --prefix <YOUR_TEST_PREFIX>
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/after.zip --file IBY_FD_PAYMENT_METHOD_DEFAULTING_RULE.csv --grep "<RULE_NAME>"
```

Pass: rules +1, conditions +5, "removed/changed 0", `RESULT: OK`; the `PAYER_ORG` row shows `<BU_NAME>` and
`<BU_ID>`. (Only the export proves the result; no REST resource exists.)

## Rules and limits

- New rules only. Never send an existing rule (it would update it) and never reuse a priority.
- Five condition rows per rule, as in every existing rule (VERIFIED); fewer rows were not tried (GUESS: the
  missing types would just mean "any").
- The payment method must exist before the import (prerequisite 3).
- Records cannot be deleted by import. To retire a test rule, end it or delete it on the screen (only the
  environment owner).

## Worked example (VERIFIED, 2026-12-07)

- Export before: 2 rules (priorities 1 and 2), 10 condition rows.
- `FSCRT_AK_GF_PMR1`, priority 3, payment method `FSCRT_AK_GF_PM1`, PAYER_ORG = one BU: ProcessId
  100004743596639, 1 row processed, 0 failed. Compare: rules 2 -> 3, conditions 10 -> 15, removed/changed 0.
