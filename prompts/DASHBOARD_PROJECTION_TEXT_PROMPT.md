Model: Opus (small edit to data logic, checks and a deploy; Opus is enough and cheaper than Fable).

Work in my main work folder, E:\GoSaaS\Configuration Automation v2.1\dashboard\ (index.html, story.html, technical.html, data\data.json, data.js, history.json, update.py, UPDATE_STEPS.md, README.md). Do every step yourself, do not ask me anything, and be quick. Do NOT show me a preview: build, check, deploy. Read-only on Oracle: no sign-in, no Oracle calls. Plain HTML, CSS, vanilla JavaScript, no CDN. Never print or save tokens, secrets, server addresses, environment names or user names. The folder is public: no names of people. Do not commit or push.

CHANGE: the wording of the overview card under "Overall completion". The bullet list there must read exactly like this (keep the numbers for the first two bullets computed from the data as now; replace the third bullet and remove the small grey line under it):

- Overall completion: <overall %> (as now, with its sub-line "Oracle-delivered skills plus gaps filled, out of 1,326 tasks")
- Of the <remaining> remaining gaps, <UI only count> have been identified so far as UI only (see below).   [computed, link to the UI-only section as now]
- The other <remaining minus UI only> are still to be worked on.   [computed]
- Projection: About 580 to 600 gaps filled by 10 Dec 2026. Expected finish: 21 Dec 2026, not counting UI-only tasks.

Rules for the projection bullet:
1. Remove "(about 70% overall completion)" and remove the grey line "Assumes 150 to 200 gaps end up as UI only." Show no other projection numbers anywhere on the overview card.
2. These projection figures are set by hand, not computed. Put them in one small file, dashboard\projection_override.json, with the fields: gaps_low (580), gaps_high (600), gaps_by_date ("2026-12-10"), finish_date ("2026-12-21"), set_on ("2026-12-04"). update.py reads that file and uses it for the bullet when it exists; when it does not exist, update.py falls back to its own computed projection as before. Never overwrite the file. History logic stays as it is.
3. Show the dates written like "10 Dec 2026" and "21 Dec 2026".
4. story.html and technical.html: if they show the projection, the finish date or the "150 to 200" assumption anywhere, make them say the same as the overview card (same figures from the same file), or remove the assumption text. The UI-only section on index.html keeps its text, except remove the sentence about the final number being "around 150 to 200" if it is there (keep "More tasks will move into this group as the remaining gaps are checked.").
5. README.md and UPDATE_STEPS.md: add two lines saying that the projection bullet comes from projection_override.json (set by hand on 4 Dec 2026, remove or edit the file to go back to the computed projection) and that the file is public.

CHECKS AND DEPLOY
Run update.py twice (history keeps one point for today). Open index.html in a real browser (Playwright is installed) at desktop and phone width and check that the bullet reads exactly as above, nothing overlaps, and the numbers in the first two bullets match data.json. Check story.html and technical.html show no old projection text. Scan the folder for people's names, environment names, server addresses, user names or tokens: none allowed. Deploy to the same Vercel project following UPDATE_STEPS.md and check the live overview card shows the same text.

REPORT in 4 lines or fewer: the live address, the exact text of the projection bullet as shown live, and anything that still shows the old projection.

Stop and delete every server and process you started, and close any browser pane or deploy tab you opened (no Python left, port 8765 free).
