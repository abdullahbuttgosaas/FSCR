---
skill_id: "gosaas.gap-fills.inventory-management.inventory-org-data-access-for-users"
name: "Manage Inventory Organization Data Access for Users: grant a user an inventory role for one inventory organization (GoSaaS gap fill, REST)"
description: "Adds one data assignment (user + inventory job role + security context Inventory organization + organization code) through the REST resource dataSecurities, run with FSCR's REST client. Tested on an own test user that nobody signs in with. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Inventory Management batch 10 (sitting 6, AB), 2026-12-06. NOT official FSCR."
task_code: "ORA_FUN_MANAGE_INVENTORY_ORGANIZATION_DATA_ACCESS_FOR_USERS"
task_name: "Manage Inventory Organization Data Access for Users"
type: "rest"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "core.fusion-api.rest-api-client (through the GoSaaS wrapper rest_call.py)"
  - "gap skill common-features/create-implementation-users (own test user; its Step 5 gives the role)"
side_effects:
  - "Adds one data assignment: USER can use ROLE for ORG. On a real user that person then sees and changes that organization's inventory data."
---

# Manage Inventory Organization Data Access for Users (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** No FSM CSV: FSCR's task export refuses it (`CSVExportImportSupportedFlag N`; export run 2026-12-06 wrote no ZIP, VERIFIED). FSCR has no skill. The task is the "Manage Data Access for Users" page limited to inventory organizations; the record is a row of the REST resource `dataSecurities` with security context `Inventory organization` (VERIFIED).
> Labels: **VERIFIED** = seen live (2026-12-06) · **GUESS** = not run live.

## What it is and when to use
Inventory job roles (Warehouse Operator, Warehouse Manager, Inventory Manager, Receiving Agent, Shipping Agent...) are data roles by context: a user holding the role sees an inventory organization only when a data assignment says so. This skill lists those assignments and adds ONE new one.

## Placeholders
```text
FSCR  = the FSCR root folder (holds core/, shared/ and core/auth/fusionEnv.properties filled in). Read only.
GAPS  = the gaps-filled folder (holds common-features/ and inventory-management/)
W     = <GAPS>/inventory-management/scripts/rest_call.py   (runs FSCR's fusion_rest_client.py unchanged; shows Oracle's error text)
RR    = <GAPS>/inventory-management/scripts/rest_read.py   (read-only GET; prints only the fields you name)
RUN   = a NEW empty work folder OUTSIDE FSCR and outside any git repo (absolute path)
USER  = the user who gets access. For a test: your own new test user (prefix name, nobody signs in), Prerequisite 1
ROLE  = the role's display name, e.g. Warehouse Operator; ROLE_CODE = its code, e.g. ORA_INV_WAREHOUSE_OPERATOR_JOB
ORG   = the organization value exactly as Oracle's list holds it (Prerequisite 3): an inventory organization CODE
```
`R=/fscmRestApi/resources/11.13.18.05/dataSecurities`. Run every command from RUN (`cd "<RUN>"`); reads may be wrapped in `timeout 120` (a hang = sign in again). Git Bash on Windows: `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`, paths as `E:/...`, and `python` for `python3`.
Call pattern for the write: `cd "<RUN>"; timeout 120 python3 -B "<W>" "<FSCR>" <endpoint> --method POST --body-file f.json --header "Content-Type=application/vnd.oracle.adf.resourceitem+json" --no-open-browser --output x.json > x.log 2>&1; echo rc=$?`. On `rc=1` the last line of `x.log` is Oracle's own message.

## Sign-in
FSCR `core/auth/fusion-oauth-authentication` (`cd "<FSCR>"; python3 -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto`; a person completes the browser page; never type credentials). If you were told a sign-in is cached, skip it. On HTTP 401/403 or a hang, sign in again. **Never print user names** other than your own test user: never ask for `UserName` or `Userrf` fields except when the filter is your own test user. Never print tokens or the server address.

## Step 1. Read (VERIFIED)
```bash
python3 "<RR>" "<FSCR>" dataSecurities "q=SecurityContext='Inventory organization'" limit=300 --fields RoleNameCr,RoleCommonName,SecurityContextValue
```
Shows which roles use the context and which organizations already have grants (VERIFIED, 69 rows: for example Inventory Manager `ORA_INV_INVENTORY_MANAGER_JOB`, Warehouse Manager `ORA_INV_WAREHOUSE_MANAGER_JOB`, Warehouse Operator `ORA_INV_WAREHOUSE_OPERATOR_JOB`, Receiving Agent `ORA_RCV_RECEIVING_AGENT_JOB`, Shipping Agent `ORA_WSH_SHIPPING_AGENT_JOB`).

## Prerequisites (numbered; do them in order)
1. **USER exists and already has ROLE.** Oracle checks this (a user without the role is refused with `LOV_RoleNameCr ... no matching row`, VERIFIED in Common Features). For a test: follow `<GAPS>/common-features/create-implementation-users/SKILL.md` Step 1, Steps 2 to 4 (no roles, mailbox `@example.com`), then give it ROLE with its Step 5 (`displayName` = ROLE, `roleCode` = ROLE_CODE) and prove it with its Step 6 (`roles` of the single user holds ROLE_CODE). Step 5 success line: `Result: completed_existing_user_role_assignment` (VERIFIED). Never add a role to another person's user.
2. **ROLE uses the context** `Inventory organization` (Step 1 lists it).
3. **ORG is in Oracle's list for this context.** Read the list through any existing grant of this context:
```bash
python3 "<RR>" "<FSCR>" dataSecurities "q=SecurityContext='Inventory organization'" limit=1 --fields UserRoleDataAssignmentId
python3 "<RR>" "<FSCR>" "dataSecurities/<that id>/child/securityContextValues" limit=300 --fields Name
```
For this context the list holds organization **codes** only (VERIFIED: 129 entries, none with a space; for example `TESTN01`). An organization **name** is refused (VERIFIED: `Test Inv Org N01`, the name of `TESTN01`, gave `LOV_SecurityContextValue ... no matching row`; nothing created). Pick ORG = a code from this list, preferably a test organization. (If no grant of this context exists yet there is no id to read from: GUESS, use a code from `inventoryOrganizations`.)
4. **No row yet** for USER + ROLE + ORG:
```bash
python3 "<RR>" "<FSCR>" dataSecurities "q=Userrf='<USER>'" --fields RoleCommonName,SecurityContext,SecurityContextValue,ActiveFlag,UserRoleDataAssignmentId
```
**Filter on `Userrf`, never on `UserName`** (`q=UserName=...` returns count 0 even when rows exist, VERIFIED in Manufacturing). For a new test user expect `count 0` (VERIFIED).

## Step 2. Grant (POST once)
`<RUN>/post.json`:
```json
{"UserName":"<USER>","RoleNameCr":"<ROLE>","SecurityContext":"Inventory organization","SecurityContextValue":"<ORG>","ActiveFlag":true}
```
POST it to `<R>` (call pattern above, `--output post_out.json > post.log`) → want `rc=0` and `HTTP 201` as the first line of `post.log` (VERIFIED). Print only these fields: `python3 -I -c "import json; d=json.load(open('post_out.json')); print({k:d.get(k) for k in ('RoleCommonName','SecurityContext','SecurityContextValue','ActiveFlag','UserRoleDataAssignmentId')})"`; it shows `RoleCommonName` = ROLE_CODE, `SecurityContext` Inventory organization, `SecurityContextValue` ORG, `ActiveFlag True` and a new `UserRoleDataAssignmentId` (VERIFIED).
- `RoleNameCr` takes the display name, not the code (VERIFIED).
- Never send an `Upsert-Mode` header.
- **Dropped connection or time-out after the POST:** do not POST again; wait 2 minutes and do Step 3.
- A refused POST creates nothing (VERIFIED); fix one thing and try again (at most 3 tries).

## Step 3. Read back (VERIFIED)
Prerequisite 4's read again → `count 1` (for a new test user), ROLE_CODE, `Inventory organization`, ORG, `ActiveFlag True`.

## Rules and limits
1. A grant to a real user gives that person access to a real organization: only on the environment owner's written request. For tests use only your own test user, which nobody signs in with.
2. Never deactivate, change or delete an existing grant.
3. Full REST rows hold user names: keep them in RUN only, never in a repo, report or image.
4. Test users cannot be deleted; they stay without sign-in (no one reads the `@example.com` mailbox).

## Worked example (2026-12-06; do not reuse the names)
| Step | Values | Result |
|---|---|---|
| test user | `GAPFILL_AB_IN6_U1` (no roles) + Warehouse Operator | created; SCIM read shows `ORA_INV_WAREHOUSE_OPERATOR_JOB` |
| POST try 1 | ORG `Test Inv Org N01` (an organization name) | refused `LOV_SecurityContextValue ... no matching row`; nothing created |
| POST try 2 | ORG `TESTN01` (a code in the list) | HTTP 201, read back by `Userrf`: count 1, active |
