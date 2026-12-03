# CHANGELOG: Manage Contract Types

## 1.0.0 (2026-12-03, AA)
- First version. Own test `FSCRT_AA_GF_CT1`, ProcessId 100004744520099: PASS. Earlier tries refused: FSCRT_AA_GF_CT1 try 1 (100004744500884): JBO-27014 Attribute SetId in ContractTypeEO is required (no SetCode); try 2 (100004744508992): OKC_SETUP_INVALID_SETID 'You must enter a valid contract types set' (SetCode COMMON only); both refused, nothing created (export 0 rows); try 3 (100004744520099): SetCode + SetNameTrans accepted.
- Fresh F: `FSCRT_AA_GF_CTF`, ProcessId 100004744523061: PASS, no wrong sentence.

## Tester suggestions (not applied)
- Step 4 could use the full business object names of the log ("Contract Type Additional Party" ...).
- The Step 5 one-liner breaks if the block is nested inside another quoted `bash -c '...'`; run it as written.
