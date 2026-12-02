# Upload Asset Data (ORA_MNT_UPLOAD_ASSET_DATA): create several new assets from a file by REST

Added by GoSaaS, not part of official FSCR. Gap fill, Maintenance module, 2026-12-02. Version 1.0.0.

## What it is and when to use
Upload Asset Data loads a set of asset records from a file. This skill takes a small CSV of NEW item-less test assets and creates each one by REST with the helper `asset_upload.py` (GET first, POST once, GET again); it never updates an existing asset. The assets are not maintainable and allow no work orders, so nothing uses them.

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
| `<A1>`, `<A2>` | your new asset numbers: `<PREFIX>` plus a short upper-case suffix |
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

## Step 1: Write the file
Write `<RUN>/assets.csv` (UTF-8, header required, one asset per line; two lines are enough for a test):
```
AssetNumber,Description,OperatingOrganizationCode,UOMCode
<A1>,<A1> test asset,<ORG>,<UOM>
<A2>,<A2> test asset,<ORG>,<UOM>
```
Optional dry run (no Oracle change; it still GETs each number):
```bash
python3 "<GF_SCRIPTS>/asset_upload.py" "<FSCR>" "<RUN>/assets.csv" --prefix <PREFIX> --run "<RUN>/upload" --dry-run
```
Each row must print `would POST (dry run)`; a row that prints `exists already, SKIPPED` needs another number.

## Step 2: Upload
The person must have approved creating these test assets on this environment.
```bash
python3 "<GF_SCRIPTS>/asset_upload.py" "<FSCR>" "<RUN>/assets.csv" --prefix <PREFIX> --run "<RUN>/upload"
```
Expected (VERIFIED): one line per row `row <n>: <number>: CREATED, read back count 1`, then `RESULT: PASS`. A refused row
prints `POST refused: HTTP 400: <reason>` and creates nothing. The helper stops a row whose number does not start with
`<PREFIX>`. If the connection drops, do not run it again at once: wait 2 minutes; a re-run skips rows that now exist.

## Step 3: Read back
```bash
python3 "<GF_SCRIPTS>/rest_read.py" "<FSCR>" installedBaseAssets "q=AssetNumber='<A1>'" \
  --fields AssetNumber,OperatingOrganizationCode,ItemId,MaintainableFlag,Quantity,UOMCode
```
and the same for `<A2>`: each `count 1` with your `<ORG>`, `ItemId` 0, `MaintainableFlag` False (VERIFIED).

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
- The helper sends the body shown in the gap skill `import-assets` Step 2 (same folder).

## Worked example (VERIFIED)
Own test: `GAPFILL_AB_M1_AS2` and `GAPFILL_AB_M1_AS3` in a pure maintenance organization, unit Each: both CREATED and
read back count 1, RESULT: PASS.
