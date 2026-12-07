# CHANGELOG: Manage Internal Payees (GoSaaS gap fill)

## 1.0.1 (2026-12-07, AB)
- After the fresh test F: the success text said the row count belongs to the Internal Payee object; it can be listed under another object (wording fixed); Step 4 says how to switch to exp3 when an export has no ZIP. Re-test R passed. Note after R: Step 4 repeats only the export command; worked example marked 'at that time' (no re-test needed).

## 1.0.0 (2026-12-07, AB, batch 11)
- Try 1 GAPFILL_AB_AR11_IP1 without Ecappid: refused JBO-27014 (ProcessId 100004743592621); export: not created.
- Try 2 GAPFILL_AB_AR11_IP2 with Ecappid 222: ProcessId 100004743595150 PASS; export 0 -> 1 only prefix rows.
- Fresh test F GAPFILL_AB_AR11_IP3F: ProcessId 100004744564372 PASS. Re-test R GAPFILL_AB_AR11_IP4R: ProcessId 100004744565247 PASS.
