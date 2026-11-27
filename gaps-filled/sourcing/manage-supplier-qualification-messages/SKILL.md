---
skill_id: "gosaas.gap-fills.sourcing.manage-supplier-qualification-messages"
name: "Manage Supplier Qualification Messages: load new messages from a pipe-delimited file with the scheduled process Upload Comma-Separated Values File for Import Process (GoSaaS gap fill, failed: job path unknown)"
description: "Creates new application messages (Message Dictionary) from a pipe-delimited MESSAGES file uploaded to the content repository and loaded by the scheduled process Upload Comma-Separated Values File for Import Process (file type MESSAGES). Not run: the process's job package and definition name are not published and could not be read by REST. Added by GoSaaS, not part of official FSCR."
origin: "GoSaaS gap fill, Sourcing and Supplier Management batch 06, 2026-11-28 (adapted from the Common Features messages skills, batch 23). File format from Oracle docs; not run live. NOT official FSCR."
layer: "pillar"
pillar: "ERP"
offering: "Procurement (Sourcing / Supplier Qualification)"
task_code: "ORA_POQ_MANAGE_SUPPLIER_QUALIFICATION_MESSAGES"
task_name: "Manage Supplier Qualification Messages"
dataloader_import_mode: "ESS (file upload + scheduled process)"
type: "import"
execution_mode: "hybrid"
owner_team: "GoSaaS"
version: "0.2.0"
depends_on:
  - "core.auth.fusion-oauth-authentication"
  - "the job package and job definition name of the scheduled process Upload Comma-Separated Values File for Import Process (read once on the Scheduled Processes page; not published)"
  - "the numeric ApplicationId of the application that owns the message (read live, Step 1)"
side_effects:
  - "Step 4 (not run) creates or updates messages. A row whose MessageName and ApplicationId already exist UPDATES that message: only send new names with your prefix."
---

# Manage Supplier Qualification Messages (GoSaaS gap fill, status: failed, next step known)

> **Added by GoSaaS, not part of official FSCR.** Labels: **VERIFIED** = seen live or read in Oracle's docs (2026-11-26 Common Features, 2026-11-28 this task) · **GUESS** = not run live.

## What it is and when to use
Supplier Qualification messages (Message Dictionary, application `POQ`: error, warning and information texts used by the supplier qualification pages) are made on the Manage Supplier Qualification Messages page. On the test environment `POQ` owns 363 messages, all with ModuleType `LBA` and ModuleKey `PrcPoqCommon` (VERIFIED, REST GET 2026-11-28). The task's FSM CSV export is refused (task flag `CSVExportImportSupportedFlag N`, VERIFIED) and the REST resource `messages` is read only (describe 2026-11-28: item and collection actions `get` only, VERIFIED; a POST was refused "create not enabled" in Common Features, 2026-11-25).
Oracle's docs give a file route (VERIFIED by reading, 2026-11-26): the scheduled process **Upload Comma-Separated Values File for Import Process** loads setup data "for artifacts such as flexfields, messages, lookups" from a flat file in the content repository, with parameters **Flat File Name**, **Account** and **File Type** (`MESSAGES` for messages, `MESSAGE_TOKENS` for their tokens). Source pages: "Upload Comma-Separated Values File for Import Process" and "File Format for Importing Messages" (Oracle Help Center, Implementing Applications / Common Features).

## Why the status is failed (proven cause, 2026-11-28)
To run the process without the page you need its job package and definition name. They are not in Oracle's published docs (3 doc searches), the REST resource `valueSets` that the docs point to has no upload action (describe: only get, create, update, delete, upsert, VERIFIED), and the scheduler REST API returns empty job fields for requests (VERIFIED). Nothing was loaded. New on 2026-11-28 (Sourcing batch 05): `erpintegrations` `uploadFileToUcm` is refused for the test user (HTTP 400, empty answer; 3 tries and 2 probes on two accounts), while `importBulkData` and `submitESSJobRequest` work; `importBulkData` always runs the FBDI interface loader, so it cannot carry a MESSAGES file. So Step 3 also needs either an upload privilege or a person who uploads the file once on File Import and Export.
**Next step:** a person opens Scheduled Processes > Schedule New Process > "Upload Comma-Separated Values File for Import Process" once and notes the job's package and definition (shown in the process details), or reads My Oracle Support note 2174930.1; a person uploads the Step 2 file on Tools > File Import and Export (or the user gets the upload privilege); then run Steps 4 and 5 with a prefix message of application `POQ`.

## Placeholders
```text
FSCR   = the FSCR root folder (holds core\ and the filled-in core\auth\fusionEnv.properties). Read only.
W      = <GAPS>/common-features/scripts/rest_call.py   (runs FSCR's REST client unchanged; never prints the server)
RUN    = a NEW empty work folder OUTSIDE FSCR and outside any git repo (absolute path)
MSG    = new message name = PREFIX + short name, upper case, at most 30 characters
APPID  = numeric ApplicationId of application POQ (Step 1)
MODTYPE, MODKEY = ModuleType and ModuleKey read in Step 1
ACCOUNT= the content repository account the process reads from (GUESS: setup/applicationsCoreSetup; read the Account list of values on the process page)
PKG, DEF = the process's job package and job definition name (see Next step)
```

## Sign-in
`cd "<FSCR>"; python -B core/auth/fusion-oauth-authentication/scripts/fusion_login.py --token-cache auto --open-browser --callback-timeout 600`. Never print tokens, the server address or user names.

## Step 1. Read the application id and check the name is free (read only, VERIFIED resource)
```bash
cd "<RUN>"; python -B "<W>" "<FSCR>" /fscmRestApi/resources/11.13.18.05/messages --query "q=MessageName='<MSG>'" --query onlyData=true --no-open-browser --output "<RUN>/pre.json" > pre.log 2>&1
python -B "<W>" "<FSCR>" /fscmRestApi/resources/11.13.18.05/messages --query "q=ApplicationShortName='POQ'" --query limit=1 --query onlyData=true --no-open-browser --output "<RUN>/app.json" > app.log 2>&1
```
`pre.json` must have 0 items. Take `ApplicationId`, `ModuleType` and `ModuleKey` from `app.json` (field names VERIFIED by describe and GET, 2026-11-28; never copy the numbers from another environment).

## Step 2. Build the file (format VERIFIED from Oracle's docs)
Pipe `|` delimited, UTF-8 **without** BOM, header line first. Required columns: MessageName (max 30), ApplicationId, ModuleType, ModuleKey, MessageType (`ERROR`, `WARNING`, `INFORMATION` or `STRING`), ShortText (max 240). Oracle's sample uses ModuleType `APPLICATION` and ModuleKey = the application short name; the seeded `POQ` messages use ModuleType `LBA` and ModuleKey `PrcPoqCommon` (VERIFIED): use the values read in Step 1 (GUESS which one the process accepts).
```text
MessageName|ApplicationId|ModuleType|ModuleKey|MessageNumber|MessageType|ShortText|LoggingEnabled|MessageSeverity|MessageCategory|MessageUserDetails|MessageAdminDetails|MessageCause|MessageUserAction|MessageAdminAction|TranslationNotes
<MSG>|<APPID>|<MODTYPE>|<MODKEY>||INFORMATION|Test message <MSG>, not used by any program|N||||||||
```
Save as `<RUN>/<MSG>.txt`. A tokens file (`MESSAGE_TOKENS`: MessageName|ApplicationId|TokenName|DataType|Description) is only needed for messages with tokens.

## Step 3. Upload the file to the content repository (REFUSED by REST for the test user, VERIFIED 2026-11-28)
REST `erpintegrations` operation `uploadFileToUcm` (Financials REST guide, "ERP Integrations"): body with `OperationName` `uploadFileToUcm`, `DocumentContent` (base64 of the file), `DocumentAccount` `<ACCOUNT>`, `ContentType` `txt`, `FileName` `<MSG>.txt`. Keep the returned `DocumentId`. On the test environment this call answers HTTP 400 with an empty body (Rules 4); then a person uploads the file on File Import and Export to `<ACCOUNT>`.

## Step 4. Run the process ONCE (GUESS)
REST `erpintegrations` operation `submitESSJobRequest`: `JobPackageName` `<PKG>`, `JobDefName` `<DEF>`, `ESSParameters` = `<MSG>.txt,<ACCOUNT>,MESSAGES` (order of Flat File Name, Account, File Type: GUESS). Keep the request id; check it with `erpintegrations?finder=ESSJobStatusRF;requestId=<id>` until it succeeds. Never submit twice: check Step 5 first after a dropped connection.

## Step 5. Read back (VERIFIED resource)
```bash
cd "<RUN>"; python -B "<W>" "<FSCR>" /fscmRestApi/resources/11.13.18.05/messages --query "q=MessageName='<MSG>'" --query onlyData=true --no-open-browser --output "<RUN>/rb.json" > rb.log 2>&1
```
Expect 1 item with your text.

## Rules and limits
1. Only new message names with your prefix; a known name updates the existing message.
2. Never change a seeded message.
3. The read-back resource `messages` is read only; there is no delete by REST.
4. `uploadFileToUcm` refused for the test user (HTTP 400, empty answer), `importBulkData` cannot carry a MESSAGES file (it always runs the FBDI interface loader).

## Worked example (2026-11-28)
| Step | Result |
|---|---|
| Task export | refused: `CSVExportImportSupportedFlag N` |
| REST `messages` | describe: get only (item and collection); `POQ` = 363 messages, ModuleType LBA, ModuleKey PrcPoqCommon |
| `uploadFileToUcm` | HTTP 400, empty answer (Sourcing batch 05, two accounts) |
| Process job name | not published (Common Features 3 searches + 1 more web search 2026-11-28): **failed**, next step above |
