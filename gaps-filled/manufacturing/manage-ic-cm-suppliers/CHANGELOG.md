# Manage Intercompany and Contract Manufacturing Suppliers: changelog

- 2026-12-03 v1.0.0 (AB): own tests SUP1 PROSPECTIVE (HTTP 201) and SUP2 SPEND_AUTHORIZED (HTTP 201) with addresses A1, A2 (HTTP 201); site on SUP1 refused POZ-2130320; sites on SUP2 refused POZ-2130514 (business units GAPFILL_AB_B15_BU1, GoSaaS).
- 2026-12-03 fresh F GAPFILL_AB_MF1_SUP3F (12343): PASS. Wrong or unclear: Step 2 said 'run Step 4 first' though Step 4 needs SupplierId; Step 3 said the answer has SupplierAddressId but printed nothing; Step 4 lacked the export/cd lines; GFS path wording.
- 2026-12-03 v1.0.1: all four fixed. R GAPFILL_AB_MF1_SUP4R (12344): PASS, no wrong sentence.
- Suggestions not applied: timeout on every REST call; python in code blocks; a 'record what you made' line with SupplierNumber; which RUN files to keep; quoting of a known supplier name with special characters; encoding utf-8 in the Step 1 and 4 json reads.
