---
skill_id: "gosaas.gap-fills.manufacturing.mfg-plant-data-access-for-users"
name: "Manage Manufacturing Plant Data Access for Users: grant a user a manufacturing role for one plant (GoSaaS gap fill, REST)"
description: "Adds one data assignment (user + manufacturing job role + security context Manufacturing plant + plant) through the REST resource dataSecurities, run with FSCR's REST client. Tested on an own test user that nobody signs in with. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Manufacturing batch 01, 2026-12-03. NOT official FSCR."
task_code: "ORA_RCS_MANAGE_MFG_PLANT_DATA_ACCESS_FOR_USERS"
task_name: "Manage Manufacturing Plant Data Access for Users"
type: "rest"
owner_team: "GoSaaS"
version: "1.0.3"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "core.fusion-api.rest-api-client (through the GoSaaS wrapper rest_call.py)"
  - "gap skill common-features/create-implementation-users (own test user; its Step 5 gives the role)"
side_effects:
  - "Adds one data assignment: USER can use ROLE for PLANT. On a real user that person then sees and changes that plant's manufacturing data."
---

# Manage Manufacturing Plant Data Access for Users (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** No FSM CSV: FSCR's task export refuses it (`CSVExportImportSupportedFlag N`, VERIFIED 2026-12-03). FSCR has no skill. The task is the "Manage Data Access for Users" page limited to manufacturing plants; the record is a row of the REST resource `dataSecurities` with security context `Manufacturing plant` (VERIFIED).
> Labels: **VERIFIED** = seen live (2026-12-03) · **GUESS** = not run live.

## What it is and when to use
Manufacturing job roles (Production Supervisor, Production Operator, Manufacturing Engineer...) are data roles by context: a user holding the role sees a plant only when a data assignment says so. This skill lists those assignments and adds ONE new one.

## Placeholders
```text
FSCR  = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties filled in). Read only.
GAPS  = the gaps-filled folder (holds common-features/ and manufacturing/)
W     = <GAPS>/manufacturing/scripts/rest_call.py   (runs FSCR's fusion_rest_client.py unchanged; shows Oracle's error text)
RR    = <GAPS>/manufacturing/scripts/rest_read.py   (read-only GET; prints only the fields you name)
RUN   = a NEW empty work folder OUTSIDE FSCR and outside any git repo (absolute path)
USER  = the user who gets access. For a test: your own new test user (prefix name, nobody signs in), Prerequisite 1
ROLE  = the role's display name, e.g. Production Supervisor; ROLE_CODE = its code, e.g. ORA_WIE_PRODUCTION_SUPERVISOR_JOB
PLANT = the plant value exactly as Oracle's list holds it (Prerequisite 3), e.g. an organization name
```
`R=/fscmRestApi/resources/11.13.18.05/dataSecurities`. Run every command from RUN (`cd "<RUN>"`); reads may also be wrapped in `timeout 120` (a hang = sign in again). Git Bash: `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`, paths as `E:/...`; Windows: `python` for `python3`. Call pattern for writes: `cd "<RUN>"; timeout 120 python3 -B "<W>" "<FSCR>" <endpoint> --method POST --body-file f.json --header "Content-Type=application/vnd.oracle.adf.resourceitem+json" --no-open-browser --output x.json > x.log 2>&1; echo rc=$?`. On `rc=1` the last line of `x.log` is Oracle's own message.

## Sign-in
FSCR `core/auth/fusion-oauth-authentication` (`python3 -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto`, a person completes the browser page; never type credentials). On HTTP 401/403 or a hang, sign in again. **Never print user names** other than your own test user: in reads never ask for `UserName` or `Userrf` fields, except when the filter is your own test user. Never print tokens or the server address.

## Step 1. Read (VERIFIED)
```bash
python3 "<RR>" "<FSCR>" dataSecurities "q=SecurityContext='Manufacturing plant'" limit=200 --fields RoleNameCr,RoleCommonName,SecurityContextValue
```
Shows which roles use the context (VERIFIED: Production Supervisor `ORA_WIE_PRODUCTION_SUPERVISOR_JOB`, Production Operator `ORA_WIE_PRODUCTION_OPERATOR_JOB`, Manufacturing Engineer `ORA_WIS_MANUFACTURING_ENGINEER_JOB`) and which plants already have grants.

## Prerequisites (numbered; do them in order)
1. **USER exists and already has ROLE.** Oracle checks this (a user without the role is refused with `LOV_RoleNameCr ... no matching row`, VERIFIED in Common Features). For a test: follow `<GAPS>/common-features/create-implementation-users/SKILL.md` Step 1 (safe run), then Steps 2 to 4 (no roles, mailbox `@example.com`), then give it ROLE with its Step 5 (`displayName` = ROLE, `roleCode` = ROLE_CODE) and prove it with its Step 6 (`roles` holds ROLE_CODE). Step 5 success line: `Result: completed_existing_user_role_assignment` (VERIFIED). Step 5 may show `status error` for the role step although the role was added (known false alarm, VERIFIED): trust the Step 6 read. Never add a role to another person's user.
2. **ROLE uses the context** `Manufacturing plant` (Step 1).
3. **PLANT is in Oracle's list for this context.** Not every manufacturing plant is (VERIFIED: a plant with `ManufacturingPlantFlag` true was refused with `LOV_SecurityContextValue ... no matching row`). Read the list through any existing grant of this context:
```bash
python3 "<RR>" "<FSCR>" dataSecurities "q=SecurityContext='Manufacturing plant'" limit=1 --fields UserRoleDataAssignmentId
python3 "<RR>" "<FSCR>" "dataSecurities/<that id>/child/securityContextValues" limit=200 --fields Name
```
The list holds the organization code and the organization name of each plant in it (two entries per plant, or one when its code and name are the same; which comes first varies, and the two are not always next to each other; VERIFIED: 36 plants x 2 + 8 plants x 1 = 80 entries). Not every manufacturing plant is in it (one was missing in our test), and the count grows as plants are added. To know which entry is a name, compare with `python3 "<RR>" "<FSCR>" inventoryOrganizations "q=ManufacturingPlantFlag=true" limit=200 --fields OrganizationCode,OrganizationName`. Pick PLANT = an **organization name** that is in the list (VERIFIED: the names `TEST-WO` (code WOE01) and `GoSaaS Inventory`; a code is GUESS). The list is probably the same for every grant of this context (GUESS: only read through one grant). (If no grant of this context exists yet, there is no id to read from: GUESS, use a plant whose name appears in Step 1 of another environment or ask the owner.)
4. **No row yet** for USER + ROLE + PLANT:
```bash
python3 "<RR>" "<FSCR>" dataSecurities "q=Userrf='<USER>'" --fields RoleCommonName,SecurityContext,SecurityContextValue,ActiveFlag,UserRoleDataAssignmentId
```
**Filter on `Userrf`, never on `UserName`** (`q=UserName=...` returns count 0 even when rows exist, VERIFIED). For a new test user expect `count 0`.

## Step 2. Grant (POST once)
`<RUN>/post.json`:
```json
{"UserName":"<USER>","RoleNameCr":"<ROLE>","SecurityContext":"Manufacturing plant","SecurityContextValue":"<PLANT>","ActiveFlag":true}
```
POST it to `<R>` (call pattern above, `--output post_out.json > post.log`) → want `rc=0` and `HTTP 201` as the first line of `post.log`. Print the answer with `python3 -I -c "import json; d=json.load(open('post_out.json')); print({k:d.get(k) for k in ('RoleCommonName','SecurityContext','SecurityContextValue','ActiveFlag','UserRoleDataAssignmentId')})"`; it shows `RoleCommonName` = ROLE_CODE, `SecurityContext` Manufacturing plant, `SecurityContextValue` PLANT, `ActiveFlag true` and a new `UserRoleDataAssignmentId` (VERIFIED). Print only those fields.
- `RoleNameCr` takes the display name, not the code.
- Never send an `Upsert-Mode` header.
- **Dropped connection or time-out after the POST:** do not POST again; wait 2 minutes and do Step 3.

## Step 3. Read back (VERIFIED)
Prerequisite 4's read again → `count 1` (for a new test user), your ROLE_CODE, `Manufacturing plant`, PLANT, `ActiveFlag True`.

## Rules and limits
1. A grant to a real user gives that person access to a real plant: only on the environment owner's written request. For tests use only your own test user, which nobody signs in with.
2. Never deactivate, change or delete an existing grant.
3. Full REST rows hold user names: keep them in RUN only, never in a repo, report or image.

## Worked example (2026-12-03)
| Step | Values | Result |
|---|---|---|
| test user | `GAPFILL_AB_MF1_U1` (no roles) + Production Supervisor | created; SCIM read shows the role |
| POST try 1 | plant `Seattle Manufacturing` (a manufacturing plant, not in the context list) | refused `LOV_SecurityContextValue ... no matching row`; nothing created |
| POST try 2 | plant `TEST-WO` (an organization name in the list) | HTTP 201, read back by `Userrf`: count 1, active |
| fresh test F | `GAPFILL_AB_MF1_U2F`, plant `GoSaaS Inventory` (a name) | HTTP 201 first try, read back count 1 |
| re-test R (v1.0.1) | `GAPFILL_AB_MF1_U3R`, plant `Test Inv Org N01` (a name) | HTTP 201 first try, read back count 1 |
| re-test R2 (v1.0.2) | `GAPFILL_AB_MF1_U4R`, plant `SCM Mfg - 002` (a name) | HTTP 201 first try, read back count 1 |
