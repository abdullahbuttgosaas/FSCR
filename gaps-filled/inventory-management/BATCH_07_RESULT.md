# Batch 07 result: Inventory Management (sitting 4)

## Time log (UTC, 2026-12-01)
| Time | Step |
|---|---|
| 19:57–19:59 | Read-only exports (account aliases feature task, shipping zones; three reused from batch 06) — waiting |
| 19:59–20:05 | Own tests with diagnoses: aliases (value-set limit found through the alias key flexfield export), document sequences (ModuleId), zones (3 required columns, one per try); export after each refused try |
| 20:05–20:09 | Account Aliases feature task (other chart refused; organization with a valid account OK); after-exports and compares |
| 20:09–20:11 | 5 SKILL.md written |
| 20:11–20:14 | Fresh tests F (4 in parallel) |
| 20:14–20:22 | Wording fixes, retests R / R2, inspect helper count line, Account Aliases fresh test |
| 20:22–20:27 | STATUS, CHANGELOG, evidence, tracker, reports |

## Tasks
| Task | Status | Working min | Waiting min | Own test (ProcessId) | Fresh tests (ProcessId) |
|---|---|---|---|---|---|
| INV_MANAGE_ACCOUNT_ALIASES | tested | 19 | 9 | alias A, Description FSCRT_HF_GF_AA1 (100004743533974; try 1 100004743533931 refused) | F alias C / AA1F (100004744492398), R alias B / AA1R (100004743535913) |
| ORA_ACCOUNT_ALIASES | tested | 13 | 8 | alias B, Description FSCRT_HF_GF_AA2 (100004744494008; try 1 100004743536509 refused) | F alias C / AA2F (100004743535947) |
| WSH_MANAGE_SHIPPING_DOCUMENT_SEQUENCE | tested | 17 | 9 | FSCRT_HF_GF_SDS1 (100004744491854; try 1 100004743535561 refused) | F SDS1F (100004744492385), R SDS1R (100004743536728), R2 SDS1R2 (100004744492448) |
| ORA_WSH_MANAGE_SHIPPING_LEGAL_ENTITY_DOCUMENT_SEQUENCES | tested | 14 | 9 | FSCRT_HF_GF_LDS1 (100004743536477; try 1 100004743536431 refused) | F LDS1F (100004743536588), R LDS1R (100004743535897) |
| WSH_MANAGE_SHIPPING_ZONES | tested | 20 | 11 | type FSCRT_HF_GF_ZT1 + zone FSCRT_HF_GF_ZN1 (100004744493024; tries 100004744492336, 100004743533993, 100004744493008) | F ZN1F (100004744494040), R ZN1R (100004744493236) |

All own and fresh records were read back by Claude with a before/after export compare (only prefix rows added, existing changed 0). Every refused try was followed by an export proving what was (not) created before the next try.

## Problems and findings
- Account aliases: the alias name is a key flexfield value; the value set of the enabled structure instance (found by a read-only export of INV_MANAGE_INVENTORY_ACCOUNT_ALIAS_KEY_FLEXFIELD) has a 10-character maximum and three values. A FSCRT_HF_GF_ alias name is impossible, so the skills reuse an existing value not yet used in the organization and carry the prefix in Description. **Note:** the free (organization, value) pairs in the two usable test organizations are now used up; later testers need another organization (or a decision to add values to that value set).
- The account must be on the organization's own chart of accounts (an organization on another chart refused it).
- Shipping document sequences (both tasks) need ModuleId; it is read live from lookup ORA_WSH_ASN_STATUS (same module). Sequences are created WITHOUT assignment, so no document numbering changes.
- Shipping zones: CreatedByModule HZ_GEO_HIERARCHY, EndDate 4712/12/31 and MultipleParentFlag N are required; the package creates the zone type and the zone together.
- `inspect_export.py --grep` now ends with one total line `matching rows for '<text>': N`.

## What is left
38 tasks open (33 route only, 5 neither). See MODULE_RESULT.md.
