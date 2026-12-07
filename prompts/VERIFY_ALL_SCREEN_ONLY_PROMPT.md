Model: Opus (same Common Features chat or a new one in my work folder; careful read-only probing and card writing, no building).

This is a dedicated verification run, not a normal sitting; the 10-task limit does not apply. Goal: prove, for EVERY task of Common Features now marked screen-only (43 at last count), that it has no CSV package and no REST route that can create a record. Anything that does have a route goes back to open. Read-only on Oracle: only exports and REST GET/describe calls; no loads, no imports, no changes, no deletes, no new records. Sign in the usual way, <TEST_ENVIRONMENT> only. Never print tokens, secrets, server addresses or user names. Do not commit or push. Do not touch any task that is not screen-only (except step 4).

1. LIST. Read screen-only.csv, the tracker and the cards; list every screen-only task with its level (route only / neither) and where its proof is now (card / CSV only / none).

2. PROBE EACH ONE, even if it already has proof (the earlier probes were uneven). For every task:
   a) CSV: read-only export of its FSM package; record whether the task flag says it has no CSV, or whether the package holds a file and columns for this object.
   b) REST: find the resource properly, do not rely on guessed names. Use the Oracle REST docs for the Fusion product area, the REST describe / catalog of the product (FSCM, HCM, CRM; read the full catalog, not only a partial one), and direct GETs of the likely resource names. A 404 on a guessed name is not proof; a 500 or 401/403 means the resource may exist, so check its describe and docs. Check whether the resource supports POST (create) for this object, using the docs or an OPTIONS/describe call, never a POST.
   c) Related routes: look for a route used by another task that creates the same object (for example the resource REST created organizations today; the Avalara route taxPartnerRegistrations may also serve Thomson Reuters indirect tax). Check these two first: Manage Internal Resource Organizations and Thomson Reuters indirect tax.

3. DECIDE per task:
   - screen-only: no CSV package, and no REST resource with create, after a proper search. Write the proof on the task's own STATUS.md card: package checked and result, REST resource names and docs searched and what each returned, the date, and one line of Oracle docs evidence if any.
   - open: a CSV package or a REST create route exists, or you cannot rule it out. Set the card, tracker, screen-only.csv and my_gaps.csv back to open (or the right status) with a CHANGELOG.md note.
   - A task whose route exists but only the account/credentials or an unsafe change blocks testing is not screen-only: say so and mark it written (unsafe) only if the reason is real, otherwise open.

4. SKILL RETRIEVAL CHECK. Also list every task still open, failed or written, and say in one line whether its skill exists on its card; do not start any new task.

5. Write SCREEN_ONLY_AUDIT.md (replace the earlier audit with a single table: task, level, CSV result, REST result, decision, proof location). Make sure the tracker matches the cards, then run rebuild_index.py and update gap_progress.tsv. Do not run the dashboard update.

6. Tell me in 8 lines or fewer: how many of the 43 are confirmed screen-only with proof on the card, how many were set back to open and which ones, whether any "route only" task remains screen-only and why, the final Common Features counts (tested, written, failed, screen-only, open), and how many tasks still need a skill created.

Stop and delete every server and process you started (no Python left, port 8765 free).
