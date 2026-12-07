Model: Sonnet (read-only reading and reporting on existing files, no Oracle work; Sonnet is enough and cheapest).

Work in my main work folder, E:\GoSaaS\Configuration Automation v2.1. READ-ONLY: do not call Oracle, do not sign in, do not change, move or create any file inside the repo (write only the report file named below, outside gaps-filled\). Do not commit or push. Never print tokens, secrets, server addresses, environment names or user names. Do every step yourself and do not ask me anything.

BACKGROUND
In gaps-filled\general-ledger (a colleague's module, copied from Drive), MODULE_TRACKER.csv shows 38 tasks as tested, but only 28 have a STATUS.md card with status tested. About 10 tasks show tested in the tracker with no STATUS.md card, so the dashboard counts them as open. I need to know exactly what happened for each of them.

THE 10 TASKS (match by name, case-insensitive, in MODULE_TRACKER.csv and my_gaps.csv): budget calendars, historical rates, revaluations, ledger balancing options, suspense accounts, accounting periods, journal line rules, journal entry rule sets, sources, accounting class usages. If the tracker shows a different set of tested rows without a card, use that set instead and say so.

FOR EACH TASK, FIND AND REPORT
1. Its tracker row (status, skill_written, tested, test_records, date, reason_or_next_step).
2. Whether a task folder exists under gaps-filled\general-ledger\ and what it holds: SKILL.md (yes/no, size), STATUS.md (yes/no), CHANGELOG.md, evidence folders (list the files that exist per task under evidence\batch-NN\<TASK_CODE>\).
3. Every mention of the task in BATCH_NN_RESULT.md, MODULE_RESULT.md, CHANGELOG.md and gap_progress.tsv / gap_index.csv: batch number, what it says (tested, written, failed), test record names and ProcessIds if given.
4. Which of these four cases it is, with one sentence of proof:
   A. Skill and evidence exist, only the STATUS.md card is missing (cards can be written from the evidence).
   B. A skill exists but there is no evidence of a live test (tracker row says tested without proof).
   C. Neither a skill nor evidence exists (tracker row only).
   D. The files exist in another folder or under another name (say where).
5. Also: the dates of the newest files in the module folder, and whether MODULE_RESULT.md still describes an older sitting (stale).

WRITE the result to E:\GoSaaS\Configuration Automation v2.1\GL_MISSING_CARDS_CHECK.md (one table: task, tracker row, files found, mentions in reports, case A/B/C/D, proof) and add a summary on top: how many are A, B, C, D, and what the colleague must do for each case (for A: write the cards from the evidence; for B and C: run the task properly). Do not fix anything.

Tell me in 6 lines or fewer: the counts per case, which tasks are in each case, and the one sentence I should send the colleague.

Stop and delete every server and process you started (no Python left, port 8765 free).
