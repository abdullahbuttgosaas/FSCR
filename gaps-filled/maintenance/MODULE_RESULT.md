# Maintenance: module result

## Sitting 1 (AB, 2026-12-02, Linux laptop)

Prefix `GAPFILL_AB_M1_`. 15 gaps judged in 3 batches of 5. AB said "stop after first batch" while the last re-test was running (all three batches had already run); that re-test was stopped, then AB asked to complete everything, so the flexfields re-tests were run to the end (v1.0.2 passed).

| Status | Count | Tasks |
|---|---|---|
| tested | 11 | failure sets, asset group rules, work areas, resources, lookups, work centers, resource instances, value sets, descriptive flexfields, import assets, upload asset data |
| written (unsafe to test) | 2 | maintenance organization relationships, asset maintenance parameters |
| failed | 0 | |
| screen-only | 2 | download asset import template, load interface file for asset import |
| left (open) | 0 | |

### Minutes per task (working write+own test / fresh tests / waiting; batch shares)

| Task | Write | Test | Wait |
|---|---|---|---|
| ORA_MNT_MANAGE_FAILURE_SETS | 4 | 5 | 3 |
| ORA_CSE_MANAGE_ASSET_GROUP_RULES | 4 | 5 | 3 |
| ORA_MNT_MANAGE_MAINTENANCE_WORK_AREAS | 4 | 5 | 3 |
| ORA_MNT_MANAGE_MAINTENANCE_RESOURCES | 4 | 5 | 3 |
| ORA_MNT_MANAGE_MAINTENANCE_LOOKUPS | 4 | 5 | 3 |
| ORA_MNT_MANAGE_MAINTENANCE_WORK_CENTERS | 4 | 6 | 3 |
| ORA_MNT_MAINT_RES_INSTANCES | 4 | 6 | 3 |
| ORA_MNT_MANAGE_MAINTENANCE_VALUE_SETS | 4 | 6 | 4 |
| ORA_MNT_MANAGE_MAINTENANCE_DESCRIPTIVE_FLEXFIELDS | 8 | 16 | 4 |
| ORA_MAINTENANCE_ORGANIZATION_RELATIONSHIPSIONSHIPS | 10 | 0 | 4 |
| ORA_ASSET_MAINTENANCE_PARAMETERS | 5 | 0 | 2 |
| ORA_MNT_IMPORT_ASSETS | 8 | 2 | 2 |
| ORA_MNT_UPLOAD_ASSET_DATA | 5 | 2 | 2 |
| ORA_MNT_DOWNLOAD_ASSET_IMPORT_TEMPLATE | 3 | 0 | 3 |
| ORA_MNT_LOAD_INTERFACE_ASSET_IMPORT | 3 | 0 | 3 |
| Total | 74 | 63 | 45 |

Sign-in (twice) is not counted.

### What is left for the next sitting (or the module owner)

Nothing is open. Only these need a decision from AB or the environment owner:
1. **Organization relationships (written)**: safe only with two test inventory organizations made on the Manage Inventory Organizations page by someone with legal entity access (REST create was refused 5 times), or the owner's written OK to link two named test organizations.
2. **Asset maintenance parameters (written)**: one environment-wide row with no delete; needs an environment we own or the owner's OK with the values.
3. **Asset FBDI (screen-only)**: if someone gets the asset import job name, template and interface details number, re-judge Download Template and Load Interface File with the `importBulkData` pattern (gaps-filled/sourcing-supplier-mgmt/load-supplier-interface).

### Lessons learned

- Maintenance setup objects (work areas, centers, resources, instances, failure sets, group rules) load with the minimum rows the export shows (code, organization, name, one US translation); no who-columns fix needed.
- Read the maintenance organization live (`inventoryOrganizations q=MaintenanceEnabledFlag=true`); `--grep <ORG>` also matches longer codes.
- Lookups task: only `ORA_MNT_WO_SUB_TYPE` (level U) takes codes; the export is empty until a first code exists.
- Flexfields: no MNT flexfield is visible; the task import accepts disabled contexts on `CSE_*` flexfields, columns `ATTRIBUTE_CHARn`; read segments with `expand=contexts.segments`.
- After a dropped import connection, fetch the log by ProcessId: `get_setup_task_csv_import_result.py --output <file>` (a file, not a folder).
- Item-less asset by REST needs `ItemRequiredFlag` false, `ItemId` 0, `Quantity` 1, UOM Each, location `ORA_UNKNOWN`.
- Creating inventory organizations by REST is blocked by the legal entity data-access check and item definition organization rules.

### Test records created (all new, prefix GAPFILL_AB_M1_)

Failure sets FS1, FS2F, FS3R, FS4R; asset group rules AG1, AG2F, AG3R, AG4R; work areas WA1, WA2F, WA3R, WA4R, WAX2F, WAP3R; resources RS1, RS2F, RS3R, RS4R, RS4F, RSP3R; disabled lookup codes LK1, LK2F, LK3R, LK4R on ORA_MNT_WO_SUB_TYPE; work centers WC1, WC2F, WC3R; equipment instances EQ1, EQ2F, EQ3R; value sets VS1, VS2F, VS3R, VS5F, VS6R, VS7R, VS8R; disabled flexfield contexts CTX1, CTX2F, CTX3R, CTX4R, CTX5R on CSE_FAILURE_EVENTS; item-less assets AS1, AS2, AS3, AS4F, AS5F, AS6F, AS7R. ProcessIds are on each card and in BATCH_01..03_RESULT.md. No organization was created (all tries refused).

### Cumulative (all sittings)

| Sitting | Tested | Written (unsafe) | Failed | Screen-only | Open |
|---|---|---|---|---|---|
| 1 (2026-12-02) | 11 | 2 | 0 | 2 | 0 |
| Total | 11 | 2 | 0 | 2 | 0 |
