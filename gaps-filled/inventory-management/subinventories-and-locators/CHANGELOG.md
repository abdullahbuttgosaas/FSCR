# CHANGELOG: Manage Subinventories and Locators (GoSaaS gap fill)

Batch 11, sitting 6, AB. Own test: GFAB1 + GFAB2 in GAPFILL_AB_IN6_O1 (100004743578466); GFAB5 in O2 for testers. Fresh tests: F v1.0.0 PASS (100004744559003); R v1.0.1 PASS (100004744559063); R2 v1.0.2 PASS (100004744560453); R3 v1.0.3 PASS (100004744561519); EL-R2 v1.0.3 PASS (100004744557410); EL-R3 v1.0.4 PASS (100004744560968); EL-R4 v1.0.5 PASS (100004743591117); EL-R5 v1.0.6 PASS (100004744557636).

## 1.0.6 (2026-12-06)
- Organization create block starts with `mkdir -p "<RUN>"` (a tester sent here with a new `<RUN>/org` folder found it missing); ProcessId line and dropped-connection / never-started lines for the organization import; Prerequisite 2 also reads `LocatorControl`.
## 1.0.5
- ZIP check after the organization export; run the organization check again after creating it.
## 1.0.4
- plant_row.py leaves out the template's expired-lot quarantine columns; rename `import` before a second try; `Submitted By` note.
## 1.0.3
- ZIP count in Step 1, object count lines, rows.json writing hint, privacy note on script output.
## 1.0.2
- Step 4 export in full, last log lines, matching count is twice the subinventories, added list shows the organization code.
## 1.0.1
- Reused organization note, same-folder retry, locator file listed, builder spacing.
## 1.0.0
- First version: own organization (plant_row.py) + subinventories GFAB<n> with the prefix in the description.
