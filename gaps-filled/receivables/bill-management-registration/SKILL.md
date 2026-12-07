---
skill_id: "gosaas.gap-fills.receivables.bill-management-registration"
name: "Manage Bill Management Registration: register a customer contact for Bill Management by REST (GoSaaS gap fill, written, NOT tested: unsafe)"
description: "How a Bill Management user registration is read and created through REST fscmRestApi billManagementUsers. NOT posted: a registration creates a sign-in for a customer contact and sends an email invitation. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 15, 2026-12-07. Written from live read-only REST checks; never posted. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables / Bill Management)"
task_code: "ORA_ARB_SETUP_BILL_MANAGEMENT_REGISTRATION"
task_name: "Manage Bill Management Registration"
dataloader_import_mode: "REST"
type: "import"
owner_team: "GoSaaS"
version: "1.0.0"
status_note: "written (unsafe to test)"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "gosaas revenue-management/scripts/rest_call.py"
  - "a customer with a customer account (account number) and a contact email; Bill Management set up (gap skill bill-management-system-options)"
side_effects:
  - "A POST would register a person for the customer self-service billing site: a new sign-in identity and an email to the address given. Not run."
---

# Manage Bill Management Registration (GoSaaS gap fill, written only)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog marks this task CSV flag N (VERIFIED: no CSV export is made). Labels: **VERIFIED** = seen live read-only (2026-12-07) · **GUESS** = not run. **Nothing was posted.**

## What it is
Oracle Bill Management is the self-service site where customer contacts see and pay their bills. A registration links a person (name, email) to a customer account and gives them a sign-in. REST (VERIFIED, `describe`): `/fscmRestApi/resources/11.13.18.05/billManagementUsers`, attributes `BillManagementUserRegistrationId`, `Name`, `EmailAddress`, `AccountNumber`, `CustomerName`, `RegistrationStatus` (+ audit). Other names tried (HTTP 404): `billManagementRegistrations`, `receivablesBillManagementRegistrations`, `billManagementSystemOptions`.

## Why it was not tested (unsafe)
1. A registration creates a login identity for a person outside the company and sends an email invitation to the address given: an outward message and an account, which needs the owner's explicit approval each time.
2. It needs a customer **account** number; the test customers made by REST (gap skill `create-customer`) have none (no REST for customer accounts).
Rule used: creating an identity and sending a message on someone's behalf is not a safe test; written, not posted.

## Placeholders
```text
FSCR = the FSCR root folder (read only); H = <GAPS>/revenue-management/scripts; RUN = a new work folder outside FSCR and git
ACCT = the customer account number; PERSON = the contact's name; EMAIL = an address the owner controls
```

## Step 1. Read (VERIFIED, safe; print counts only: rows hold people's names and emails)
VERIFIED 2026-12-07: HTTP 200, 0 registrations. (Asking for `fields=AccountNumber,...` gave HTTP 500; use the fields below.)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; timeout 120 python -B "<H>/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/billManagementUsers --query onlyData=true --query limit=50 --query "fields=BillManagementUserRegistrationId,RegistrationStatus" --output before.json > before.log 2>&1
python -I -c "import json,collections; it=json.load(open('before.json'))['items']; print(len(it), collections.Counter(r.get('RegistrationStatus') for r in it))"
```

## Step 2. Register (GUESS, only with the owner's written approval naming ACCT and EMAIL)
Body (GUESS shape, from `describe`): `{"Name": "<PERSON>", "EmailAddress": "<EMAIL>", "AccountNumber": "<ACCT>"}`; POST once; GET again before any retry. Expect Oracle to send an invitation to EMAIL (GUESS).

## Step 3. Read back (GUESS)
Step 1 with `q=AccountNumber='<ACCT>'`: one row, `RegistrationStatus` pending or registered.

## Rules and limits
1. Never post without the owner's written approval; never use a real person's email in a test.
2. Every create detail is GUESS; checked only read-only on one environment.
