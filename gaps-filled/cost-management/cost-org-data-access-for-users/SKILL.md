---
skill_id: "gosaas.gap-fills.cost-management.cost-org-data-access-for-users"
name: "Manage Cost Organization Data Access for Users: grant a user a costing role for one cost organization (GoSaaS gap fill, REST)"
description: "Adds one data assignment (user + Cost Accountant role + security context Cost organization + cost organization) through the REST resource dataSecurities, run with FSCR's REST client. Tested on an own test user and an own test cost organization. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Cost Management batch 04, 2026-12-03. NOT official FSCR."
task_code: "ORA_CST_MANAGE_COST_ORG_DATA_ACCESS"
task_name: "Manage Cost Organization Data Access for Users"
type: "rest"
owner_team: "GoSaaS"
version: "1.0.0"
---

# Manage Cost Organization Data Access for Users (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** No FSM CSV: FSCR's task export refuses it (`CSVExportImportSupportedFlag N`, VERIFIED 2026-12-03). The task is the "Manage Data Access for Users" page limited to cost organizations; the record is a row of the REST resource `dataSecurities` with security context `Cost organization` (VERIFIED).
> Labels: **VERIFIED** = seen live (2026-12-03) · **GUESS** = not run live.

## What it is and when to use
Cost Management job roles (Cost Accountant) are data roles by context: a user holding the role sees a cost organization only when a data assignment says so. Cost CSV rows that name a cost organization are also refused for the signed-in account without such a grant (`CostOrganizationId isn't valid`, VERIFIED in this module). This skill lists those assignments and adds ONE new one.

## Placeholders
```text
FSCR = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder (holds common-features/ and cost-management/)
W    = <GAPS>/cost-management/scripts/rest_call.py   (runs FSCR's fusion_rest_client.py unchanged; shows Oracle's error text)
RR   = <GAPS>/cost-management/scripts/rest_read.py   (read-only GET; prints only the fields you name)
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo (absolute path; on Windows E:/..., never /e/...)
USER = the user who gets access. For a test: your own new test user (prefix name, nobody signs in), Prerequisite 1
ROLE = the role's display name, Cost Accountant; ROLE_CODE = ORA_CST_COST_ACCOUNTANT_JOB
CO   = the cost organization exactly as Oracle's list holds it (Prerequisite 3); for a test, your own test cost organization
```
`R=/fscmRestApi/resources/11.13.18.05/dataSecurities`. Run every command from RUN (`cd "<RUN>"`); reads may be wrapped in `timeout 120` (a hang = sign in again). Git Bash: `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`; Windows: `python` for `python3`. Call pattern for the write: `cd "<RUN>"; timeout 120 python3 -B "<W>" "<FSCR>" <R> --method POST --body-file post.json --header "Content-Type=application/vnd.oracle.adf.resourceitem+json" --no-open-browser --output post_out.json > post.log 2>&1; echo rc=$?`. On `rc=1` the last line of `post.log` is Oracle's own message.

## Sign-in
FSCR `core/auth/fusion-oauth-authentication` (`python3 -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto`, a person completes the browser page; never type credentials). On HTTP 401/403 or a hang, sign in again. **Never print user names** other than your own test user: in reads never ask for `UserName` or `Userrf` fields, and filter on `Userrf` only with your own test user. Never print tokens or the server address.

## Step 1. Read (VERIFIED)
```bash
python3 "<RR>" "<FSCR>" dataSecurities "q=SecurityContext='Cost organization'" limit=200 --fields RoleNameCr,RoleCommonName,SecurityContextValue
```
Shows which roles use the context (VERIFIED: mostly Cost Accountant `ORA_CST_COST_ACCOUNTANT_JOB`) and which cost organizations already have grants.

## Prerequisites (numbered; do them in order)
1. **USER exists and already has ROLE.** Oracle checks this (VERIFIED in Common Features: a user without the role is refused with `LOV_RoleNameCr ... no matching row`). For a test: follow `<GAPS>/common-features/create-implementation-users/SKILL.md` Step 1, then Steps 2 to 4 (no roles, mailbox `@example.com`), then give it ROLE with its Step 5 (`displayName` Cost Accountant, `roleCode` ORA_CST_COST_ACCOUNTANT_JOB) and prove it with its Step 6 (`roles` holds ORA_CST_COST_ACCOUNTANT_JOB). Step 5 success line: `Result: completed_existing_user_role_assignment` (VERIFIED). Never add a role to another person's user.
2. **CO exists.** For a test use a cost organization of your own (skill `<GAPS>/cost-management/manage-cost-organizations`; if one with your prefix exists, you may reuse it). Read it: `python3 "<RR>" "<FSCR>" costOrganizations "q=CostOrganizationName LIKE '<PREFIX>%'" --fields CostOrganizationCode,CostOrganizationName`. Never grant a test user a real cost organization.
3. **CO is in Oracle's list for this context.** Read the list through any existing grant of the context:
```bash
python3 "<RR>" "<FSCR>" dataSecurities "q=SecurityContext='Cost organization'" limit=1 --fields UserRoleDataAssignmentId
python3 "<RR>" "<FSCR>" "dataSecurities/<that id>/child/securityContextValues" limit=200 --fields Name
```
VERIFIED: a new cost organization made by CSV appears in this list at once by its name (15 entries in our test). Use CO = that `Name`.
4. **No row yet** for USER + ROLE + CO:
```bash
python3 "<RR>" "<FSCR>" dataSecurities "q=Userrf='<USER>'" --fields RoleCommonName,SecurityContext,SecurityContextValue,ActiveFlag
```
**Filter on `Userrf`, never on `UserName`** (`UserName` returns count 0 even when rows exist, VERIFIED in Manufacturing). For a new test user expect `count 0`.

## Step 2. Grant (POST once)
`<RUN>/post.json`:
```json
{"UserName":"<USER>","RoleNameCr":"Cost Accountant","SecurityContext":"Cost organization","SecurityContextValue":"<CO>","ActiveFlag":true}
```
POST it (call pattern above) → want `rc=0` and `HTTP 201` as the first line of `post.log` (VERIFIED). Print only these fields: `python3 -I -c "import json; d=json.load(open('post_out.json')); print({k:d.get(k) for k in ('RoleCommonName','SecurityContext','SecurityContextValue','ActiveFlag','UserRoleDataAssignmentId')})"` → `ORA_CST_COST_ACCOUNTANT_JOB`, `Cost organization`, CO, `True` and a new id (VERIFIED).
- `RoleNameCr` takes the display name, not the code.
- Never send an `Upsert-Mode` header.
- **Dropped connection or time-out after the POST:** do not POST again; wait 2 minutes and do Step 3.

## Step 3. Read back (VERIFIED)
Prerequisite 4's read again → `count 1` (for a new test user), `ORA_CST_COST_ACCOUNTANT_JOB`, `Cost organization`, CO, `ActiveFlag True`.

## Rules and limits
1. A grant to a real user lets that person see and change a real cost organization's costs: only on the environment owner's written request. For tests use only your own test user, which nobody signs in with, and your own test cost organization.
2. Never deactivate, change or delete an existing grant.
3. Full REST rows hold user names: keep them in RUN only, never in a repo, report or image.

## Worked example (2026-12-03)
| Step | Values | Result |
|---|---|---|
| test user | `GAPFILL_AB_CM4_U1` (no roles) + Cost Accountant | created; SCIM read shows `ORA_CST_COST_ACCOUNTANT_JOB` |
| cost organization | own `GAPFILL_AB_CM4_CO1` (on own test legal entity) | in the context list by name |
| POST | user + Cost Accountant + `GAPFILL_AB_CM4_CO1` | HTTP 201; read back by `Userrf`: count 1, active |
