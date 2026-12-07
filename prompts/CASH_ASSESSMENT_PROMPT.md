Model: Opus or Sonnet (careful read-only probing and counting of 19 tasks; Opus is enough and cheaper than Fable).

Assess the Cash Management module gaps: how many of its 19 missing tasks can be filled properly (a skill written AND tested live), how many only written, and how many are screen-only. READ-ONLY on Oracle: only exports and REST GET/describe calls. No loads, no imports, no new records, no deletes, no changes. Work in my main work folder, E:\GoSaaS\Configuration Automation v2.1. Do every step yourself and do not ask me anything; decide by the rules below. Sign in the usual way, <TEST_ENVIRONMENT> only. Never print or save tokens, secrets, server addresses, environment names or user names. Do not change any file in gaps-filled\ (another person owns the Cash Management folder there); write only the result file named below. Do not commit or push.

1. LIST. From gaps-filled\gap_index.csv list every Cash Management task (19 at last count) with task code, task name and level (route only / neither). Read the Cash Management module test evidence if it exists (evidence\cash-management\data\coverage.csv or the nearest equivalent; the module test may not have been run, so do not stop if it is missing) for which export packages and REST routes were seen.

2. PROBE EACH TASK (read-only), using the same rules we use in the other modules:
   a) CSV: read-only export of the task's FSM package. Record: no CSV for the task (flag N), or the package holds files and columns for this object.
   b) REST: find the resource properly (Oracle REST docs for Fusion Cash Management, the product's REST describe/catalog read in full, and direct GETs of likely names). A 404 on a guessed name is not proof; a 500 or 401/403 means it may exist. Check whether the resource supports create (POST) from the docs or describe; never POST.
   c) Look for a route used by a task we already tested that creates the same object.

3. CLASSIFY each task into exactly one:
   - EASY: a new stand-alone record with a known CSV or REST route and no prerequisite; expected to be tested in one or two tries.
   - MEDIUM: a route exists but a prerequisite must be built first with my own test names, or the package is large, or the row needs several fields.
   - WRITTEN ONLY: a skill can be written, but a live test would overwrite an existing record, change a shared setting that cannot be put back, or needs real credentials or a partner account. Apply the same rule as the other modules: creating a NEW test record is NOT unsafe; test-and-restore is allowed for existing values. Give the exact reason.
   - NEEDS OUTSIDE INPUT: a route exists but something is missing that only the environment owner or a consultant can supply (a permission, a job name Oracle does not publish, a partner account). Say what.
   - SCREEN-ONLY: no CSV package and no REST resource that can create the record, after a proper search. Give the proof (package result, REST names tried and results).
   Be honest and conservative: when unsure between EASY and MEDIUM choose MEDIUM; when you cannot rule out a route, do not call it screen-only.

4. WRITE the result to E:\GoSaaS\Configuration Automation v2.1\CASH_MANAGEMENT_ASSESSMENT.md: first a summary with the count of each class (they must add up to 19), an estimate of how many sittings of 10 tasks it would take to fill the module properly (assume about 10 tasks per sitting, 60 to 90 minutes each), and the first batch of 10 I should start with (easiest first, tasks sharing a package grouped). Then one table: task, level, class, route found (CSV package / REST resource), prerequisite or reason, proof for screen-only.

5. Tell me in 6 lines or fewer: the counts per class, how many can be written and tested properly (EASY plus MEDIUM), how many sittings, and anything surprising.

Stop and delete every server and process you started (no Python left, port 8765 free).
