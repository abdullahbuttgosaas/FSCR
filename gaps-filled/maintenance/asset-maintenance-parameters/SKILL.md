# Asset Maintenance Parameters (ORA_ASSET_MAINTENANCE_PARAMETERS): read or set the asset system options

Added by GoSaaS, not part of official FSCR. Gap fill, Maintenance module, 2026-12-02. Version 1.0.0.
Status: WRITTEN, NOT LOAD-TESTED (unsafe to test, see below). Read steps VERIFIED; the create/update step is GUESS.

## What it is and when to use
Asset maintenance parameters are the environment-wide maintenance options: default master organization for asset
maintenance, customer asset validation organization, whether organization relationships are considered when work
orders are created, resource assignment and qualification enforcement, online forecast and work order generation,
production scheduling defaults, forecast security. FSCR's guidance for the sister task
`ORA_MANAGE_ASSET_MAINTENANCE_PARAMS` names the REST business object `assetSystemOptions` (VERIFIED in FSCR); the
task has no FSM CSV (catalog flag N; FSCR's export refuses it, VERIFIED 2026-12-02).

## Why not tested (unsafe)
- `assetSystemOptions` is ONE row for the whole environment (no organization key; describe VERIFIED). On the tested
  environment the GET returns `count 0`: the row does not exist yet (or is not visible to the test user).
- A create would set the maintenance options for everybody; the resource allows get, create, upsert and update but
  no delete (describe VERIFIED), so the earlier state (no row) cannot be put back. Test-and-restore is impossible.
- Safe way: none (no `<PREFIX>` record is possible: one row per environment).
- What would make it safe: an environment where Maintenance is ours, or the environment owner's written OK with the
  exact values to set.

## Placeholders and sign-in
`<FSCR>`, `<GF_SCRIPTS>` (= `gaps-filled/maintenance/scripts`), `<RUN>` as in the other Maintenance gap skills. Sign in
with FSCR `fusion_login.py --token-cache auto`; never print tokens, server addresses or user names.

## Step 1: Read (VERIFIED)
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" assetSystemOptions --fields SystemOptionId,MxDefaultMasterOrg,CustomerAssetValidationOrg,ConsiderOrganizationRelationshipsFlag,EnforceResourceAssignmentsFlag,EnforceResourceQualificationsFlag,AllowMxForecastGenerationOnlineFlag,AllowMxWoCreationOnlineFlag,MaintenanceForecastsSecurityOptionCode
```
`count 0` = no options row yet; `count 1` = the row (note every value before any change).

## Step 2: Set (GUESS; only with the owner's written OK)
- If `count 1`: PATCH `assetSystemOptions/<SystemOptionId>` with only the fields to change, after saving the Step 1
  output as the old values (test-and-restore is possible only in this case: PATCH the old values back at once and
  prove with Step 1 that they match).
- If `count 0`: POST `assetSystemOptions` with the agreed values (cannot be undone).
Use `python3 -B "<GF_SCRIPTS>/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/assetSystemOptions" --method POST|PATCH --body-file "<RUN>/body.json" --output "<RUN>/answer.json" --token-cache auto --no-open-browser`.
Fields marked read only in Oracle's describe (IoT URLs, master organization ids) cannot be set this way (GUESS).

## Step 3: Read back
Step 1 again; the changed fields show the new values, all others the old ones.

## Rules and limits
- Never change these options on a shared environment without the owner's written OK.
- Never print or save sign-in values, tokens, server addresses or user names.
