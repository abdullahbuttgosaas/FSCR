# Batch 03: Inventory Management gap fill (sitting 2)

| Start | Finish | Working minutes | Waiting minutes |
|---|---|---:|---:|
| 28/11/2026 01:23 | 28/11/2026 01:35 | 67 (sum over 5 tasks) | 39 (sum over 5 tasks; tasks ran in parallel) |

Sign-in: 28/11/2026 01:22 in Chrome, after the tester completed Oracle's e-mail passcode step (waiting time).

| Task | Status | Working min | Waiting min | Own test record (ProcessId) | Fresh tests (ProcessId) |
|---|---|---:|---:|---|---|
| WSH_MANAGE_SHIP_CONFIRM_RULES | tested | 12 | 7 | FSCRT_HF_GF_SCR1 (100004743468045) | SCR1F 100004744444031 |
| WSH_MANAGE_SHIPPING_EXCEPTIONS | tested | 12 | 7 | FSCRT_HF_GF_EXC1 (100004744442387) | EXC1F 100004744442477 |
| ORA_MANAGE_REGULATORY_AUTHORITY_FOR_PRODUCT_RECALL | tested | 19 | 11 | FSCRT_HF_GF_RA1 (try 1 100004743467199 failed; try 2 100004743467217) | RA1F 100004744443346, RA1R 100004744442540 |
| WSH_MANAGE_SHIPPING_LOOKUPS | tested | 12 | 7 | FSCRT_HF_GF_WLK1 + code WC1 (100004744443268) | WLK1F 100004743468082 |
| ORA_RCV_MANAGE_RECEIVING_VALUE_SETS | tested | 12 | 7 | FSCRT_HF_GF_RVS1 + value RV1 (100004744441994) | RVS1F 100004743468099 |

Every record was read back by an after-export compared with the before-export (only FSCRT_HF_GF_ rows added,
existing changed 0) and by REST where a resource exists (shipConfirmRules, recallRegulatoryAuthorities,
standardLookups, valueSets).

## Problems and findings
- Regulatory authority: BusinessUnitShortCode is required and takes the business unit NAME (empty gives
  "BusinessUnitId isn't valid"). Phone takes digits only (SCH_PHONE_NUM_ERROR for "555-0100", seen in the fresh
  test). The skill was fixed and re-tested (R).
- Lookups and value sets: the ModuleId lesson from batch 02 worked first time; the Receiving module has its own
  ModuleId, read by REST.
- Ship confirm rules and shipping exceptions loaded first time from values copied from working records.

## What is left
58 of 73 missing tasks. Next easiest: SCM common lookups, Carriers lookups, shipping value sets, min-max
policy profiles and classification groups, transportation schedules.
