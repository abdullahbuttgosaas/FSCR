# CHANGELOG: Manage Consumption Rules

## 2026-12-04 (sitting 5, batch 09)
- Read-only export: ORA_INV_CONSUMPTION_RULE.csv; 12 rules before.
- Own test rule for test item FSCRT_HF_GF_ITM1 (Subinventory Transfer): ProcessId 100004743574206, 0 failed objects; after-export 13 rules, only prefix rows added, existing changed 0.
- Skill written (VERIFIED parts from the live test).
- The rule is scoped to my own item (a rule without an item would apply to every item of the organization).
- Fresh test F (FSCRT_HF_GF_CR1F, ProcessId 100004743574298): PASS. Reported: organization choice; the subinventory command referred to another skill; the worked example used a subinventory that is already disabled. Fixed (inline command, storage type, disable-date note).
- Fresh test R (FSCRT_HF_GF_CR1R, ProcessId 100004744542519): PASS. Reported the shared order issue (export after the prerequisites). Fixed.
- Fresh test R2 (FSCRT_HF_GF_CR1R2, ProcessId 100004744543045): PASS, no wrong sentence reported.
- Tester suggestions not applied (not errors): move the Order note to the top of Prerequisites; recommend the prefix-item lookup before the general organization list.
