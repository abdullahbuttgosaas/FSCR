# CHANGELOG: Manage Bank Update Codes for Brazil (GoSaaS gap fill)

## 1.0.1 (2026-12-07, AB)
- Notes after fresh test F: dropped status poll path (run Step 4, compare decides), connection timeout is not sign-in, row count meaning, quoted RUN paths, Description any PREFIX text. Notes only, no re-test.

## 1.0.0 (2026-12-07, AB, batch 16)
- Step 0: own bank GAPFILL_AB_AR16_BRBK1 by REST cashBanks POST, HTTP 201, party 133381, bank number 987.
- Own test code 91 (GAPFILL_AB_AR16_OC1): ProcessId 100004744565438, IMPORT: PASS; compare added 1, removed or changed 0.
- Fresh test F code 95 (GAPFILL_AB_AR16_OC2F): ProcessId 100004744565482, poll timed out; compare added 1: PASS.
