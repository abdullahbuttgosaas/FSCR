# Import Assets (ORA_MNT_IMPORT_ASSETS): create a new asset by REST

Added by GoSaaS, not part of official FSCR. Gap fill, Maintenance module, 2026-12-02. Version 1.0.1.

## What it is and when to use
Assets are the equipment and facilities that Maintenance tracks and maintains. Import Assets brings asset records into Oracle. This skill creates ONE new item-less test asset by REST in a maintenance organization; it is not maintainable and allows no work orders, so nothing uses it. For several assets from a file, see the gap skill `upload-asset-data` in the same folder (Upload Asset Data).

Route: REST `installedBaseAssets` (GET, POST) through FSCR's own REST client. VERIFIED. The setup task has no FSM CSV
(catalog `CSVExportImportSupportedFlag` N; FSCR's export refuses it, VERIFIED). Oracle's file-based (FBDI) asset
import is not used here: its job name and template were not found in Oracle's public pages or in FSCR (2026-12-02).

## Placeholders
| Placeholder | Meaning |
|---|---|
| `<FSCR>` | the FSCR copy whose `core/auth/fusionEnv.properties` is filled in |
| `<GF_SCRIPTS>` | the folder `gaps-filled/maintenance/scripts` (absolute path) |
| `<RUN>` | a new, empty run folder OUTSIDE any git repository |
| `<PREFIX>` | your test prefix, for example `GAPFILL_AB_` |
| `<NAME>` | the new asset number: `<PREFIX>` plus a short upper-case suffix |
| `<ORG>` | a maintenance-enabled organization code, read live (Prerequisite 1) |
| `<UOM>` | the unit of measure code for "Each", read live (Prerequisite 2) |

Use absolute paths. On Windows set `PYTHONUTF8=1` first and write `python` for `python3`.

## Sign-in
FSCR's own sign-in (the person signs in in the browser; never type or print user names, passwords, tokens or server
addresses): `cd "<FSCR>"` then `python3 core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto`.
If you were told a sign-in is already cached, skip it: `rest_read.py`, `rest_call.py` and `asset_upload.py` use the
cached sign-in themselves (`--token-cache auto --no-open-browser`). A sign-in lasts about an hour; on HTTP 401/403 or a
hang, sign in again or stop and report "SIGN-IN NEEDED".

## Prerequisites
1. A maintenance-enabled organization:
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" inventoryOrganizations "q=MaintenanceEnabledFlag=true" limit=200 \
  --fields OrganizationCode,OrganizationName,ManufacturingPlantFlag,Status
```
Use one with `Status` Active; if the person did not name one, take the first one with `ManufacturingPlantFlag` False.
That code is `<ORG>` (VERIFIED).
2. The unit of measure "Each":
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" unitsOfMeasure "q=UOM='Each'" --fields UOMCode,UOM
```
The `UOMCode` printed is `<UOM>` (VERIFIED: `count 1`; the code's spelling differs between environments, so always read it).

## Step 1: Check the asset number is free
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" installedBaseAssets "q=AssetNumber='<NAME>'" --fields AssetNumber
```
Must print `count 0`. If not, pick another `<NAME>`.

## Step 2: Write the body
Write `<RUN>/body.json` (VERIFIED as the minimum Oracle accepts for an item-less asset):
```json
{"AssetNumber": "<NAME>", "Description": "<NAME> test asset", "ItemRequiredFlag": false, "ItemId": 0,
 "OperatingOrganizationCode": "<ORG>", "MaintainableFlag": false, "NewWoAllowedFlag": false,
 "CurrentLocationContextCode": "ORA_UNKNOWN", "Quantity": 1, "UOMCode": "<UOM>"}
```

## Step 3: Create (POST once)
The person must have approved creating this test asset on this environment.
```bash
cd "<FSCR>"
python3 -B "<GF_SCRIPTS>/rest_call.py" "<FSCR>" "/fscmRestApi/resources/11.13.18.05/installedBaseAssets" \
  --method POST --body-file "<RUN>/body.json" --output "<RUN>/post.json" --token-cache auto --no-open-browser --timeout 180
```
Success (VERIFIED): two lines, `HTTP 201` and then `Wrote <file> (<n> bytes)`. A refusal prints `HTTP 400: <Oracle's reason>` and creates
nothing (see Rules). Do not paste the file path into a report.

## Step 4: Read back
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" installedBaseAssets "q=AssetNumber='<NAME>'" \
  --fields AssetNumber,Description,ItemId,ItemRequiredFlag,OperatingOrganizationCode,MaintainableFlag,Quantity,UOMCode
```
Expected (VERIFIED): `count 1`, your `<ORG>`, `ItemId` 0, `ItemRequiredFlag` False, `MaintainableFlag` False, `Quantity` 1.

## Rules and limits
- New assets only: `<PREFIX>` asset numbers, checked with a GET first; a POST is sent once and never repeated after a
  dropped connection (wait 2 minutes, then GET). The REST resource has no delete; never update an existing asset.
- The test asset is item-less (`ItemRequiredFlag` false, `ItemId` 0), not maintainable and allows no work orders, so no
  maintenance program, work order or contract can use it.
- Oracle's refusals seen while finding the minimum body (VERIFIED, each created nothing): no `ItemId` -> "You must
  provide a value for the ItemId attribute"; no location -> "...CurrentLocationContext attribute"; no `Quantity` ->
  "...Quantity attribute"; `ItemId` 0 without `ItemRequiredFlag` false -> "The value of the attribute
  AssetTrackingCode isn't valid".
- `installedBaseAssets` takes no `q=OrganizationCode=...` filter (HTTP 400); filter by `AssetNumber`.
- Never print or save sign-in values, tokens, server addresses or user names.

## Worked example (VERIFIED)
Own test `GAPFILL_AB_M1_AS1` in a pure maintenance organization, unit Each: tries 1 to 5 refused (the reasons in Rules,
nothing created, GET count 0 after each); try 6 with the Step 2 body created it; REST count 1.
