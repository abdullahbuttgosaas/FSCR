Model: Opus. (Careful data counting plus a polished page; Opus does both well and costs less than Fable.)

Build a small progress dashboard for the FSCR gap-filling work (ERP and SCM). Work in my main work folder, E:\GoSaaS\Configuration Automation v2.1. Do every step yourself. Do not ask me anything; decide by the rules below and write your reasons in the README. This is read-only on Oracle: no sign-in, no Oracle calls, no network except an optional chart library already installed locally. Never print or save tokens, secrets, server addresses, environment names or user names. Do not commit or push.

FOLDER
Create E:\GoSaaS\Configuration Automation v2.1\dashboard\ with:
- index.html: the page (single file; vanilla JavaScript and inline SVG or canvas; no external CDN, no build step, so it opens by double-click and also works when hosted on any static site).
- data\data.json: the current numbers (the page reads this file; if it cannot be fetched when opened by double-click, the page must still work: also write data\data.js that sets window.DASHBOARD_DATA and have the page use whichever is present).
- data\history.json: one snapshot per day (date, skills_available, tested, written), newest last; running the updater twice on the same day replaces that day's snapshot.
- update.py: one command, "python dashboard\update.py", that rebuilds data.json, data.js and history.json from the source files below and prints a 5-line summary of the numbers. No arguments, standard library only.
- README.md: 5 lines on how to update (run update.py, refresh the page, then copy the folder to the hosting site), where each number comes from, and the definitions below.
The folder holds no secrets and no names of people, environments or users, so it can be copied and hosted alone.

SOURCES (find them yourself in this work folder; read only)
- gaps-filled\gap_index.csv: one row for each missing task of my 19 owned modules (level route only / neither, status open / tested / written / failed / screen-only, module). Also use the per-module MODULE_TRACKER.csv files under gaps-filled\ if the index lacks something.
- Total tasks per module and which tasks FSCR already had a skill or guide for: from the FSCR catalog or inventory files in this work folder (FSCR_Inventory.xlsx, the catalog CSVs, evidence\<module>\data\coverage.csv or the nearest equivalent). If a module's total cannot be found, show that module as "total not found" and say so in README; never guess a number.

DEFINITIONS (use exactly these)
- total = all catalog tasks of the module.
- supported_before = tasks that already had an FSCR skill or guide before our work = total minus the module's missing tasks (the rows in gap_index.csv).
- tested = status tested. written = status written (skill written, not tested; includes "skipped-unsafe" words in old trackers, map them to written). screen_only, failed, open as in the index.
- skills_available = supported_before + tested + written. (The word "supported" is not used for the new work: written skills have no live test yet.)
- Modules: the 19 owned rows. Security has no gap rows; leave it out of every chart and say so in README. Module names exactly as in the tracker.

PAGE (simple, beautiful, readable at a glance; light theme, calm palette, clear typography, works on a phone width and a projector; titles in plain words)
Title: "FSCR gap filling: ERP and SCM". Under it: "Last updated: <date>".
View 1 (headline): two large bars or big numbers side by side: "Skills before" (supported_before of total) and "Skills available now" (skills_available of total), with the gain shown in words ("+N skills, X% more"). One small grey line under "now": "<tested> tested, <written> written". Do not split tested and written in this view. A slim donut or progress ring of available / total is welcome.
View 2 (click the headline to open): one horizontal stacked bar per module (18 bars), sorted by gap size, segments: supported before, tested, written, screen-only, open (open and screen-only in light neutral tones so the progress stands out), with a legend and numbers on hover or tap. Tested and written are separate segments here.
View 3 (click a module): a small panel with that module's numbers (total, before, tested, written, screen-only, open, failed) and the same words as above.
View 4: a line chart "Skills available over time" from history.json (one point per update; with one point, show it as a single dot with the date).
Also add a short note line at the bottom explaining "tested = loaded into Oracle and checked by a fresh Claude; written = skill written, live test pending".
Animate lightly (bars grow on load); no clutter; keep file size small.

CHECK YOUR OWN WORK (do all before you finish)
1. For every module: supported_before + (tested + written + screen_only + failed + open) = total; if not, find the cause and fix it, or flag the module in README.
2. The sum of missing tasks over all modules = the number of rows in gap_index.csv (935 at last count, plus any change); tested and written totals match gaps-filled\MODULE_RESULT files and the index's own counts.
3. Open index.html in a real browser (Playwright is installed: use a local file path, screenshot at desktop width and at phone width) and look at every view; fix overlapping text, empty charts, wrong numbers and unreadable colours. Save the two screenshots in dashboard\screenshots\.
4. Run update.py twice and confirm the history has one point for today, not two.
5. Scan the dashboard folder for environment names, server addresses, user names or tokens; there must be none.

Tell me in 8 lines or fewer: the headline numbers (total, before, available now, tested, written), the 3 modules with the most gaps still open, any module whose total was not found, and how to update.
Stop and delete every server and process you started. Leave nothing running.
