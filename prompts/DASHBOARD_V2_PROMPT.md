Model: Opus (data logic, projection and a polished page; Opus does all of it and costs less than Fable).

Update the FSCR progress dashboard in E:\GoSaaS\Configuration Automation v2.1\dashboard\ (index.html, story.html, technical.html, update.py, data\*, UPDATE_STEPS.md, README.md). Do every step yourself and do not ask me anything; decide by the rules below and write your reasons in README.md. No sign-in, no Oracle calls. No external CDN. The folder is public (hosted): no names of people, environments, users or servers. Never print or save tokens, secrets or server addresses. Do not commit or push.

WHY: my practice lead asked for one very simple summary: three bars, a completion percentage for every module, and a projection of how much will be done by next week. Keep everything simple, short and professional. Do not use casual or "normie" words.

DEFINITIONS (exactly these)
- Oracle-delivered skills = skills FSCR already had = supported_before (as today).
- Gaps filled = tested + written. Written skills count as filled. No footnote, no asterisk, no "pending" wording anywhere in the headline or the module percentages.
- Remaining gaps = every other missing task (failed, UI-only, and not yet addressed). The three bars add up to the total number of tasks.
- Module completion % = gaps filled / that module's missing tasks, rounded to a whole number. Overall completion % = (Oracle-delivered + gaps filled) / total tasks.
- Security stays out of every count.

WORDING (use everywhere on the three pages; the internal task cards are not touched)
- Replace "Skills before / Skills available now" with "Oracle-delivered skills / Gaps filled / Remaining gaps" in the headline. A task that has not been worked yet is "Remaining", never "open" or "not started". Failed = "Blocked", screen-only = "UI only", tested = "Tested live". Module status words (In progress / Not started) are not shown on the dashboard; show the completion % and the remaining count instead. Never write "complete" or "done" for a module.
- Short sentences, plain professional English, no jargon on the headline and story pages.

PAGES
1. index.html, headline view (replaces the current headline): exactly THREE vertical bars side by side: Oracle-delivered skills (BLUE), Gaps filled (GREEN), Remaining gaps (RED), each with its number and share of the total, a clear title ("FSCR gap filling: ERP and SCM") and "Last updated: <date>". Use clear blue, green and red that stay readable on a projector and on a phone. Under the bars one line: overall completion % and the projection line (see PROJECTION). Bars grow on load.
2. index.html, module view: one horizontal bar per module (18 bars) showing completion % (filled / gaps) with the % and "filled of gaps" on the bar, sorted highest completion first, GREEN for filled and a light grey for the rest; click a module for its small panel (gaps, filled, tested live, written, blocked, UI only, remaining, completion %). Keep the trend line "Gaps filled over time" from history.
3. story.html and technical.html: change only the words and numbers to match the definitions and wording above (the story's last scene uses the same three numbers; the technical page keeps its breakdown but with the new labels; it may show tested live and written separately, and must say that both count as filled). Keep their look, animation and navigation.

PROJECTION (computed in update.py from data\history.json; be honest, never invent)
- history.json holds one snapshot per day (date, gaps filled, tested, written). Use the daily increase in gaps filled over the last 7 days that exist (fewer if fewer exist; say so) to project the total gaps filled by the same weekday next week (7 days after the last update). Give two figures: conservative (the lowest daily pace seen in that window times 7, never below zero) and likely (the average pace times 7). Show them as a range: "Projected by <date>: <low> to <high> gaps filled (<overall completion % at low> to <% at high> overall completion)".
- Also give a per-module projection only if that module has at least two snapshots with different values; otherwise write "no trend yet" for that module. Put a one-line method note on the technical page ("Based on the average daily pace of the last N days; actual progress depends on owners' availability and environment access").
- Also give the date at which all remaining gaps would be filled at the likely pace, only if the pace is above zero; label it clearly as an estimate and as the earliest likely date.
- Write the projection into data\data.json and data.js so the slide deck can read it; history logic must keep one point per day (running update.py twice on one day replaces that day's snapshot). If history.json has no snapshot of the earlier days (the tool started late), rebuild what you can from CHANGELOG.md or gap_progress.tsv; if not possible, say "limited history" on the page and use what exists.

DATA: keep one command, "python dashboard\update.py", standard library only, reading gaps-filled\gap_index.csv and the module trackers/cards as it does today. Update UPDATE_STEPS.md and README.md for the new definitions, and keep the "update the dashboard" line in CLAUDE.md accurate.

CHECK YOUR OWN WORK
1. The three bars add up to the total task count; every module row: Oracle-delivered share is not shown, but filled + remaining = that module's gaps; the module percentages match the index; overall completion % = (Oracle-delivered + filled) / total.
2. Open all three pages in a real browser (Playwright is installed, local file paths) at desktop and phone width; check every view and fix overlap, clipping, unreadable colours and wrong numbers. Save screenshots in dashboard\screenshots\.
3. Check no old wording is left ("Skills before", "Skills available now", "open", "not started", "written, live test pending", "supported"): search the three pages and data labels.
4. Run update.py twice: one history point for today.
5. Scan the dashboard folder for names of people, environments, servers, users or tokens: none.
6. Deploy to the same Vercel project as before following UPDATE_STEPS.md and check the three live pages show the same numbers as the updater.

Tell me in 8 lines or fewer: the three numbers (Oracle-delivered, gaps filled, remaining), overall completion %, the projection range and date, the lowest and highest module completion, and how many modules have a per-module projection.

Stop and delete every server and process you started, and close any browser pane or deploy tab you opened (no Python left, port 8765 free).
