Model: Opus (data logic, design and a deploy; Opus is enough and cheaper than Fable).

Work in my main work folder, E:\GoSaaS\Configuration Automation v2.1\dashboard\ (index.html, story.html, technical.html, data\data.json, data.js, history.json, update.py, UPDATE_STEPS.md, README.md). Do every step yourself, do not ask me anything, and be quick. Do NOT show me a preview first: build, check, deploy. Read-only on Oracle: no sign-in, no Oracle calls. Plain HTML, CSS, vanilla JavaScript and inline SVG, no CDN. Never print or save tokens, secrets, server addresses, environment names or user names. The folder is public: no names of people. Do not commit or push.

CHANGES TO index.html (and the data behind it)

1. KEEP the main three-bar graph exactly as it is: Oracle-delivered (blue), Gaps filled (green), Remaining (red).

2. HIGHLIGHT THE PERCENTAGE. In the first (overview) card, make the overall completion percentage the hero: very large, bold, with a short label "overall completion", with a thin progress ring or bar beside it. The projection and ETA stay below it, smaller.

3. MODULE-WISE GRAPH, same three colours. Replace the current module bars with one horizontal stacked bar per module, using the same blue / green / red:
   - blue = skills Oracle delivered for that module (skills before),
   - green = gaps filled (tested + written),
   - red = remaining.
   The three parts add up to the module's total tasks (as in the index). Show the module's completion % at the end of each bar (filled plus Oracle-delivered out of total? NO: keep the existing module rule, completion = filled / the module's gaps, and label it "gap completion"). Sort the same way as now, small count labels inside the segments if they fit, a clear legend, readable on a phone. Modules with no gaps are left out as before. Compute the per-module numbers in update.py from the same files as now; the per-module rows must sum to the overall totals.

4. NEW SECTION after the module-wise one: "UI only" (the screen-only tasks). Title: "Tasks that need a consultant on screen". Text, in simple professional words, about two sentences: these tasks can only be done on the Oracle screen; neither FSCR nor Oracle's documentation gives Claude enough to do them by itself, so they need hands-on help from consultants. Then:
   - A big number: the current screen-only count (98 at last count; compute it, never hard-code), and its share of the remaining tasks.
   - A graph in the same style as the others: an overall bar (UI only vs the rest of the remaining tasks) and a module-wise horizontal bar chart of the screen-only count per module (only modules with at least one), sorted from most to fewest, with the numbers on the bars. Use one calm colour family distinct from the blue/green/red (for example a soft amber or purple) so it is clearly a separate group.
   - No dates, no projection for this section.

5. ETA AND WORDING (this replaces the ETA part of ETA_AND_SLIDE_PROMPT.md; do not run that file):
   - The ETA ("earliest likely date") covers every remaining task EXCEPT the UI-only ones: remaining minus UI-only, computed from the pace in history.json the same way as now. The UI-only section has no date.
   - Remove every mention of "Blocked", "failed" or "written but not tested" and any breakdown of the remaining gaps from the overview and the ETA. Keep only the words used above. (technical.html may keep its definitions and its per-module table.)

6. story.html and technical.html: keep working, same numbers, and make sure nothing contradicts the new wording (no "Blocked", ETA wording consistent). Add a link from the new section to technical.html if natural. Keep the top navigation.

DATA, CHECKS, DEPLOY
- Everything reads from data.json / data.js so numbers never disagree. Update README.md and UPDATE_STEPS.md only where they describe the changed parts. "python dashboard\update.py" stays one command and the history logic stays as it is.
- Run update.py twice (history keeps one point for today). Open all three pages in a real browser (Playwright is installed) at desktop and phone width, check the new module graph, the hero percentage and the UI-only section for overlap, clipped text, wrong numbers and unreadable colours; fix what you find. Screenshots go to dashboard\screenshots\.
- Check: module rows sum to the totals; UI-only per-module counts sum to the overall UI-only number; every page link works.
- Scan the dashboard folder for people's names, environment names, server addresses, user names or tokens: none allowed.
- Deploy to the same Vercel project following UPDATE_STEPS.md and check that the live pages show the same numbers.

REPORT in 5 lines or fewer: the live address, the headline numbers (Oracle-delivered, filled, remaining, overall %), the UI-only count, the ETA date, and anything you could not compute.

Stop and delete every server and process you started, and close any browser pane or deploy tab you opened (no Python left, port 8765 free).
