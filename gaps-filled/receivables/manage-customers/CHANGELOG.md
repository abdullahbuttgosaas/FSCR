# CHANGELOG: Manage Customers (GoSaaS gap fill)

## 1.0.1 (2026-12-07, AB)
- After the fresh test F: 'old Comments usually None' was wrong for a customer used before (TEXT must differ); Step 3 names all three file places; PNUM read from before.json. Re-test R passed. Note after R: how to read the HTTP status when Step 1 fails.

## 1.0.0 (2026-12-07, AB, batch 14)
- Own test: PATCH Comments on GAPFILL_AB_AR14_CUST1 (party 133379): HTTP 200, read back PASS.
- Fresh test F (same customer, new text): PASS. Re-test R on GAPFILL_AB_AR14_CUST2F: PASS.
