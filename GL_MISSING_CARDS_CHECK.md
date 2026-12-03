# GL missing cards check (General Ledger, colleague SS)

Read-only check, 2026-12-03. Nothing was changed except this file. No Oracle calls.

## Summary
The tracker set is exactly the 10 tasks you named (tested = Y, skill_written = Y, STATUS.md missing). All 10 have the same tracker pattern: test_records empty, reason empty, date 02/12/2026. my_gaps.csv still says "open" for all 10.

| Case | Count | Tasks |
|---|---:|---|
| A. Skill + test proof exist, card missing | 8 | budget calendars, historical rates, revaluations, suspense accounts, accounting periods, journal line rules, journal entry rule sets, sources |
| B. Skill, no proof of live test | 0 | - |
| C. No skill, no evidence files, tracker row + batch report only | 2 | ledger balancing options, accounting class usages |
| D. Files in another folder / name | 0 | (searched the whole gaps-filled tree: nothing) |

Important finding for ALL of them: `evidence\batch-08\*` and `evidence\batch-09\*` hold 0 files for every task (9 + 7 folders, all empty), including the 6 tasks that do have cards (federal groups, clearing accounts reconciliation, accounting methods, etc.). So the "evidence" part of case A is really: SKILL.md with ProcessIds and "compare PASS" + the BATCH_08/09 result rows. The raw evidence files (01_missing .. 05_fresh_test .txt) are missing for the whole of batches 08 and 09. Sync 4 compared the repo with the Drive zip (313 files, 0 different), so the zip itself did not contain them (or the folders were empty there).

What the colleague must do:
- Case A (8): write the STATUS.md card (and CHANGELOG.md) from the SKILL.md and the BATCH_08/09 rows (ProcessIds in the table below). Send the evidence files for batch 08 and 09.
- Case C (2): the SKILL.md was never delivered (task folder exists but is empty, created 02/12 11:47). Copy the skill into the task folder, plus its card and evidence. If the skill no longer exists, run the task properly again.
- Case B: none.

## Table

| Task (code) | Tracker row | Task folder (what it holds) | Mentions in reports | Case | Proof |
|---|---|---|---|---|---|
| Budget calendars (ORA_XCC_MANAGE_BUDGETS_CALENDARS) | tested, skill Y, tested Y, records empty, 02/12/2026, reason empty | `budget-calendars\`: SKILL.md 9,512 B; no STATUS.md, no CHANGELOG.md. Evidence `batch-08\ORA_XCC_...`: empty | BATCH_08: tested, 18 work / 12 wait min, FSCRT_SS_GF_CA2 (4503452), FSCRT_SS_GF_CBR (4507099). MODULE_RESULT: same row. No CHANGELOG or gap_progress/gap_index test mention (gap_index says open) | A | SKILL.md names CA1/CA2 test records; batch report gives both ProcessIds. Raw evidence files absent. |
| Historical rates (GL_MANAGE_HISTORICAL_RATES) | same pattern | `historical-rates\`: SKILL.md 6,938 B; no card. Evidence folder empty | BATCH_08: tested, 23/12, FSCRT_SS_GF_RT1 (4503501), RT1F (4504098). MODULE_RESULT: same | A | SKILL.md has "ProcessId 4503501, Succeeded; compare PASS". |
| Revaluations (GL_CREATE_REVALUATION_DEFINITION) | same pattern | `revaluations\`: SKILL.md 9,788 B; no card. Evidence (batch-09) folder empty | BATCH_03: 2 tries refused (4502926, 4502932), "left open"; MODULE_RESULT sitting 2: "open, 2 of 3 tries". BATCH_09: tested, 35/20, RE1 4502926 refused, RE2 4502932 refused, RE3 4507180 refused, FSCRT_SS_GF_RE4 (4507194), RE5F (4507218). my_gaps.csv still says open (2 of 3 tries) | A | SKILL.md names RE1-RE4 and refused ProcessIds; batch 09 gives RE4/RE5F loaded. Note: RE5F (4507218) is not in SKILL.md, only in BATCH_09. Records were "never run" per MODULE_RESULT. |
| Ledger balancing options (FUN_MANAGE_LEDGER_BALANCING_OPTIONS) | same pattern | `intercompany-ledger-balancing-options\`: EMPTY (no SKILL.md, no card). Evidence folder empty | BATCH_08: tested, 30/15, JS1/JC1 try 1 failed (4504081), JS1/JC1 (4507092), JS1F/JC1F (4507136); finding about swapped ClearingOption / ManyToManyOption codes. MODULE_RESULT: same row | C | No SKILL.md anywhere in gaps-filled (searched for the task code and for its option names). Tracker says skill Y, but no skill file arrived. Batch report is the only proof. |
| Suspense accounts (GL_MANAGE_SUSPENSE_ACCOUNTS) | same pattern | `suspense-accounts\`: SKILL.md 7,667 B; no card. Evidence folder empty | BATCH_08: tested, 25/12, rule JS1/JC1 (4504073), JS1F/JC1F (4507101), JS1R/JC1R (4507129). MODULE_RESULT: same | A | SKILL.md has ProcessId 4504073 and "4507101 Succeeded 1/1; compare PASS". |
| Accounting periods (GL_MANAGE_ACCOUNTING_PERIODS, "Open First Period") | same pattern | `accounting-calendar-open-first-period\`: SKILL.md 9,500 B; no card. Evidence folder empty | BATCH_08: tested, 30/15, FSCRT_SS_GF_CA1 (4503417), CAR (4504071). MODULE_RESULT: same | A | SKILL.md names CA1 and says tested only creates calendar rows. Folder name differs from task name but is the right one. |
| Journal line rules (XLA_MANAGE_JOURNAL_LINE_RULE) | same pattern | `subledger-journal-line-rules\`: SKILL.md 10,182 B; no card. Evidence folder empty | BATCH_08: tested, 32/15, JL1 (4503461), JL1F (4503509), JL1R (log: 3/3 objects; compare PASS). MODULE_RESULT: same | A | SKILL.md has "ProcessId 4503461 (data loader request...)". |
| Journal entry rule sets (XLA_MANAGE_SUBLEDGER_JOURNAL_ENTRY_RULE_SET) | same pattern | `subledger-journal-entry-rule-sets\`: SKILL.md 8,501 B; no card. Evidence folder empty | BATCH_08: tested, 30/15, JE1 (4503502), JE1F (status read from log; compare PASS). MODULE_RESULT: same | A | SKILL.md has ProcessId 4503502. JE1F has no ProcessId (log only). |
| Sources (XLA_MANAGE_SOURCES) | same pattern | `subledger-sources\`: SKILL.md 7,510 B; no card. Evidence folder empty | BATCH_08: tested, 25/12, SO1 (4504074), SO1F (4507105), SO1R (4507135). MODULE_RESULT: same | A | SKILL.md has "ProcessId 4504074, Succeeded 1/1; compare PASS". |
| Accounting class usages (XLA_MANAGE_ACCOUNTING_CLASS_USAGES) | same pattern | `subledger-accounting-class-usages\`: EMPTY (no SKILL.md, no card). Evidence folder empty | BATCH_08: tested, 23/12, CU1 (4504075, 0 rows), CU2 (4504094), CU3F (4507114); finding: children without parent report Succeeded with 0 rows. MODULE_RESULT: same | C | No SKILL.md anywhere (searched task code and "class usage" text). Batch report is the only proof. |

Other searches: `gap_progress.tsv` is a per-module summary (no task rows). `gap_index.csv` still shows these tasks as open (not updated). No CHANGELOG.md exists in any of the 10 task folders. No copies under other names or folders (case D) were found in the repo (only unrelated Oracle doc text under fscr-main).

## Dates and staleness
- Newest files in the module folder: 2026-12-03 01:30 (all files, the Drive copy time). Task folders with updated cards were touched 2026-12-03 15:52 (sync 4). The 10 task folders: 8 SKILL.md files dated 2026-12-03 01:30; the 2 case C folders are empty, dated 2026-12-02 11:47 (from sync 1).
- Tracker and results dates: 01/12/2026 - 02/12/2026.
- MODULE_RESULT.md is not stale: it starts with sittings 3-4 (batches 05-09, all 10 tasks listed, "Total 464 / 224") and keeps sittings 2 and 1 below. Only mismatch: it says "Tested 22" for sittings 3-4, but the cards back only some of them.
- Other module flags (not asked): 5 tracker rows say written with no card.

Cleanup: no server, no Python process and nothing on port 8765 was started or left running.
