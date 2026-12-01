---
skill_id: "gosaas.gap-fills.cash-management.manage-financing-programs"
name: "Manage Financing Programs (GoSaaS gap fill)"
description: "Create a NEW financing program on your own test legal entity by REST financingPrograms (task Manage Financing Programs). Failed on the first environment: HTTP 403 (missing privilege). Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Cash Management batch 04, 2026-12-01. Written and tested live on one test environment. NOT official FSCR."
task_code: "ORA_CE_MANAGE_FINANCING_PROGRAMS"
task_name: "Manage Financing Programs"
offering: "Financials (Cash Management)"
dataloader_import_mode: "FSM"
owner_team: "GoSaaS"
version: "1.0.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "shared.setup-export.task-level-export"
  - "shared.setup-import.task-level-import"
side_effects:
  - "One REST POST that would add one financing program. Never sent (403 on read)."
---

# Manage Financing Programs (GoSaaS gap fill)

> **Added by GoSaaS, not part of official FSCR.** FSCR has no CSV route for this task (CSV export flag N) and no skill; this skill uses REST. This skill runs FSCR's scripts in place and never edits an FSCR file.
> Labels: **VERIFIED** = seen in our live test (2026-12-01) · **GUESS** = judgment, not tested.

> **Status: failed on our environment (2026-12-01): HTTP 403.** The test user has no privilege for REST `financingPrograms` (GET answers 403). Nothing was sent. The steps below are from the REST `describe` (VERIFIED) and are not tested.

## What it is and when to use
A financing program describes a financing option (for example supplier or receivables financing) with a code, name, option type and a signing legal entity, plus the legal entities that take part (child `financingProgramLegalEntityAssociation`). Oracle table CE_FINANCING_PROGRAMS_B: program type (lookup ORA_CE_FIN_PROGRAM_TYPES) and financing option type (lookup ORA_CE_FINANCING_TYPES) are NOT NULL; some programs are seeded.
Use this skill to **add one new program** owned by your own test legal entity. Never send an existing code.

## Placeholders
```text
FSCR = the FSCR root folder (holds core\, shared\ and core\auth\fusionEnv.properties filled in). Read only.
GAPS = the gaps-filled folder that holds cash-management\scripts\
RUN  = a NEW empty work folder OUTSIDE FSCR and outside any git repo; no folder in its path named exactly "project".
       Create it first (mkdir -p "<RUN>"), then check: git -C "<RUN>" rev-parse --show-toplevel 2>/dev/null || echo "RUN not in git: OK"   must print the OK line.
PREFIX = your test prefix, e.g. GAPFILL_<INITIALS>_
NAME = the program code and name: PREFIX + short name (upper case, digits, _), e.g. GAPFILL_AB_FP1.
LE   = the NAME of a legal entity you own (skill common-features/test-legal-entity).
OPT  = a financing option type code (lookup ORA_CE_FINANCING_TYPES), read live (GUESS how: not readable by us).
```
## Shell and sign-in
- Start every Bash call with `export PYTHONUTF8=1 MSYS_NO_PATHCONV=1`; write paths as `E:/...`. Every `<...>` is a placeholder.
- REST calls go through `<GAPS>/common-features/scripts/rest_call.py` (FSCR's REST client, unchanged, with Oracle's real error text). `rest_call.py` prints only `HTTP <status>` and a `Wrote <file> (<n> bytes)` line (never the server address or a token); read the JSON only through the filter shown.
- HTTP 401: sign in again (`cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600 > "<RUN>/login.log" 2>&1`). **HTTP 403 is not a sign-in problem**: the user lacks the privilege; stop and report. Never print tokens, the server address or user names.

## Prerequisites
1. The signed-in user can read the resource (VERIFIED failing here):
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/financingPrograms --query onlyData=true --query limit=500 --no-open-browser --timeout 120 --output "<RUN>/fp_before.json"
```
   `HTTP 200`: go on. `HTTP 403`: stop; a person must get the privilege for the user from the environment owner (Oracle's public docs do not name it: not found in the 26B/26D REST lists or role pages).
2. LE exists and is yours (`legalEntitiesLOV` q=Name `count 1`).

## Step 1. NAME free (read only)
```bash
python -I -c "import json,sys; d=json.load(open(sys.argv[1])); print('rows',len(d['items']),'hasMore',d['hasMore']); print('NAME TAKEN' if any(i.get('FinancingProgramCode')==sys.argv[2] for i in d['items']) else 'NAME FREE')" "<RUN>/fp_before.json" <NAME>
```
`hasMore True`: read the next page (`offset=500`) before trusting `NAME FREE`.

## Step 2. Create (GUESS: never sent)
Mandatory in `describe` (VERIFIED): `FinancingProgramCode`, `FinancingProgramName`, `FinancingOptionTypeCode`, `SigningLegalEntity`; optional `FinancingProgramDescription`, `EffectiveFromDate`, `SigningLegalEntityIdentifier`, `ParentFinancingProgramCode`. Child mandatory: `LegalEntity`, `EffectiveStartDate`. Actions: get, create, upsert (no delete).
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
python -I -c "import json,sys; json.dump({'FinancingProgramCode':sys.argv[1],'FinancingProgramName':sys.argv[1],'FinancingProgramDescription':sys.argv[1]+' test program','FinancingOptionTypeCode':sys.argv[2],'SigningLegalEntity':sys.argv[3],'EffectiveFromDate':'2026-01-01','financingProgramLegalEntityAssociation':[{'LegalEntity':sys.argv[3],'EffectiveStartDate':'2026-01-01'}]}, open(sys.argv[4],'w'))" <NAME> <OPT> "<LE>" "<RUN>/fp_body.json"
python -B "<GAPS>/common-features/scripts/rest_call.py" "<FSCR>" /fscmRestApi/resources/11.13.18.05/financingPrograms --method POST --body-file "<RUN>/fp_body.json" --no-open-browser --timeout 120 --output "<RUN>/fp_post.json"
```
Send it **once**. A network error: never send again before Step 3 proves NAME is not there.

## Step 3. Read back
Same GET as Prerequisite 1 into `<RUN>/fp_after.json`, then `--query "q=FinancingProgramCode='<NAME>'"`: `count 1`, and the before/after lists differ only by NAME.

## Rules and limits
1. New programs only, on your own legal entity; never upsert an existing code (upsert updates).
2. Codes for OPT and program type: GUESS (lookups not readable by us).
3. No REST delete.
4. Failed on one environment, release 26D: HTTP 403 on GET (2026-12-01 and 2026-12-01); nothing created.

## Why it failed and next step
- Cause (VERIFIED twice): `GET financingPrograms` answers HTTP 403 for the test user; `describe` answers 200 (create exists). CSV export: `CSVExportImportSupportedFlag is N`, no ZIP. A 403 means a missing privilege, not a sign-in problem; we did not try to get around it.
- Next step: AB asks the environment owner for the privilege that allows financing programs (the Cash Manager or a custom role with it) for the test user, then runs this skill from Prerequisite 1.
