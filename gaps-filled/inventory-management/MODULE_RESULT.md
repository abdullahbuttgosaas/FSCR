# Gap fill: Inventory Management (testers HF, prefix FSCRT_HF_GF_, and AB, prefix GAPFILL_AB_)

## Cumulative counts (all sittings)

| tested | written-unsafe | failed | screen-only | left |
|---:|---:|---:|---:|---:|
| 68 | 1 | 0 | 4 | 0 |

## Sitting 8 (07/12/2026 20:01 to 20:35 UTC, AB, prefix GAPFILL_AB_): batch 15

Filled by AB; nothing of HF or of earlier sittings was changed except AB's own failed card (Source Organization), which AB asked to retry. Own test organizations of sitting 6 were reused; new own organizations GAPFILL_AB_IN8_C1, C1F, C1R (copy task).
Sign-in 20:01-20:08 (waiting). 5 tasks (the 4 open ones + the retry). Fresh tests on Sonnet, at most 2 at a time; Claude read back every tester record.

### Counts this sitting

| tested | written-unsafe | failed | screen-only | left |
|---:|---:|---:|---:|---:|
| 4 | 1 | 0 (1 failed card now tested) | 0 | 0 |

| Task | Batch | Status | Working min | Waiting min | Test records (ProcessIds in STATUS.md) |
|---|---|---|---|---:|---|
| ORA_RCS_ASSOCIATE_SOURCE_ORGANIZATION_WITH_INVENTORY_ORGANIZATION | 15 | tested (was failed) | 10 | 11 | own O2 <- O1; F O4 <- O3 |
| INV_MANAGE_INVENTORY_ACCOUNT_ALIAS_KEY_FLEXFIELD | 15 | tested | 11 | 8 | own GAPFILL_AB_IN8_AKS1; F AKS1F |
| INV_MANAGE_INVENTORY_LOCATOR_KEY_FLEXFIELD | 15 | tested | 11 | 8 | own GAPFILL_AB_IN8_LKS1; F LKS1F |
| ORA_RCS_COPY_INVENTORY_ORGANIZATIONS | 15 | tested | 14 | 9 | own GAPFILL_AB_IN8_C1; F C1F; R C1R |
| ORA_RCS_ASSOCIATE_FABOOK_WITH_INVENTORY_ORGANIZATION | 15 | written (unsafe to test) | 5 | 4 | none (proof try refused) |
| **Total** | | | **51** | **40** (+7 sign-in) | |

Failed: none. No retest pending; no known wrong sentence left (tester suggestions kept unapplied are listed in each CHANGELOG.md).
Written (unsafe to test): Associate Fixed Asset Books: uses up a permanent slot. No asset book exists, and a book needs Fixed Assets System Controls (one per environment, cannot be removed). It becomes safe in an environment that already has a corporate book, or with the owner's written OK.
New helper: scripts/log_messages.py (prints the FND/JBO message hidden in flexfield load logs).

### Lessons learned (sitting 8)
- Source organization needs a shipping network from the source to the destination (INV_MANAGE_INTERORGANIZATION_PARAMETERS); without it: "SourceOrganizationId isn't valid".
- Key flexfields: a new DISABLED structure + segment, no structure instance, no deployment, is a safe new record. Segment identifiers: letters and digits only (FND-2567). The whole package rolls back on one bad row.
- Copy Inventory Organizations = the inventory organization package; plant_row.py with an own template. Subinventories are not copied.
- Re-run an export after a network time-out (WinError 10060); never re-import.

### What is left
Nothing: every CSV/REST gap of Inventory Management is tested, written (unsafe, with reason) or screen-only. The written task needs an environment with a corporate asset book.

## Sitting 7 (07/12/2026 19:20 to 20:10 UTC, AB, prefix GAPFILL_AB_): batches 13 and 14

Filled by AB; nothing of HF or of earlier sittings was changed. Own test organizations GAPFILL_AB_IN6_O1 to O4 (made in sitting 6) were reused; no new organization.
Sign-in at 19:20 (waiting). Sitting limit reached: 8 tasks, all tested. Fresh tests on Sonnet, at most 2 at a time; Claude read back every tester record.

### Counts this sitting

| tested | written-unsafe | failed | screen-only | left |
|---:|---:|---:|---:|---:|
| 8 | 0 | 0 | 0 | 4 |

| Task | Batch | Status | Working min | Waiting min | Test records (ProcessIds in STATUS.md) |
|---|---|---|---|---:|---|
| ORA_MANAGE_INVENTORY_BUSINESS_EVENT_CONFIGURATIONS | 13 | tested | 6 | 3 | own O1; F O3 |
| ORA_EDR_ELECTRONIC_SIGN_PREF | 13 | tested | 8 | 4 | own O1 (3rd try); F O3 |
| INV_MANAGE_INTERORGANIZATION_PARAMETERS | 13 | tested | 6 | 3 | own O1 -> O2; F O3 -> O4 |
| ORA_RCS_ASSOCIATE_CUSTOMER_WITH_INVENTORY_ORGANIZATION | 13 | tested | 9 | 4 | own O1 + test account; F O3; R O4 |
| INV_MANAGE_LOT_AND_SERIAL_ATTRIBUTES_MAPPING | 14 | tested | 6 | 3 | own O1; F O3 |
| ORA_MANAGE_INVENTORY_DOCUMENT_OUTPUT_PREFERENCES | 14 | tested | 6 | 6 | own O1/GFAB1; F O3 |
| ORA_MANAGE_SHIPPING_DOCUMENT_OUTPUT_PREFERENCES | 14 | tested | 5 | 3 | own O1; F O3 |
| ORA_INVENTORY_ATTRIBUTE_CONFIGURATION | 14 | tested | 8 | 4 | own O1; F O3 |
| **Total** | | | **54** | **30** (+7 sign-in) | |

Failed this sitting: none. No retest pending; no known wrong sentence left (tester suggestions kept unapplied are listed in each CHANGELOG.md).
New helpers: scripts/esign_rows.py, scripts/doc_pref_rows.py.

### Lessons learned (sitting 7)
- 5 tasks the tracker had guessed as "shared: test-and-restore only" are per organization (electronic signature, business events, both document output preferences) or per organization under a header (attribute configuration): a new row for an own organization is safe.
- Electronic signature transaction rows need ObjectVersionNumber 1 (else ORA-01400).
- Child rows under an existing header: copy the header unchanged with `--keep-parent`; when the child names its header by a code shared by several headers (attribute ApplicabilityCode), send only one header.
- Customer link: no REST create for customer accounts; reuse a company-type test account linked to no organization and prove it unchanged. Person-type accounts are refused (`Valid PartyId is not available`). The FSCRT_ company test accounts are now all linked.
- Git Bash: set MSYS_NO_PATHCONV=1 and pass Windows paths to FSCR, or REST paths break.

### What is left for the next sitting (4 tasks, batch 15)
ORA_RCS_ASSOCIATE_FABOOK_WITH_INVENTORY_ORGANIZATION (Fixed Assets books: the environment may have none, see Fixed Assets notes), INV_MANAGE_INVENTORY_ACCOUNT_ALIAS_KEY_FLEXFIELD and INV_MANAGE_INVENTORY_LOCATOR_KEY_FLEXFIELD (key flexfield structures used by everyone: check for a safe new structure or write unsafe), ORA_RCS_COPY_INVENTORY_ORGANIZATIONS (makes a whole new organization). Also: the failed source organization association can now be retried, since the shipping network O1 -> O2 exists (its card's next step).

## Sitting 6 (06/12/2026 13:13 to 18:21 UTC, AB, prefix GAPFILL_AB_): batches 10, 11 and 12

Filled by AB (initials AB; the 45 tasks of HF were not touched). Own test organizations GAPFILL_AB_IN6_O1 to O7 (O3-O7 made by testers through the subinventory skill).
Waiting 14:40-18:02: usage limit; 4 testers stopped without importing and were relaunched in clean folders after a new sign-in.

### Counts this sitting

| tested | written-unsafe | failed | screen-only | left |
|---:|---:|---:|---:|---:|
| 11 | 0 | 1 | 0 | 12 |

| Task | Batch | Status | Working min | Waiting min | Test records (first; full list in STATUS.md) |
|---|---|---|---|---:|---|
| ORA_FUN_MANAGE_INVENTORY_ORGANIZATION_DATA_ACCESS_FOR_USERS | 10 | tested | 11 | 3 | user GAPFILL_AB_IN6_U1 + Warehouse Operator + TESTN01 (own, assignment id 300000395762828 |
| INV_MANAGE_INVENTORY_DESCRIPTIVE_FLEXFIELDS | 10 | tested | 18 | 30 | GAPFILL_AB_IN6_CTX1/SEG1 (own, 100004743579388) |
| ORA_RCS_MANAGE_INV_ORG_FLEXFIELDS | 10 | tested | 18 | 30 | GAPFILL_AB_IN6_CTX2/SEG2 (own, 100004744550316) |
| ORA_RCS_MANAGE_ITEM_ORG_FLEXFIELDS | 10 | tested | 18 | 30 | GAPFILL_AB_IN6_CTX3/SEG3 (own, 100004744550335) |
| RCV_MANAGE_RECEIVING_DESCRIPTIVE_FLEXFIELDS | 10 | tested | 18 | 30 | GAPFILL_AB_IN6_CTX4/SEG4 (own, 100004743578340) |
| WSH_MANAGE_SHIPPING_DESCRIPTIVE_FLEXFIELDS | 11 | tested | 18 | 30 | GAPFILL_AB_IN6_CTX5/SEG5 (own, 100004743578362) |
| INV_MANAGE_SUBINVENTORIES_AND_LOCATORS | 11 | tested | 20 | 30 | own: GFAB1 + GFAB2 in GAPFILL_AB_IN6_O1 (100004743578466) |
| ORA_INV_MANAGE_INTERSUBINVENTORY_PARAMETERS | 11 | tested | 20 | 30 | own: GAPFILL_AB_IN6_O1 GFAB1 -> GFAB2 (100004743589048 |
| RCV_MANAGE_RECEIVING_PARAMETERS | 11 | tested | 20 | 30 | own: GAPFILL_AB_IN6_O1 (100004743579794) |
| WSH_MANAGE_SHIPPING_PARAMETERS | 11 | tested | 20 | 30 | own: GAPFILL_AB_IN6_O1 (100004744556253 |
| ORA_RCS_ASSOCIATE_EXPIRED_LOT_SUBINVLOC_WITH_INVENTORY_ORGANIZATIONS | 12 | tested | 20 | 30 | own: GAPFILL_AB_IN6_O1 -> GFAB2 (100004743589389 |
| ORA_RCS_ASSOCIATE_SOURCE_ORGANIZATION_WITH_INVENTORY_ORGANIZATION | 12 | failed | 14 | 5 | none created (3 refusals |
| **Total** | | | **215** | **308** | |

Failed: ORA_RCS_ASSOCIATE_SOURCE_ORGANIZATION_WITH_INVENTORY_ORGANIZATION (proven cause: SourceOrganizationId refused 3 times; next step in its STATUS.md).
No retest pending; no known wrong sentence left (tester points kept as suggestions are in each STATUS.md and CHANGELOG.md).
Left: 12 tasks.

## Sitting 5 (04/12/2026 19:17 to 19:56): batches 08 and 09

Sign-in in Chrome (the Oracle session had expired; the user signed in again). Sign-in time is waiting time.
Sitting limit reached: 10 tasks tested. Screen-only checks done for 4 tasks (not counted in the limit).

### Counts this sitting

| tested | written-unsafe | failed | screen-only | left |
|---:|---:|---:|---:|---:|
| 10 | 0 | 0 | 4 | 24 |

| Task | Batch | Status | Working min | Waiting min | Test records |
|---|---|---|---|---:|---|
| INV_MANAGE_INVENTORY_PROFILE_OPTIONS | 08 | tested | 14 | 7 | profile options FSCRT_HF_GF_IPO1, IPO1F, IPO1R |
| RCV_MANAGE_RECEIVING_PROFILE_OPTIONS | 08 | tested | 12 | 7 | FSCRT_HF_GF_RPO1, RPO1F, RPO1R |
| ORA_MANAGE_SHIPPING_PROFILE_OPTIONS | 08 | tested | 12 | 7 | FSCRT_HF_GF_SPO1, SPO1F, SPO1R |
| ORA_RCS_SEARCH_FACILITY_SCHEDULES | 08 | tested | 15 | 7 | schedules FSCRT_HF_GF_SCH1, SCH1F, SCH1R |
| ORA_INV_DEFAULT_CLASSIFICATION_GROUP | 08 | tested | 13 | 7 | classification groups FSCRT_HF_GF_CG1, CG1F, CG1R |
| ORA_INV_MANAGE_UNITS_OF_MEASURE_USAGES | 09 | tested | 20 | 9 | usages of items FSCRT_HF_GF_ITM1, UU1F, UU1R, UU1R2 |
| ORA_MANAGE_ITEM_SPECIFIC_UOM_CONVERSIONS | 09 | tested | 19 | 9 | conversions of items ITM1, UC1F, UC1R, UC1R2 |
| INV_MANAGE_ITEM_TRANSACTION_DEFAULTS | 09 | tested | 21 | 11 | defaults of items ITM2, ITD1F, ITD1R, ITD1R2 |
| ORA_INV_MANAGE_INVENTORY_CONSUMPTION_RULES | 09 | tested | 19 | 9 | rules of items ITM1, CR1F, CR1R, CR1R2 |
| WSH_MANAGE_DEFAULT_PACKING_CONFIGURATIONS | 09 | tested | 22 | 10 | containers CNT1, CNT1F, CNT1R, CNT1R2 with load items |
| **Total** | | | **167** | **83** | plus test items created by REST itemsV2 (all FSCRT_HF_GF_ names) |

Screen-only (see screen-only.csv): ORA_MANAGE_MOVEMENT_REQUEST_APPROVAL, ORA_MANAGE_REGISTRATION_TO_RECEIVE_RECALL_ALERTS,
ORA_MANAGE_SHIPPING_DOCUMENT_JOB_SET_RULES, ORA_SHIPPING_DOCUMENT_JOB_SET_RULES (export refused, REST names 404).
ORA_FUN_MANAGE_INVENTORY_ORGANIZATION_DATA_ACCESS_FOR_USERS is not screen-only (REST dataSecurities answers); open with that next step.

Failed: none. No retest pending; no known wrong sentence left (tester notes kept as suggestions are listed in each CHANGELOG).
Left: 24 tasks. Notes for the next sitting: flexfield tasks (new PREFIX context or unsafe), organization associations
and parameters (need a new PREFIX organization or test-and-restore), document output preferences, business event and
attribute configurations, e-signature preferences, lot/serial attribute mapping, interorganization and intersubinventory
parameters, data access for users (REST), subinventories (naming decision), copy inventory organization (heavy).
Cumulative working minutes: 692; waiting minutes: 380.

## Sitting 4 (01/12/2026 19:13 to 20:27): batches 06 and 07

Sign-in in Chrome (the user signed in to Oracle again and approved passing the sign-in address to Chrome); a second
sign-in at 19:47 needed no user action. Sign-in time is waiting time. Sitting limit reached: 10 tasks tested.

### Counts this sitting

| tested | written-unsafe | failed | screen-only | left |
|---:|---:|---:|---:|---:|
| 10 | 0 | 0 | 0 | 38 |

| Task | Batch | Status | Working min | Waiting min | Test records |
|---|---|---|---:|---:|---|
| INV_MANAGE_ABC_ASSIGNMENT_GROUPS | 06 | tested | 16 | 9 | FSCRT_HF_GF_AAG1, AAG1F, AAG1R |
| WSH_MANAGE_PICK_WAVE_RELEASE_RULES | 06 | tested | 19 | 10 | FSCRT_HF_GF_PWR1, PWR1F, PWR1R, PWR1R2 |
| INV_MANAGE_PICKING_RULE_ASSIGNMENTS | 06 | tested | 17 | 9 | disabled assignments of rules FSCRT_HF_GF_PR1, PR1F, PR1R (seq 901-903) |
| ORA_MANAGE_MIN_MAX_PLANNING_POLICY_PROFILE_ASSIGNMENTS | 06 | tested | 22 | 12 | pairs MMC1+MMP1, MMC1F+MMP1F, MMC1R+MMP1F, MMC1+MMP1F, MMC1F+MMP1R |
| ORA_INV_POLICY_PROFILE_ASSIGNMENTS | 06 | tested | 18 | 12 | pairs MMC1R+MMP1, MMC1F+MMP1, MMC1R+MMP1R, MMC1+MMP1R2; prerequisite profile FSCRT_HF_GF_MMP1R |
| INV_MANAGE_ACCOUNT_ALIASES | 07 | tested | 19 | 9 | aliases A, C, B with Descriptions FSCRT_HF_GF_AA1, AA1F, AA1R |
| ORA_ACCOUNT_ALIASES | 07 | tested | 13 | 8 | aliases B, C with Descriptions FSCRT_HF_GF_AA2, AA2F |
| WSH_MANAGE_SHIPPING_DOCUMENT_SEQUENCE | 07 | tested | 17 | 9 | FSCRT_HF_GF_SDS1, SDS1F, SDS1R, SDS1R2 (not assigned) |
| ORA_WSH_MANAGE_SHIPPING_LEGAL_ENTITY_DOCUMENT_SEQUENCES | 07 | tested | 14 | 9 | FSCRT_HF_GF_LDS1, LDS1F, LDS1R (not assigned) |
| WSH_MANAGE_SHIPPING_ZONES | 07 | tested | 20 | 11 | zones FSCRT_HF_GF_ZN1, ZN1F, ZN1R with types ZT1, ZN1F_T, ZN1R_T |
| **Total** | | | **175** | **98** | |

Also re-tested this sitting (already counted earlier): ORA_MANAGE_MIN_MAX_PLANNING_POLICY_PROFILES (MMP1R2) and
ORA_MANAGE_MIN_MAX_CLASSIFICATION_GROUPS (MMC1R2), after their compare was fixed for a proven export-noise column.

Helper changes: compare_fsm_exports.py got `--ignore-col CSV:Column`; inspect_export.py `--grep` now lists every
matching row and ends with one total `matching rows` line (it stopped at 3 rows before).

Failed: none. No retest pending; no known wrong sentence left.
Left: 38 tasks (33 route only, 5 neither). Notes for the next sitting: account alias (organization, value) pairs in
the two usable test organizations are used up (the alias value set holds 3 one-letter values, max 10 characters);
INV_MANAGE_SUBINVENTORIES_AND_LOCATORS still needs the naming decision (code max 10 characters); the 5 "neither"
tasks still need their screen-only check.
Cumulative working minutes: 525; waiting minutes: 297.

## Sitting 3 (01/12/2026 17:31 to 18:25): batches 04 and 05

Sign-in in Chrome at 17:33 (waiting time). Sitting limit reached: 10 tasks tested.

### Counts this sitting

| tested | written-unsafe | failed | screen-only | left |
|---:|---:|---:|---:|---:|
| 10 | 0 | 0 | 0 | 48 |

| Task | Batch | Status | Working min | Waiting min | Test records |
|---|---|---|---:|---:|---|
| ORA_RCS_MANAGE_SCM_COMMON_LOOKUPS | 04 | tested | 12 | 7 | FSCRT_HF_GF_SLK1 (code SC1), SLK1F |
| ORA_RCS_MANAGE_SHIPPING_LOOKUPS | 04 | tested | 12 | 7 | FSCRT_HF_GF_CLK1 (code CC1), CLK1F |
| ORA_WSH_MANAGE_SHIPPING_VALUE_SETS | 04 | tested | 12 | 7 | FSCRT_HF_GF_WVS1 (value WV1), WVS1F |
| INV_MANAGE_INVENTORY_TRANSACTION_SOURCES_AND_TYPES | 04 | tested | 13 | 7 | FSCRT_HF_GF_TST1, TST1F |
| ORA_MANAGE_MIN_MAX_PLANNING_POLICY_PROFILES | 04 | tested | 13 | 7 | FSCRT_HF_GF_MMP1, MMP1F |
| ORA_MANAGE_MIN_MAX_CLASSIFICATION_GROUPS | 05 | tested | 17 | 8 | FSCRT_HF_GF_MMC1, MMC1F, MMC1R |
| INV_MANAGE_ABC_CLASSES | 05 | tested | 15 | 8 | FSCRT_HF_GF_ABC1, ABC1F, ABC1R |
| WSH_MANAGE_TRANSPORTATION_SCHEDULES | 05 | tested | 30 | 14 | assignments for carriers FSCRT_HF_GF_CAR1, CAR1F, CAR1R, CAR2R, CAR3R |
| PO_MANAGE_INVENTORY_ORG_LOCATIONS | 05 | tested | 19 | 8 | FSCRT_HF_GF_LOC1, LOC1F, LOC1R |
| INV_MANAGE_ABC_CLASSIFICATION_SETS | 05 | tested | 13 | 7 | FSCRT_HF_GF_ACS1, ACS1F |
| **Total** | | | **156** | **80** | 26 records + 5 test carriers |

Also re-tested this sitting (already counted earlier): WSH_MANAGE_SHIPPING_EXCEPTIONS (EXC1R) after a shared wording fix.

Failed: none. No retest pending; no known wrong sentence left.
Left: 48 tasks (43 route only, 5 neither). Notes for the next sitting: INV_MANAGE_SUBINVENTORIES_AND_LOCATORS needs
a naming decision (subinventory code max 10 characters, so no FSCRT_HF_GF_ prefix fits); shipping zones need a
zone-type and geography chain; the 5 "neither" tasks still need their screen-only check.
Cumulative working minutes: 350; waiting minutes: 199.

## Sitting 2 (28/11/2026 01:22 to 01:40): batch 03

Started in the same chat at the tester's request ("next batch"); one batch of 5. Sign-in in Chrome at 01:22 after
the e-mail passcode step (waiting time).

### Counts this sitting

| tested | written-unsafe | failed | screen-only | left |
|---:|---:|---:|---:|---:|
| 5 | 0 | 0 | 0 | 58 |

| Task | Status | Working min | Waiting min | Test records |
|---|---|---:|---:|---|
| WSH_MANAGE_SHIP_CONFIRM_RULES | tested | 12 | 7 | FSCRT_HF_GF_SCR1, SCR1F |
| WSH_MANAGE_SHIPPING_EXCEPTIONS | tested | 12 | 7 | FSCRT_HF_GF_EXC1, EXC1F |
| ORA_MANAGE_REGULATORY_AUTHORITY_FOR_PRODUCT_RECALL | tested | 19 | 11 | FSCRT_HF_GF_RA1, RA1F, RA1R |
| WSH_MANAGE_SHIPPING_LOOKUPS | tested | 12 | 7 | FSCRT_HF_GF_WLK1 (code WC1), WLK1F (WC1F) |
| ORA_RCV_MANAGE_RECEIVING_VALUE_SETS | tested | 12 | 7 | FSCRT_HF_GF_RVS1 (value RV1), RVS1F (RV1F) |
| **Total** | | **67** | **39** | 11 records (+ child codes/values) |

Failed: none. One first try failed and was fixed (regulatory authority: business unit name required).
No retest pending. Left: 58 tasks (53 route only, 5 neither), easiest first in my_gaps.csv.
Cumulative working minutes: 194; waiting minutes: 119.

## Sitting 1, continued after sign-in (26/11/2026 17:36 to 18:13)

Sign-in through the tester's Chrome at 17:36 (waiting time). Two batches of 5, all tested by the tester's own live
test plus fresh sub-agent tests; every wording fix was re-tested in this sitting (no retest pending).

### Counts this sitting

| tested | written-unsafe | failed | screen-only | left |
|---:|---:|---:|---:|---:|
| 10 | 0 | 0 | 0 | 63 |

### Tasks

| Task | Batch | Status | Working min | Waiting min | Test records |
|---|---|---|---:|---:|---|
| INV_MANAGE_INVENTORY_TRANSACTION_REASONS | 01 | tested | 11 | 7 | FSCRT_HF_GF_RSN1, RSN1F, RSN1R, RSN2R, RSN3R |
| INV_MANAGE_LOT_EXPIRATION_ACTIONS | 01 | tested | 11 | 7 | FSCRT_HF_GF_LEA1, LEA1F, LEA1R, LEA2R, LEA3R |
| INV_MANAGE_LOT_GRADES | 01 | tested | 11 | 7 | FSCRT_HF_GF_LG1, LG1F, LG1R, LG2R, LG3R |
| WSH_MANAGE_RELEASE_SEQUENCE_RULES | 01 | tested | 13 | 9 | FSCRT_HF_GF_RSR1, RSR1F, RSR1R, RSR2R, RSR3R |
| WSH_MANAGE_SHIPPING_COST_TYPES | 01 | tested | 13 | 9 | FSCRT_HF_GF_SCT1, SCT1F, SCT1R, SCT2R, SCT3R |
| INV_MANAGE_MATERIAL_STATUSES | 02 | tested | 16 | 9 | FSCRT_HF_GF_MS1, MS1F, MS1R |
| INV_MANAGE_PICKING_RULES | 02 | tested | 12 | 7 | FSCRT_HF_GF_PR1, PR1F, PR1R |
| INV_MANAGE_PICK_SLIP_GROUPING_RULES | 02 | tested | 12 | 7 | FSCRT_HF_GF_PSG1, PSG1F, PSG1R |
| INV_MANAGE_INVENTORY_LOOKUPS | 02 | tested | 14 | 9 | FSCRT_HF_GF_LK1 (code C1), LK1F (C1F), LK1R (C1R) |
| ORA_INV_MANAGE_INVENTORY_VALUE_SETS | 02 | tested | 14 | 9 | FSCRT_HF_GF_VS1 (value V1), VS1F (V1F), VS1R (V1R) |
| **Total** | | | **127** | **80** | 41 records (+ child codes/values) |

Minutes are shares of batches that ran 5 tasks in parallel.

### Failed tasks
None. Six first tries failed and were fixed by the second try (causes in each CHANGELOG): JBO-26041 empty
ObjectVersionNumber (release sequence rules), JBO-27014 Amount required (shipping cost types), INV_INT_TRXTYPCODE
non-status-controlled type (material statuses), ModuleId required (lookups, value sets).

### Left for the next sitting
63 tasks (58 route only and 5 neither; see my_gaps.csv, easiest first). The 5 "neither"
tasks still need the read-only export and REST check before they can be listed as screen-only.

### Test records created (all new, nothing existing changed)
All FSCRT_HF_GF_ records in the table above. ProcessIds are in BATCH_01_RESULT.md and BATCH_02_RESULT.md.


## Sitting 1, first attempt (26/11/2026, started 26/11/2026 17:28)

Stopped before batch 01: the Oracle sign-in could not be started. The earlier token had expired, and the
sign-in address (which holds the sign-in values) could not be opened in a browser on the tester's computer
without Claude reading or writing those values, which this run forbids. No Oracle call was made and no test
record was created.

Done offline: my_gaps.csv (73 missing tasks: 68 route only, 5 neither, ordered easiest first) and
MODULE_TRACKER.csv (all 73 rows, status open).

Next step: sign in (see the note to the tester) and paste the prompt again; batch 01 starts with
Inventory Transaction Reasons, Lot Expiration Actions, Lot Grades, Release Sequence Rules and Shipping Cost Types.

### Counts (this sitting = total)

| tested | written-unsafe | failed | screen-only | left |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 73 |

Working minutes: 0 on tasks. Waiting minutes: sign-in attempt only.
