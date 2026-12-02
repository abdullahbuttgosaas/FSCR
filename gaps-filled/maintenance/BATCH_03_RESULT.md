# Maintenance, batch 03 result (AB, sitting 1, 2026-12-02)

The five tasks whose catalog CSV flag is N (no FSM CSV): asset maintenance parameters and the four asset import tasks.

## Time log

| Step | Start | Finish | Minutes |
|---|---|---|---|
| Export refusals (5 in parallel) and REST probes (asset import names, assetSystemOptions, installedBaseAssets describe) | 15:56 | 15:58 | 2 working, 2 waiting |
| Oracle docs lookup (web agent) for the asset FBDI job and template | 15:57 | 15:58 | 1 (not found) |
| Own asset test: 6 REST POST tries, compare with a working item-less asset | 15:58 | 16:01 | 3 |
| Helper asset_upload.py, own upload test (2 assets) | 16:05 | 16:07 | 2 |
| Skills (import-assets, upload-asset-data, asset-maintenance-parameters), fresh F tests | 16:07 | 16:12 | 5 |
| Wording fix import-assets v1.0.1, R re-test | 16:14 | 16:15 | 1 |
| Screen-only cards with proof | 16:13 | 16:14 | 1 |

## Table

| Task | Status | Records | Fresh test |
|---|---|---|---|
| ORA_ASSET_MAINTENANCE_PARAMETERS | written (unsafe to test) | none | n/a |
| ORA_MNT_IMPORT_ASSETS | tested | GAPFILL_AB_M1_AS1 (own, try 6), AS4F (F), AS7R (R) | F PASS (one wrong sentence: POST prints HTTP 201 too), R PASS |
| ORA_MNT_UPLOAD_ASSET_DATA | tested | GAPFILL_AB_M1_AS2, AS3 (own), AS5F, AS6F (F) | F PASS, no wrong sentence |
| ORA_MNT_DOWNLOAD_ASSET_IMPORT_TEMPLATE | screen-only | none | n/a |
| ORA_MNT_LOAD_INTERFACE_ASSET_IMPORT | screen-only | none | n/a |

REST creates have no ProcessId; the proof is GET count 0 before and count 1 after, per asset.

## Problems and findings

- Asset Maintenance Parameters = REST `assetSystemOptions` (FSCR names it for the sister task): ONE row for the whole environment, count 0 today, no delete. A create would set maintenance options for everybody and cannot be undone: written (unsafe to test).
- Item-less asset by REST: Oracle refused 5 times before the minimum body was found (ItemId, CurrentLocationContext, Quantity required; ItemId 0 needs ItemRequiredFlag false, else "AssetTrackingCode isn't valid"). Each refusal created nothing (GET count 0). Found by comparing with a working item-less asset.
- The asset FBDI (job name, template, interface details number) is not in the Oracle pages the web agent could reach, nor in FSCR. Without it, `erpintegrations importBulkData` cannot be used, so Download Asset Import Template and Load Interface File for Asset Import are screen-only (proof on their cards). Assets themselves are created by REST.
- `installedBaseAssets` refuses `q=OrganizationCode=...` (HTTP 400); filter by AssetNumber.

## What is left

Nothing in this batch: 2 tested, 1 written (unsafe), 2 screen-only.
