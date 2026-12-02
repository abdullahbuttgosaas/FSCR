# Fixed Assets, batch 02 result (AB, sitting 1)

## Time log (2026-12-02)

| Step | Start | Finish | Minutes |
|---|---|---|---|
| REST probes: profile options, flexfields, calendars | 17:58 | 18:03 | 5 |
| Own tests (5 tasks; 3 needed a second try; own fiscal year and calendar) | 18:00 | 18:14 | 10 working + 9 waiting |
| Skills written (5) + builder extension | 18:05 | 18:16 | 11 |
| Fresh F tests (5 agents in parallel) | 18:14 | 18:22 | 8 |
| Profile options: 2 wording fixes, own test user U4R, re-tests R (U3R, U4R) | 18:18 | 18:33 | 5 working + 8 waiting |
| Cards, evidence | 18:30 | 18:33 | 3 |

## Table

| Task | Status | Route | Working min | Waiting min | Test records / ProcessIds |
|---|---|---|---:|---:|---|
| FA_MANAGE_FIXED_ASSETS_PROFILE_OPTIONS | tested | FSM CSV, REST read-back | 11 | 5 | USER value for GAPFILL_AB_B11_U1 (100004744497317); fresh U2F (100004744500303); R U3R (100004744497726), U4R (100004743540956) PASS |
| FA_MANAGE_FIXED_ASSETS_DESCRIPTIVE_FLEXFILEDS | tested | FSM CSV | 10 | 4 | GAPFILL_AB_F2_CX1 (100004743540053); fresh CX1F (100004744500284) PASS |
| ORA_FLA_MANAGE_CONFIG_DFF | tested | FSM CSV | 9 | 4 | try 1 100004744500128 refused (FND-2637); GAPFILL_AB_F2_CX2 (100004744500187); fresh CX2F (100004743540755) PASS |
| ORA_FLA_MANAGE_TRANS_DFF | tested | FSM CSV | 9 | 4 | try 1 100004744498231 refused (FND-2637); GAPFILL_AB_F2_CX3 (100004744497396); fresh CX3F (100004744497548) PASS |
| ORA_FA_MANAGE_ASSET_PRICE_INDEXES | tested | FSM CSV | 11 | 5 | try 1 100004743540122 refused (calendar needed); fiscal year GAPFILL_AB_F2_FY1 (100004743540423), calendar GAPFILL_AB_CA1 (100004744497410); GAPFILL_AB_F2_PI1 (100004744499412); fresh PI1F (100004744497562) PASS |

## Problems and findings
- **Profile options:** only ORA_FA_ENABLE_GASB34 and FA_DEFAULT_BOOK allow USER values. The value needs the user's SCIM id. The export lists the option only after a first import and never shows USER values, so REST is the proof. SITE was never touched (stays empty).
- **Lease flexfields:** lease tables refuse ATTRIBUTE15 (FND-2637); ATTRIBUTE_CHAR1 works. FA tables take ATTRIBUTE15.
- **Price index:** needs a calendar name; no usable calendar was visible, so we made our own fiscal year and calendar (calendar names at most 15 characters).
- New test user `GAPFILL_AB_B11_U4R` (no roles, reserved example.com address) was made for the last profile re-test.
- Fresh testers found wrong sentences only in profile options (fixed twice, last re-test clean). The three flexfield testers asked for second-run wording; these are logged as suggestions.

## What is left
Nothing in this batch.
