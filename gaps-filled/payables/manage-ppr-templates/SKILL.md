---
name: manage-ppr-templates
task_code: ORA_AP_MANAGE_PAYMENT_PROCESS_REQUEST_TEMPLATE
task_name: Create Payment Process Request Templates
module: Payables
route: FSM setup CSV export/import (task level), ORA_PAYMENT_PROCESS_REQUEST_TEMPLATES.csv (+ 5 optional selection-group CSVs); no REST resource
---

# Create Payment Process Request Templates (CSV)

## What it is and when to use

Creates a Payables payment process request (PPR) template (business object "Payment Process Request
Templates") through the FSM setup CSV import of task `ORA_AP_MANAGE_PAYMENT_PROCESS_REQUEST_TEMPLATE`.
A template stores the invoice selection criteria, payment and processing options of a payment run; it is
used only when someone submits or schedules a PPR with it.

There is no REST resource (GET `paymentProcessRequestTemplates` returns 404, VERIFIED). Read-back is an
export compare.

## Placeholders

| Placeholder | Meaning |
| --- | --- |
| `<FSCR_ROOT>` | FSCR repository root (run every command from there) |
| `<RUN>` | a run folder OUTSIDE the repository and outside any git repo |
| `<TEMPLATE_NAME>` | the new template name (tested with 16-17 characters) |
| `<DESCRIPTION>` | free text |
| `<GF_SCRIPTS>` | `gaps-filled/payables/scripts` inside the pack (helper scripts, standard library only) |
| `<YOUR_TEST_PREFIX>` | the common start of your new names (a safety check in the builder) |

Create `<RUN>` first (`mkdir -p <RUN>`). Do not share it: the raw export CSVs and logs in it hold user names.

## Sign-in

Use FSCR's `core/auth/fusion-oauth-authentication` (`fusion_login.py`, token cache `auto`). A sign-in lasts
about one hour. If you are not allowed to sign in yourself, stop and report on HTTP 401/403; otherwise
sign in again and continue. Never print tokens, server addresses or user names.

## Export (read only)

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code ORA_AP_MANAGE_PAYMENT_PROCESS_REQUEST_TEMPLATE --run <RUN> --label before
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip
```

"status (unknown)" is normal. Six CSVs (VERIFIED):

- `ORA_PAYMENT_PROCESS_REQUEST_TEMPLATES.csv` - one row per template, key `TemplateName`; selection
  (PayGroupOption, CurrencyGroupOption, OuGroupOption, LeGroupOption, SourceGroupOption: `ALL` or `SPECIFY`;
  PayOnlyWhenDue, AddlPayThruDays, priorities, SupplierType/SupplierOrParty/PartyNumber), payment
  (PaymentDateOption, BankAccountName, PaymentDocumentName, PaymentProfileName, PaymentMethodCode),
  processing (PayablesReviewSettings, PaymentsReviewSettings, CreateInstrsFlag, DocumentRejectionLevel,
  PaymentRejectionLevel), approver (FirstApprover, PersonNumber), DFF Attribute1-15.
- `ORA_PPR_BU_GROUP.csv`, `ORA_PPR_CURRENCY_GROUP.csv`, `ORA_PPR_LE_GROUP.csv`, `ORA_PPR_PAY_GROUP.csv`,
  `ORA_PPR_SOURCE_GROUP.csv` - the specified values when an option is `SPECIFY` (key
  `ORA_PAYMENT_PROCESS_REQUEST_TEMPLATES.TemplateName` + the value).

Several columns hold display values, not codes (VERIFIED): e.g. PayOnlyWhenDue `Pay date`,
AcceleratedInvoicesOption `Exclude`, DocumentRejectionLevel `Reject all documents for payee`,
PaymentRejectionLevel `Reject only payments with errors`. Copy them from an existing row; do not invent them.

## Prerequisites

1. Signed in (the export above worked).
2. The name must be new: `python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip --file ORA_PAYMENT_PROCESS_REQUEST_TEMPLATES.csv --grep "<TEMPLATE_NAME>"`
   shows 0 rows.
3. A source row to copy the options from: an existing template in the export WITHOUT a bank account,
   supplier or approver (`BankAccountName`, `SupplierOrParty`, `PersonNumber` empty). The minimal template
   needs no other record. (A template that names a bank account, payment document, payment process profile,
   supplier or approver needs those records to exist; not tested, GUESS.)

## Build rows

Write a small script that reads the source row from `<RUN>/before.zip`, keeps its non-empty values except the
who/date columns (CreatedBy, CreationDate, LastUpdateDate, LastUpdatedBy, LastUpdateLogin), and sets
`TemplateName` = `<TEMPLATE_NAME>`, `Description` = `<DESCRIPTION>` and every `...GroupOption` = `ALL`
(then no selection-group rows are needed). Save as `<RUN>/rows.json`:

```json
{"ORA_PAYMENT_PROCESS_REQUEST_TEMPLATES.csv": [
  {"TemplateName": "<TEMPLATE_NAME>", "Description": "<DESCRIPTION>", "AddlPayThruDays": "0",
   "LowPaymentPriority": "99", "HiPaymentPriority": "1", "PayOnlyWhenDue": "Pay date",
   "AcceleratedInvoicesOption": "Exclude", "ZeroInvAllowedFlag": "N", "PayGroupOption": "ALL",
   "CurrencyGroupOption": "ALL", "OuGroupOption": "ALL", "LeGroupOption": "ALL", "SourceGroupOption": "ALL",
   "PaymentDateOption": "RD", "PaymentConversionRateType": "Corporate", "PayablesReviewSettings": "N",
   "PaymentsReviewSettings": "Y", "CreateInstrsFlag": "N",
   "DocumentRejectionLevel": "Reject all documents for payee",
   "PaymentRejectionLevel": "Reject only payments with errors"}]}
```

(The values above are the ones loaded live, VERIFIED; with the copy script they come from your source row.)

```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export <RUN>/before.zip --rows <RUN>/rows.json \
  --prefix <YOUR_TEST_PREFIX> --out <RUN>/load.zip
```

## Import

```bash
python3 <GF_SCRIPTS>/gf_import.py --task-code ORA_AP_MANAGE_PAYMENT_PROCESS_REQUEST_TEMPLATE --zip <RUN>/load.zip --run <RUN> --label imp1
```

Keep the printed ProcessId. "StatusCode: (no result yet)" / "(unknown)" lines are normal; the redacted log
decides. Pass: "PaymentProcessRequestTemplate ... A total of 1 rows were processed. 0 rows of them failed"
(VERIFIED). If the connection drops after the import started, never import again: wait 2 minutes and do the
read-back.

## Read back

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code ORA_AP_MANAGE_PAYMENT_PROCESS_REQUEST_TEMPLATE --run <RUN> --label after
python3 <GF_SCRIPTS>/compare_fsm_exports.py --before <RUN>/before.zip --after <RUN>/after.zip --prefix <YOUR_TEST_PREFIX>
```

Pass: templates +1, every other CSV +0, "removed/changed 0", `RESULT: OK`.

## Rules and limits

- New templates only; never send an existing template (it would update it).
- A template does nothing until a PPR is submitted or scheduled with it.
- Records cannot be deleted by import; set `InactiveDate` on the screen to retire a test template (only the
  environment owner).

## Worked example (VERIFIED, 2026-12-07)

- Export before: 4 templates (at that time).
- `FSCRT_AK_GF_PPR1` (all selections ALL, no bank account): ProcessId 100004744564951, 1 row processed,
  0 failed, first try. Compare: templates 4 -> 5, others +0, removed/changed 0.
