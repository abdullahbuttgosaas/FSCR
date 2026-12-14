---
name: manage-virtual-card-programs
task_code: ORA_IBY_MANAGE_VIRTUAL_CARD_PROGRAMS
task_name: Manage Virtual Card Programs
module: Payables
route: FSM setup CSV export/import (task level), ORA_IBY_FINANCING_PROGRAM.csv (+ ORA_IBY_FINANCING_PROGRAM_USAGE.csv); no REST resource found
---

# Manage Virtual Card Programs (CSV)

## What it is and when to use

Creates an Oracle Payments virtual card program (business object with detail "VirtualCardProgramServiceVO")
through the FSM setup CSV import of task `ORA_IBY_MANAGE_VIRTUAL_CARD_PROGRAMS`. A virtual card program
describes a card issuer's single-use virtual card offering used to pay supplier invoices; its usage rows
link the program to a payment card (payment instrument) and a purpose.

This skill creates the program header only (VERIFIED). A program without a usage row is not used by any
payment.

## Placeholders

| Placeholder | Meaning |
| --- | --- |
| `<FSCR_ROOT>` | FSCR repository root (run every command from there) |
| `<RUN>` | a run folder OUTSIDE the repository and outside any git repo |
| `<PROGRAM_CODE>` | the new program code, e.g. your test prefix + `VC1` (tested with 15-16 characters) |
| `<PROGRAM_NAME>` / `<DESCRIPTION>` | name and free text |
| `<ISSUER_TYPE>` | a code of lookup `ORA_IBY_VCARD_ISSUER_TYPE` (prerequisite 2) |
| `<CARD_TYPE>` | an ENABLED code of lookup `ORA_IBY_VCARD_TYPE` (prerequisite 2) |
| `<BANK_NAME>` | an existing bank (prerequisite 3) |
| `<START_DATE>` | `YYYY/MM/DD` |
| `<GF_SCRIPTS>` | `gaps-filled/payables/scripts` inside the pack (helper scripts, standard library only) |
| `<YOUR_TEST_PREFIX>` | the common start of your new codes (a safety check in the builder) |
| `<REST_VER>` | `11.13.18.05` |

Create `<RUN>` first (`mkdir -p <RUN>`). Do not share it: the raw export CSVs and logs in it hold user names.

## Sign-in

Use FSCR's `core/auth/fusion-oauth-authentication` (`fusion_login.py`, token cache `auto`). A sign-in lasts
about one hour. If you are not allowed to sign in yourself, stop and report on HTTP 401/403; otherwise
sign in again and continue. Never print tokens, server addresses or user names.

## Export (read only)

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code ORA_IBY_MANAGE_VIRTUAL_CARD_PROGRAMS --run <RUN> --label before
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/before.zip
```

"status (unknown)" is normal. Two CSVs (VERIFIED):

- `ORA_IBY_FINANCING_PROGRAM.csv`: VcardProgramCode (key), VcardProgramName, VcardProgramDesc,
  VcardIssuerTypeCode, VcardTypeCode, BankName, BepName, StartDate, EndDate, SeededFlag, HomeCountry,
  Ownertype, Key1, ExtCompanyId, CreatedFrom, RequestId.
- `ORA_IBY_FINANCING_PROGRAM_USAGE.csv`: `ORA_IBY_FINANCING_PROGRAM.VcardProgramCode`,
  PaymentInstrumentAlias (a payment card), PurposeCode, StartDate, EndDate.

## Prerequisites

1. Signed in (the export above worked).
2. Lookup codes, read live:
   ```bash
   python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/standardLookups \
     --q "LookupType='ORA_IBY_VCARD_ISSUER_TYPE'" --child lookupCodes --fields LookupCode,Meaning,EnabledFlag --out <RUN>/issuer.json
   python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/standardLookups \
     --q "LookupType='ORA_IBY_VCARD_TYPE'" --child lookupCodes --fields LookupCode,Meaning,EnabledFlag --out <RUN>/type.json
   ```
   VERIFIED values: issuer `BANK`; card type `SINGLE_USE` (enabled; `MULTI_USE` is disabled). Purpose
   lookup `ORA_IBY_VCARD_PURPOSE`: `SUP_INV_PMT` (for usage rows).
3. An existing bank (only referenced, not changed):
   ```bash
   python3 <GF_SCRIPTS>/rest_read.py --endpoint /fscmRestApi/resources/<REST_VER>/cashBanks \
     --q "CountryName='United States'" --fields BankName,CountryName --limit 5 --out <RUN>/banks.json
   ```
4. The code must be new: `inspect_export.py <RUN>/before.zip --file ORA_IBY_FINANCING_PROGRAM.csv --grep "<PROGRAM_CODE>"`
   shows 0 rows.

## Build rows

`<RUN>/rows.json` (header only; `<BANK_NAME>` taken from `<RUN>/banks.json`):

```json
{"ORA_IBY_FINANCING_PROGRAM.csv": [
  {"VcardProgramCode": "<PROGRAM_CODE>", "VcardProgramName": "<PROGRAM_NAME>", "VcardProgramDesc": "<DESCRIPTION>",
   "VcardIssuerTypeCode": "BANK", "BankName": "<BANK_NAME>", "VcardTypeCode": "SINGLE_USE",
   "StartDate": "<START_DATE>", "HomeCountry": "US", "SeededFlag": "N"}]}
```

```bash
python3 <GF_SCRIPTS>/build_fsm_package.py --export <RUN>/before.zip --rows <RUN>/rows.json \
  --prefix <YOUR_TEST_PREFIX> --out <RUN>/load.zip
```

## Import

```bash
python3 <GF_SCRIPTS>/gf_import.py --task-code ORA_IBY_MANAGE_VIRTUAL_CARD_PROGRAMS --zip <RUN>/load.zip --run <RUN> --label imp1
```

Keep the printed ProcessId. "StatusCode: (no result yet)" / "(unknown)" lines are normal; the redacted log
decides. Pass: "VirtualCardProgramServiceVO ... A total of 1 rows were processed. 0 rows of them failed"
(VERIFIED). If the connection drops after the import started, never import again: wait 2 minutes and do the
read-back.

## Read back

```bash
python3 <GF_SCRIPTS>/gf_export.py --task-code ORA_IBY_MANAGE_VIRTUAL_CARD_PROGRAMS --run <RUN> --label after
python3 <GF_SCRIPTS>/compare_fsm_exports.py --before <RUN>/before.zip --after <RUN>/after.zip --prefix <YOUR_TEST_PREFIX>
python3 <GF_SCRIPTS>/inspect_export.py <RUN>/after.zip --file ORA_IBY_FINANCING_PROGRAM.csv --grep "<PROGRAM_CODE>"
```

Pass: programs +1, usage +0, "removed/changed 0", `RESULT: OK`; the row shows your code, name, `BANK`,
`SINGLE_USE` and the start date. NOTE (VERIFIED): `BankName` and `HomeCountry` come back EMPTY in the
export even though they were sent and the import succeeded; do not treat that as a failure.

## Rules and limits

- New programs only; never send an existing program (it would update it).
- Usage rows need an existing payment card (PaymentInstrumentAlias) and purpose `SUP_INV_PMT`; not tested
  (GUESS).
- Records cannot be deleted by import; end-date a test program on the screen (only the environment owner).

## Worked example (VERIFIED, 2026-12-07)

- Export before: 0 programs, 0 usages.
- `FSCRT_AK_GF_VC1` (BANK, SINGLE_USE, header only): ProcessId 100004744566263, 1 row processed, 0 failed,
  first try. Compare: programs 0 -> 1, usage 0 -> 0, removed/changed 0.
