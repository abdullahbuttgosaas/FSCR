# CHANGELOG: Create Customer (GoSaaS gap fill)

## 1.0.1 (2026-12-07, AB)
- Notes after the fresh test F: how to write body.json; PNUM replaces <PNUM> by hand. Notes only, no re-test.

## 1.0.0 (2026-12-07, AB, batch 14)
- Export: catalog CSV flag N, no package. REST probes: crm accounts 200; customerAccounts and receivablesCustomerAccounts 404.
- Try 1 (Address1): HTTP 400 Invalid attribute, nothing created. Try 2 GAPFILL_AB_AR14_CUST1 with AddressLine1: HTTP 201, party 133379; read back party + address.
- Fresh test F GAPFILL_AB_AR14_CUST2F: HTTP 201, party 133380, read back PASS.
