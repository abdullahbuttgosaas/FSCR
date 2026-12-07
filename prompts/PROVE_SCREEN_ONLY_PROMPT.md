Model: Opus (same Common Features chat or a new one in my work folder; careful reading of cards and a few read-only REST checks).

Common Features screen-only went from 9 to 49 in one sitting (batches 16 and 17). That is a jump of 40 tasks and I do not accept it without proof. Prove it or undo it. This is read-only on Oracle except the REST GET and export checks below: no loads, no imports, no changes, no deletes. Sign in the usual way, <TEST_ENVIRONMENT> only. Never print tokens, secrets, server addresses or user names. Do not commit or push.

1. LIST THE 40. Compare the tracker before this sitting (CHANGELOG or earlier BATCH results) with now, and list every task that became screen-only in sitting 7, with its level in gap_index.csv (route only or neither). Also list the task that moved from written to screen-only (Intercompany Exceptions).

2. PROOF FOR EACH. For every one of them, open its STATUS.md card and show in one line: which routes were checked (FSM CSV package for the task, REST resource names tried), what each returned (not found, empty package, no create allowed), and the date. A task is screen-only only if there is NO CSV package or route for it, or the route is proven unable to create a record. If a card has no such proof, mark it "no proof".

3. RE-CHECK. For a sample of 10 of the 40 (the 5 that look least certain, plus 5 chosen at random), repeat the probe now, read-only: export the task's package and try its REST resource with GET. Say for each: confirmed no route / a route exists.

4. FIX. Any task with "no proof" or whose re-check shows a route: set it back to open in its card, the tracker, screen-only.csv and my_gaps.csv, with a note in CHANGELOG.md, and tell me. Do not leave it as screen-only.

5. If any of the 40 is a route-only task (the catalog says a route exists), say so explicitly: that should almost never be screen-only.

6. Rebuild: run rebuild_index.py and update gap_progress.tsv. Do not run the dashboard update.

7. Tell me in 8 lines or fewer: how many of the 40 are "neither" and how many "route only", how many have proof, how many were set back to open, the re-check result of the 10, and the final Common Features counts (tested, written, failed, screen-only, open).

Stop and delete every server and process you started (no Python left, port 8765 free).
