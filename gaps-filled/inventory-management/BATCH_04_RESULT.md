# Batch 04: Inventory Management gap fill (sitting 3)

| Start | Finish | Working minutes | Waiting minutes |
|---|---|---:|---:|
| 01/12/2026 17:34 | 01/12/2026 17:46 | 62 (sum over 5 tasks) | 35 (sum over 5 tasks; tasks ran in parallel) |

Sign-in: 01/12/2026 17:33 in Chrome (waiting time).

| Task | Status | Working min | Waiting min | Own test record (ProcessId) | Fresh test (ProcessId) |
|---|---|---:|---:|---|---|
| ORA_RCS_MANAGE_SCM_COMMON_LOOKUPS | tested | 12 | 7 | FSCRT_HF_GF_SLK1 + code SC1 (100004743515700) | SLK1F 100004744471262 |
| ORA_RCS_MANAGE_SHIPPING_LOOKUPS | tested | 12 | 7 | FSCRT_HF_GF_CLK1 + code CC1 (100004743515717) | CLK1F 100004744471473 |
| ORA_WSH_MANAGE_SHIPPING_VALUE_SETS | tested | 12 | 7 | FSCRT_HF_GF_WVS1 + value WV1 (100004743516232) | WVS1F 100004743514568 |
| INV_MANAGE_INVENTORY_TRANSACTION_SOURCES_AND_TYPES | tested | 13 | 7 | FSCRT_HF_GF_TST1 (100004743513746) | TST1F 100004743517352 |
| ORA_MANAGE_MIN_MAX_PLANNING_POLICY_PROFILES | tested | 13 | 7 | FSCRT_HF_GF_MMP1 (100004743514361) | MMP1F 100004743516320 |

All five loaded on the first try. Every record was read back by an export compare (only FSCRT_HF_GF_ rows added,
existing changed 0) and by REST where a resource exists (standardLookups, valueSets, inventoryTransactionTypes).
No fresh tester reported a wrong sentence.

## Problems and findings
- Manage SCM Common Lookups and Manage Carriers Lookups export the same rows (each export showed both new types),
  so their fresh tests ran one after the other. The ModuleId for each is read from a seeded type of its module
  (ORA_RCS_COPY_ORG_STATUS, WSH_MODE_OF_TRANSPORT); shipping value sets from ORA_WSH_CHAR_L150.
- Transaction types: TransactionActionId is Oracle's predefined action code (1 = Issue from stores, shown by REST).
- Min-max policy profiles share one package with classification groups and assignments; only profile rows sent.

## What is left
53 of 73 missing tasks. Batch 05 starts now.
