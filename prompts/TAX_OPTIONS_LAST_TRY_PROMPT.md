Model: Opus (same chat as the Common Features sitting, which already knows this task; careful reading of the import template plus one small live load).

Task: Manage Application Tax Options (Common Features, my GAPFILL_AB_ records). My first load left an unseen Payables row with no business unit, and my later loads were refused on the key "200, ." (application 200, blank business unit). I want one last proper try before the task is called screen-only. Sign in the usual way, <TEST_ENVIRONMENT> only. Never print tokens, secrets, server addresses or user names. No deletes.

1. READ ONLY FIRST. Open the task's import template / column list in the FSM export package or the FSCR catalog files. List every column that can identify the business unit (name, ID, code, legal entity, ledger, set, anything else) and which columns form the key. Do not call Oracle yet. Write what you found in 5 lines.

2. DECIDE. If no column can carry the business unit other than the one already tried, stop here: go to step 5 as "refused/unable" with that proof.

3. ONE LIVE TRY. Pick an existing business unit that has no Payables tax options row yet (find it with a read-only check; use a test business unit if one exists; do not use a business unit other people are working in). Build one CSV row using the business unit by its ID (or the other identifying column from step 1), a new record name with the prefix GAPFILL_AB_B16_ if the task has a name field, same values as before otherwise. Import it ONCE. Never import twice; if the connection drops, check with a read-only export first.

4. READ BACK. Export before and after. Say clearly: was a new row created for that business unit (yes/no), is it visible on the Manage Application Tax Options page for that business unit, and did the earlier blank-business-unit row change. If it worked, run the fresh-Claude test with a new sub-agent given only the task name and SKILL.md, then update the SKILL.md with the working column and the length limits.

5. WRITE THE RESULT.
   - Worked and fresh test passed: card status tested, with test records and ProcessIds, evidence images, CHANGELOG, tracker row.
   - Refused or unable: card status screen-only. Reason in plain words: the CSV route only creates a row with a blank business unit, tried by name and by ID (or no other column exists), and the earlier stray row is not visible on the page (checked Nov 26, nothing at Application = Payables with business unit % or empty), so no cleanup possible, low risk. Move the task into screen-only.csv, keep the tracker consistent, and keep the skill file only if it still helps as a guide.
   - Fixable another way you can prove: leave it failed with the exact next step.
   Update CHANGELOG.md, BATCH_15_RESULT.md, MODULE_RESULT.md, then run rebuild_index.py and gap_progress.tsv as in the earlier sittings. Do not commit or push.

6. Tell me in 5 lines or fewer: the columns found, whether the ID load worked, the final status of the task, and the test record if any.

Stop and delete every server and process you started (no Python left, port 8765 free).
