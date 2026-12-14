---
name: manage-payment-process-profiles
task_code: IBY_MANAGE_PAYMENT_PROCESS_PROFILES
task_name: Manage Payment Process Profiles
module: Payables
route: FSM setup CSV export/import (task level), ORA_IBY_PAYMENT_PROCESS_PROFILE.csv + 8 child CSVs; REST read-back paymentProcessProfilesLOV
---

# Manage Payment Process Profiles (CSV)

## What it is and when to use

Creates an Oracle Payments payment process profile (PPP; business object "Payment Process Profile Usage")
through the FSM setup CSV import of task `IBY_MANAGE_PAYMENT_PROCESS_PROFILES`. A profile says how
payments are built and sent: processing type (printed / electronic), payment file format, grouping and
instruction-creation rules, remittance advice, transmission, and USAGE RULES (which payment methods,
disbursement bank accounts, currencies and business units may use it).

The safe way to make one is to clone an existing, non-seeded profile from the export under a new code,
with a helper script, and restrict its usage to one payment method.

## Placeholders

| Placeholder | Meaning |
| --- | --- |
| `<FSCR_ROOT>` | FSCR repository root (run every command from there) |
| `<RUN>` | a run folder OUTSIDE the repository and outside any git repo |
| `<NEW_CODE>` | the new profile code, e.g. your test prefix + `PPP1` (tested with 16-17 characters) |
| `<NEW_NAME>` | the new profile name, e.g. `<NEW_CODE> Test` |
| `<SRC_CODE>` | the code of an existing NON-seeded profile to clone (prerequisite 3) |
| `<PM_CODE>` | the payment method the profile may be used with (prerequisite 2) |
| `<START_DATE>` | `YYYY/MM/DD` (e.g. the first day of the current month) |
| `<GF_SCRIPTS>` | `gaps-filled/payables/scripts` inside the pack (helper scripts, standard library only) |
| `<TASK_SCRIPTS>` | `gaps-filled/payables/manage-payment-process-profiles/scripts` inside the pack |
| `<YOUR_TEST_PREFIX>` | the common start of your new codes (a safety check in the builder) |
| `<REST_VER>` | `11.13.18.05` |

Create `<RUN>` first (`mkdir -p <RUN>`). Do not share it: the raw export CSVs and logs in it hold user names.

## Sign-in

Use FSCR's `core/auth/fusion-oauth-authentication` (`fusion_login.py`, token cache `auto`). A sign-in lasts
about one hour. If you are not allowed to sign in yourself, stop and report on HTTP 401/403; otherwise
sign in again and continue. Never print tokens, server addresses or user names.

## Export (read only)

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code IBY_MANAGE_PAYMENT_PROCESS_PROFILES --run <RUN> --label before
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip
```

"status (unknown)" is normal. Nine CSVs (VERIFIED), all keyed by `SystemProfileCode` (children repeat it
in `ORA_IBY_PAYMENT_PROCESS_PROFILE.SystemProfileCode`):

| CSV | Rows per profile | Content |
| --- | --- | --- |
| `ORA_IBY_PAYMENT_PROCESS_PROFILE.csv` | 1 | header: name, ProcessingType, PaymentFormatCode, MarkCompleteEvent, transmission, SeededFlag, StartDate/EndDate, Suffix |
| `IBY_PAYMENT_CREATION_RULE.csv`, `IBY_PAYMENT_INSTRUCTION_CREATION_RULE.csv`, `ORA_PAYMENT_GROUPING_RULE.csv`, `ORA_PAYMENT_PROCESS_REMIT_ADVICE.csv` | 1 each | rules |
| `IBY_PAYMENT_PROCESS_PROFILE.csv` | 4 or more | usage rules: `ApplicableTypeCode` = `PAYMENT_METHOD`, `INTERNAL_BANK_ACCOUNT`, `CURRENCY_CODE`, `PAYER_ORG`; empty value = all; a specific payment method goes in `ApplicableValueTo` (VERIFIED) |
| `ORA_ACCOUNT_PAYMENT_PROFILE.csv` | 1 | the account-level payment profile (PaymentProfileName) |
| `ORA_IBY_PAYMENT_PROCESS_PROFILE_TRANSLATION.csv`, `ORA_ACCOUNT_PAYMENT_PROFILE_TRANSLATION.csv` | 1 each | US translation |

## Prerequisites

1. Signed in (the export above worked).
2. A payment method `<PM_CODE>` (task `IBY_MANAGE_PAYMENT_METHODS`; for a test, your own test method made
   with the gap skill `manage-payment-methods`). Check it exists (`items: 1`):
   ```bash
   python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/disbursementPaymentMethodsLOV \
     --q "PaymentMethodCode='<PM_CODE>'" --fields PaymentMethodCode,PaymentMethodName --out <RUN>/pm.json
   ```
   Restricting usage to your own test method keeps the new profile out of everyone else's payments: a
   profile that may be used with ALL methods could become the automatically chosen profile for other
   payments (GUESS), so do not create one for a test.
3. `<SRC_CODE>`: a profile with `SeededFlag` = `N` whose payment format exists (a printed profile with the
   seeded `IBY_PAY_CHK_STANDARD_1` check format and no transmission was cloned live, VERIFIED):
   `python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip --file ORA_IBY_PAYMENT_PROCESS_PROFILE.csv --cols SystemProfileCode,SeededFlag,ProcessingType,PaymentFormatCode,TransmitProtocolCode --rows 200`
   (pick one with SeededFlag N and TransmitProtocolCode empty).
4. `<NEW_CODE>` must be new (`items: 0` = free):
   ```bash
   python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/paymentProcessProfilesLOV \
     --q "PaymentProcessProfileCode='<NEW_CODE>'" --fields PaymentProcessProfileCode --out <RUN>/code_check.json
   ```

## Build rows

```bash
python3 <TASK_SCRIPTS>/clone_ppp_rows.py --export <RUN>/before.zip --source-code <SRC_CODE> \
  --code <NEW_CODE> --name "<NEW_NAME>" --payment-method <PM_CODE> --start-date <START_DATE> --out <RUN>/rows.json
python3 <GF_SCRIPTS>/build_fsm_package.py --export <RUN>/before.zip --rows <RUN>/rows.json \
  --prefix <YOUR_TEST_PREFIX> --out <RUN>/load.zip
```

The clone script copies every row of the source profile, drops who/date columns, renames the code, the
profile name, the description and the account payment profile name, sets SeededFlag N, drops the header
`Suffix`, and writes 4 usage rows: PAYMENT_METHOD = `<PM_CODE>` and "all" for the other three types.
Expected: 1 row in each CSV except `IBY_PAYMENT_PROCESS_PROFILE.csv` (4).

## Import

```bash
python3 <GF_SCRIPTS>/gf_import.py --task-code IBY_MANAGE_PAYMENT_PROCESS_PROFILES --zip <RUN>/load.zip --run <RUN> --label imp1
```

Keep the printed ProcessId. "StatusCode: (no result yet)" / "(unknown)" lines are normal; the redacted log
decides. Pass: "Payment Process Profile Usage ... PaymentProcessProfile ... A total of 1 rows were processed.
0 rows of them failed" (the log counts only the header; VERIFIED). If the connection drops after the import
started, never import again: wait 2 minutes and do the read-back.

## Read back

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code IBY_MANAGE_PAYMENT_PROCESS_PROFILES --run <RUN> --label after
python3 <GF_SCRIPTS>/compare_fsm_exports.py --before <RUN>/before.zip --after <RUN>/after.zip --prefix <YOUR_TEST_PREFIX>
python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/paymentProcessProfilesLOV \
  --q "PaymentProcessProfileCode='<NEW_CODE>'" --fields PaymentProcessProfileCode,PaymentProcessProfileName,ProcessingType,PaymentFileFormatCode,Status --out <RUN>/rest_readback.json
```

Pass: every CSV +1 except usage +4, "removed/changed 0", `RESULT: OK`; REST `items: 1`, Status `Active`.

## Rules and limits

- New profiles only; never send an existing profile (it would update it). Never clone a seeded profile's
  SeededFlag Y.
- Electronic profiles with transmission or a payment system (Suffix) need those records (transmission
  configuration, payment system account); not tested (GUESS).
- Records cannot be deleted by import; end-date a test profile on the screen (only the environment owner).

## Worked example (VERIFIED, 2026-12-07)

- Export before: 112 profiles (5 non-seeded), usage 458 rows (at that time).
- `FSCRT_AK_GF_PPP1` (clone of a non-seeded printed profile, usage = test method FSCRT_AK_GF_PM1 only):
  ProcessId 100004744567148, 1 row processed, 0 failed, first try. Compare: 8 CSVs +1, usage +4,
  removed/changed 0. REST: 1 item, PRINTED, IBY_PAY_CHK_STANDARD_1, Active.
