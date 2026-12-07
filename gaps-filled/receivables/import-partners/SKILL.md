---
skill_id: "gosaas.gap-fills.receivables.import-partners"
name: "Import Person and Organization: load organization or person parties from a file by CRM REST importActivities (GoSaaS gap fill, written, NOT tested: file reference step open)"
description: "How the Import Person and Organization task (file import of parties) is driven through REST crmRestApi importActivities. NOT run: the step that points an import activity at an uploaded file is unsolved (same open point as the gap skill common-features/load-geography-interface-data). Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Receivables batch 15, 2026-12-07. Written from live read-only REST checks; never posted. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Financials (Receivables) / Customer Data Management"
task_code: "HZ_IMPORT_PARTNERS"
task_name: "Import Person and Organization"
dataloader_import_mode: "REST"
type: "import"
owner_team: "GoSaaS"
version: "1.0.0"
status_note: "written (not tested: file reference step open)"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "gosaas revenue-management/scripts/rest_call.py"
side_effects:
  - "An import activity creates new parties (and addresses, contacts) from the file. Not run."
---

# Import Person and Organization (GoSaaS gap fill, written only)

> **Added by GoSaaS, not part of official FSCR.** FSCR's catalog marks this task CSV flag N (VERIFIED 2026-12-07: "no setup task CSV export was created"). Labels: **VERIFIED** = seen live read-only (2026-12-07) · **GUESS** = not run. **Nothing was posted.**

## What it is
The task opens File Import: a CSV of organizations or persons (with addresses, contact points) is loaded as an **import activity** that runs the import job. REST (VERIFIED): `/crmRestApi/resources/11.13.18.05/importActivities` (GET 200; the test environment holds 14 earlier Organization imports), child `DataFiles` with attribute `InputFileContentId`.

## Why it was not tested
The import activity does not take the file inline; it takes a content id of a file already in the content server (VERIFIED: existing activities use ids of the form `UCMFA` + digits, file names of 16 characters ending `.csv`). How to get that id for a newly uploaded file is unsolved:
- The gap skill `common-features/load-geography-interface-data` (same resource, other object) made 3 tries: inline content refused (HTTP 400 Invalid attribute); `UCMFA0` + DocumentId read another document; the numeric DocumentId gave ERROR. Nothing was created.
- VERIFIED here: the `erpintegrations` finder `ucmDocumentLookup;docId=` is invalid (HTTP 400).
So a fourth try of the same step adds nothing. A party made by REST is the tested alternative: gap skill `create-customer` (one organization + address per call).

## Placeholders
```text
FSCR = the FSCR root folder (read only); H = <GAPS>/revenue-management/scripts; RUN = a new work folder outside FSCR and git
NAME = an import activity name starting with your PREFIX; FILEID = the content id of your uploaded CSV
```

## Step 1. Read (VERIFIED, safe; counts only)
```bash
export PYTHONUTF8=1 MSYS_NO_PATHCONV=1
cd "<RUN>"; timeout 120 python -B "<H>/rest_call.py" "<FSCR>" /crmRestApi/resources/11.13.18.05/importActivities --query onlyData=true --query limit=50 --query "fields=Name,ObjectCode,Status" --output before.json > before.log 2>&1
python -I -c "import json,collections; it=json.load(open('before.json'))['items']; print(len(it), collections.Counter(r.get('ObjectCode') for r in it))"
```
If `fields` is refused (HTTP 400), drop it and print only the counts.

## Step 2. Upload the file (GUESS: the open point)
Upload the CSV to the content server (for example `erpintegrations` operation `uploadFileToUCM`), then find the content id that `DataFiles.InputFileContentId` accepts. Not solved; see above.

## Step 3. Create the import activity (GUESS)
POST `importActivities` with `Name` = NAME, the object (organization or person), the import mapping, and child `DataFiles` `[{"InputFileContentId": "<FILEID>"}]`; then GET by NAME until `Status` is completed and read its counts.

## Step 4. Read back (GUESS)
Find the new party by name (REST `accounts` or `hubOrganizations`, as in `create-customer`).

## Rules and limits
1. Only PREFIX names in the file; never real companies or people.
2. Every create detail is GUESS; checked only read-only on one environment.
