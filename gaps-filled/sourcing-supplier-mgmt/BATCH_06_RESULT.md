# Sourcing batch 06 result (sitting 3, 2026-11-28)

Module: Sourcing and Supplier Management. Filled by AB with Claude. Nothing loaded. Work folder `gw\src\s3\b06`.

## Time log
| Step | Start | Finish | Minutes |
|---|---|---|---:|
| Read-only task exports (done in batch 05 run, flag N) | 02:34 | 02:35 | (in batch 05) |
| Web search for the upload process job name | 02:51 | 02:52 | 1 |
| REST `messages` describe + PON / POQ reads | 02:52 | 02:52 | 1 |
| 2 skills (adapted from Common Features) and 2 failed cards | 02:52 | 02:55 | 3 |

## Tasks
| Task | Status | Working min | Waiting min | Test records |
|---|---|---:|---:|---|
| Manage Sourcing Messages | failed | 3 | 1 | none |
| Manage Supplier Qualification Messages | failed | 3 | 1 | none |

## Proven cause (both)
1. No FSM CSV: task export refused (`CSVExportImportSupportedFlag N`, 2026-11-28).
2. REST `messages` is read only: describe shows item and collection action `get` only (2026-11-28). PON owns 992 messages, POQ 363, all ModuleType `LBA`, ModuleKey `PrcPonCommon` / `PrcPoqCommon`.
3. The file route (pipe-delimited MESSAGES file + scheduled process *Upload Comma-Separated Values File for Import Process*) cannot be started by script: the job package and definition name are not published (Common Features 3 doc searches; 1 more web search today found nothing).
4. New today: `uploadFileToUcm` is refused for the test user (batch 05), and `importBulkData` always runs the FBDI interface loader, so it cannot carry a MESSAGES file.

Same blocker as Common Features Manage Messages, Applications Core Messages and Messages for General Ledger.

## Next step (AB)
Open Scheduled Processes > Schedule New Process > *Upload Comma-Separated Values File for Import Process* once and note the job package and definition (or read MOS 2174930.1); upload the skill's Step 2 file (a `GAPFILL_AB_` PON / POQ message) once on File Import and Export. Then run skill Steps 4 and 5. One answer unblocks all 5 messages tasks.

## What is left
Nothing open in the module.
