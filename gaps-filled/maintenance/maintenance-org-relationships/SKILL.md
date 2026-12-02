# Maintenance Organization Relationships (ORA_MAINTENANCE_ORGANIZATION_RELATIONSHIPSIONSHIPS): link a maintenance organization to another organization

Added by GoSaaS, not part of official FSCR. Gap fill, Maintenance module, 2026-12-02. Version 1.0.0.
Status: WRITTEN, NOT LOAD-TESTED (see "Why not tested"). Read steps VERIFIED; load steps GUESS unless marked.

## What it is and when to use
A maintenance organization relationship says which organization a maintenance-enabled organization supports (for
example, a maintenance organization that maintains the assets of a production plant). Type codes come from lookup
`ORA_CSE_ORG_RELATION_TYPE` (VERIFIED, 4 codes): `ORA_SUPPORTS`, `ORA_SUPPORTED_BY`, `ORA_SUPPORTS_AS_PRIMARY`,
`ORA_RECIPROCAL`. Use this skill to add ONE relationship between two organizations that the person owns and names.

Routes (both VERIFIED to exist): FSM CSV (task export: one file `ORA_MNT_ORG_RELATIONSHIPS.csv` with columns
`RelationshipTypeCode, MaintenanceOrganizationCode, RelatedOrganizationCode`, 0 rows on the tested environment) and
REST `maintenanceOrganizationRelationships` (actions get, create, upsert; item get, update, delete; count 0).

## Why not tested (the reason; what would make it safe)
- A relationship changes how two EXISTING organizations behave (which organization maintains whose assets, and, when
  the asset system option "consider organization relationships" is on, how work orders are created). On a shared
  environment every organization belongs to someone else's tests.
- The safe way, two NEW test organizations of our own, was tried on 2026-12-02 by REST `inventoryOrganizations` POST
  and refused 5 times with written causes (nothing created; GET of the `<PREFIX>` codes count 0 after each):
  1. `ManagementBusinessUnitName ... cannot be set` (names are read only; ids are needed);
  2. ids read live from a maintenance organization: `The value of the attribute Legal Entity isn't valid`
     (the legal entity check follows the signed-in user's data access);
  3. ids from another organization: `You must provide a value for the Item Grouping Behavior attribute`;
  4. with `ItemGroupingCode`: `The value of the attribute Item Definition Organization isn't valid`;
  5. with `ItemDefinitionOrganizationId` and `IntegratedSystemType` of the working organization: same refusal.
- What would make it safe: two test inventory organizations made for this purpose (one maintenance-enabled, one not),
  created on the Manage Inventory Organizations page by a person with the right legal entity access, or the owner's
  written OK to link two named existing test organizations. Then run Steps 1 to 4.

## Placeholders
`<FSCR>` FSCR copy with a filled `core/auth/fusionEnv.properties`; `<GF_SCRIPTS>` = `gaps-filled/maintenance/scripts`;
`<RUN>` new run folder outside any git repo; `<MORG>` the maintenance-enabled organization code; `<RORG>` the related
organization code; `<TYPE>` one of the 4 type codes. Sign-in as in the other Maintenance gap skills (FSCR
`fusion_login.py --token-cache auto`; never print tokens, server addresses or user names).

## Prerequisites
1. Both organizations exist and you may change them (VERIFIED read):
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" inventoryOrganizations "q=OrganizationCode='<MORG>'" --fields OrganizationCode,MaintenanceEnabledFlag,Status
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" inventoryOrganizations "q=OrganizationCode='<RORG>'" --fields OrganizationCode,MaintenanceEnabledFlag,Status
```
`<MORG>` must have `MaintenanceEnabledFlag` True. For `ORA_SUPPORTS` / `ORA_SUPPORTS_AS_PRIMARY` the related one is
NOT maintenance-enabled; for `ORA_RECIPROCAL` both are (lookup descriptions, VERIFIED).
2. Read the type codes live:
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" "standardLookups/ORA_CSE_ORG_RELATION_TYPE/child/lookupCodes" --fields LookupCode,Meaning,EnabledFlag
```
3. Check the pair is not linked yet:
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" maintenanceOrganizationRelationships "q=MaintenanceOrganizationCode='<MORG>'" limit=200 \
  --fields MaintenanceOrganizationCode,RelationshipTypeCode,RelatedOrganizationCode
```

## Step 1: Export (before)
FSCR `shared/setup-export/task-level-export/scripts/export_setup_task_csv.py --task-code
ORA_MAINTENANCE_ORGANIZATION_RELATIONSHIPSIONSHIPS --data --output-dir "<RUN>/export_before" --token-cache auto
--no-open-browser` (VERIFIED: one ZIP, `ORA_MNT_ORG_RELATIONSHIPS.csv`).

## Step 2: Build the row (GUESS)
`<RUN>/rows.json`:
```json
{"ORA_MNT_ORG_RELATIONSHIPS.csv": [{"RelationshipTypeCode": "<TYPE>", "MaintenanceOrganizationCode": "<MORG>", "RelatedOrganizationCode": "<RORG>"}]}
```
`build_fsm_package.py` requires a `<PREFIX>` value in each row, so this row only builds when an organization code
carries your prefix (that is, with your own test organizations). Command as in the other Maintenance skills:
`python3 "<GF_SCRIPTS>/build_fsm_package.py" --export "<RUN>/export_before/"*.zip --rows "<RUN>/rows.json" --prefix <PREFIX> --out "<RUN>/load.zip"`.
REST alternative (GUESS): POST `maintenanceOrganizationRelationships` with `MaintenanceOrganizationCode`,
`RelationshipTypeCode`, `RelatedOrganizationCode` (the describe marks the ids mandatory; codes may be enough).

## Step 3: Import (GUESS)
FSCR `shared/setup-import/task-level-import/scripts/import_setup_task_csv.py --task-code
ORA_MAINTENANCE_ORGANIZATION_RELATIONSHIPSIONSHIPS --zip-file "<RUN>/load.zip" --output-dir "<RUN>/import"
--token-cache auto --no-open-browser`; keep the ProcessId; check with `check_import_log.py`.

## Step 4: Read back
Second export + `compare_fsm_exports.py` (only your row added), and the Prerequisite 3 REST read: the new pair listed.

## Rules and limits
- Never link organizations that you do not own; never update or delete an existing relationship.
- A relationship does not create organizations; making test organizations is outside this task.
- Never print or save sign-in values, tokens, server addresses or user names.
