task_code: JA_CN_MANAGE_GOLDEN_TAX_TRANSFER_RULES
task_name: Manage Golden Tax Transfer Rules for China
module: Receivables
status: failed
filled_by: AB (Claude)
date: 2026-12-07
minutes_to_write: 4
minutes_to_test: 3
waiting_minutes: 6
fresh_claude_pass: n/a (no package possible)
route: FSM CSV task export/import (export fails); no REST
depends_on: China Golden Tax localization set up
test_records: none (nothing loaded)
notes: Catalog CSV flag Y, but both read-only exports (2026-12-07, two tries) end COMPLETED_ERRORS and hold only the metadata file: no CSV for any object (JA_CN_GT_TRANSFER_RULE, ORA_JA_CN_GT_TRANSFER_RULE_LINE, ORA_JA_CN_GT_TRANSFER_RULE_LINE_TXN_TYPE), so no import package can be built (no column list). REST: goldenTaxSystemOptions, goldenTaxTransferRules, chinaGoldenTaxSystemOptions, chinaGoldenTaxTransferRules, goldenTaxRules all HTTP 404. Likely cause (GUESS): China Golden Tax (localization) not set up in this environment. Next step: enable the China localization feature, export again; when CSVs come, build one PREFIX row.
