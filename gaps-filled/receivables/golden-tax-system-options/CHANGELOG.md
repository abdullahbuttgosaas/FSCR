# CHANGELOG: Manage Golden Tax System Options for China (GoSaaS gap fill)

## 1.0.0 (2026-12-07, AB, batch 15) - failed (export gives no CSV)
- Catalog CSV flag Y, but both read-only exports (2026-12-07, two tries) end COMPLETED_ERRORS and hold only the metadata file: no CSV for any object (JA_CN_MISC_OPTION, JA_CN_VAT_OPTION, ORA_JA_CN_VAT_LIMIT, ORA_JA_CN_VAT_TYPE), so no import package can be built (no column list). REST: goldenTaxSystemOptions, goldenTaxTransferRules, chinaGoldenTaxSystemOptions, chinaGoldenTaxTransferRules, goldenTaxRules all HTTP 404. Likely cause (GUESS): China Golden Tax (localization) not set up in this environment. Next step: enable the China localization feature, export again; when CSVs come, build one PREFIX row.
