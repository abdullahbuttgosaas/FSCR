# Sourcing batch 05 result (sitting 3, 2026-11-28)

Module: Sourcing and Supplier Management. Filled by AB with Claude. Prefix `GAPFILL_AB_S5_`. Work folder outside the repo (`gw\src\s3`). Batch of 4, not 5: grouped by route (approval rules by REST; supplier FBDI pair); the 2 messages tasks share another route and form batch 06.

## Time log
| Step | Start | Finish | Minutes |
|---|---|---|---:|
| Sign-in (waiting) | 02:32 | 02:33 | 1 |
| Read-only exports of the 6 open tasks (all flag N) (waiting) | 02:34 | 02:35 | 1 |
| Approval tasks: read tasks, participants, attributes; 2 own rules; 2 skills | 02:35 | 02:37 | 3 |
| Fresh F x2 (approvals, in parallel) | 02:37 | 02:38 | 2 |
| Supplier FBDI: control file, helper, 3 upload tries + 2 probes, safety probe, bulk own test UP1 | 02:40 | 02:47 | 7 |
| Supplier helper clean-up, own test LD2, 2 skills | 02:47 | 02:51 | 4 |
| Fresh F, R, R2 x2 (suppliers, in parallel; wording fixed twice) | 02:51 | 02:57 | 6 |

## Tasks
| Task | Status | Working min | Waiting min | Test records (ids) |
|---|---|---:|---:|---|
| Manage Supplier Negotiation Approvals | tested | 6 | 2 | rules `NA1` (own, Header approval serial), `NA2F` (fresh, Preapproval serial); disabled, pending, never deployed |
| Manage Supplier Negotiation Award Approvals | tested | 6 | 2 | rules `AA1` (own, Award header approval serial), `AA2F` (fresh, Award header approval serial2); disabled, pending |
| Upload Supplier Import File | tested | 10 | 4 | suppliers `SUP1` 12333 (load 4493833, import 4493836), `SUP3F` 12335 (4493859), `SUP5R` 12338 (4493877), `SUP7R` 12340 (4493898) |
| Load Supplier Interface through Scheduled Process | tested | 10 | 4 | suppliers `SUP2` 12334 (load 4493847), `SUP4F` 12336 (4493858), `SUP6R` 12337 (4493876), `SUP8R` 12339 (4493897) |

All names start with `GAPFILL_AB_S5_`. ESS request ids are the keys to the job logs (no FSM ProcessId: no FSM import).

## Problems and findings
1. **Negotiation approvals** use the same approval engine as Procurement: tasks `Negotiation Approvals` and `Negotiation Award Approvals` are upgraded from BPM (`IsRulesUpgradedFlag True`), so the Procurement helper `approval_rule.py` worked unchanged. Each task's pending flag went False -> True (pending change, never deployed or discarded; REST has no delete).
2. **Supplier import (FBDI) by REST works through `importBulkData`**: account `prc$/supplier$/import$`, `InterfaceDetails=24`, job `/oracle/apps/ess/prc/poz/supplierImport,ImportSuppliers`, parameters `NEW,N,<batch id>`. Column order taken from Oracle's control file `PozSuppliersInt.ctl` (156 columns, BATCH_ID = 149).
3. **`uploadFileToUcm` refused** for the test user: HTTP 400 with an empty answer, 3 tries (content type, DocumentId) plus 2 probes (`.txt` to the payables and supplier accounts), nothing created; `importBulkData` and `submitESSJobRequest` work with the same sign-in.
4. **Safety**: Import Suppliers with an empty batch id would import every NEW row in the shared interface table. Probe on an empty own batch (request 4493830): `Total record count : 0`. Every load uses its own batch id.
5. **Upload proof**: the prefix finder finds no file after the load (stamped processed); the job returns the CSV it took, byte-identical to the sent one (`UPLOAD CHECK`).
6. Fresh rounds: F found PAUSED state, poll limit and child log not named (fixed: `status --wait`, v1.0.1); R found the child id sentence wrong (fixed, v1.0.2); R2 found no wrong sentence. Suggestions not applied are in each CHANGELOG.

## What is left
Nothing in this batch. Batch 06 (messages) follows.
