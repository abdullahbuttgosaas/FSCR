# Dashboard: how to update it (for Claude in any new chat)

When the user says **"update the dashboard"** (or "push the dashboard", "refresh the dashboard"), do every step below yourself. Do not hand steps back to the user. Keep them posted in one short line per step.

**Live site:** https://fscr-gap-dashboard.vercel.app (Vercel project `fscr-gap-dashboard`, deployed from this folder with the Vercel tool, no GitHub). Three pages, all from the same data file: `index.html` (Dashboard), `story.html` (How it works), `technical.html` (Technical details). One update refreshes all three.

## Steps

1. **Rebuild the gap index** (the counts come from the `STATUS.md` cards):
   run `python rebuild_index.py` inside `gaps-filled\`. Skip only if it was just run at "End session".
2. **Rebuild the dashboard data:** run `python dashboard\update.py` from the work folder.
   - It prints 5 lines: the three numbers (Oracle-delivered skills, gaps filled, remaining gaps), overall completion and lowest/highest module, the ETA line (with the UI only count and its share of the remaining gaps), and the checks. The last line must say `all checks passed`.
   - It keeps one history point per day (a second run on the same day replaces that day's point) and writes the projection into `data\data.json` and `data\data.js`.
   - If it lists a mismatch (exit code 1), find the cause in the source files, fix it, and run it again. Do not deploy wrong numbers.
3. **Deploy:** run `vercel --prod --yes` inside `dashboard\`, in a Terminal tab the user can see (not a hidden shell; it takes about 10 seconds). Close the tab when it is done.
   - If it says you are not signed in: run `vercel login` in a visible tab and ask the user to finish the sign-in in the browser. Only they can do that.
4. **Check all three pages:** run `python dashboard\check_pages.py https://fscr-gap-dashboard.vercel.app dashboard\screenshots live-` (Playwright). It must end with `ALL CHECKS PASSED` and print the same three numbers and projection as `update.py`.
5. **Tell the user** in 3 lines: Oracle-delivered skills, gaps filled, remaining gaps, overall completion %, the ETA date, the UI only count, and the link.

## Rules

- `dashboard\.env.local` holds a Vercel token. Never print it, open it in chat, commit it or upload it. `.vercelignore` and `.gitignore` already keep it out.
- `.vercelignore` keeps `update.py`, `README.md`, `UPDATE_STEPS.md`, `check_pages.py`, `perf_check.py`, `screenshots` and token files off the live site. Only `index.html`, `story.html`, `technical.html`, `assets\` and `data\` are served.
- The dashboard folder must hold no secrets and no names of people, environments, servers or users.
- Do not connect the project to GitHub (Vercel offers it; say no). Do not push to GitHub.
- Words on the three pages (definitions in `README.md`): "Oracle-delivered skills", "Gaps filled" (= tested live + written; both count as filled, no footnote or "pending" wording), "Remaining gaps" (= blocked + UI only + not yet worked). Status words: "Tested live", "Written", "Blocked", "UI only", "Remaining". Never "Skills before", "Skills available now", "open", "not started", "screen-only", "failed", "supported" or "pending". Never call a module "complete" or "done"; show its completion % and remaining count. `check_pages.py` fails if any of these words appear.
- The headline is exactly three vertical bars (blue, green, red, theme tokens `--c-blue`, `--c-green`, `--c-red` in `assets\site.css`), each with its share of the total in a small highlighted pill; below them "Overall completion: N%", then three short lines: UI only identified so far, the rest still to be worked on, and the projection ("about N gaps filled by date", and the expected finish date, not counting UI-only tasks; hand-set in `projection_override.json`). There is no trend graph on the dashboard (removed 2026-12-03). Dashboard and story pages never show blocked, written or not-yet-worked breakdowns; the technical page keeps its table and definitions. Module bars: one stacked bar per module (blue = Oracle-delivered, green = filled, red = remaining), gap completion % at the end, highest first. A click on a module shows total tasks, Oracle-delivered skills, gaps filled, remaining gaps and gap completion. Then the section "Tasks that need a consultant on screen" (UI only count found so far, a "Current count" note (no final number), per-module bars in violet, a red "Critical" note; no percentage, no date).
- Story and technical pages: company name GoSaaS only, no names of people. Links between pages stay relative. All three pages share three colour themes (Night default, Dusk, Light). The story page is a self-playing slideshow (no scrolling); its last slide shows the same three numbers. Keep it fast: no blur, backdrop-filter or SVG filters over moving parts (check with `python dashboard\perf_check.py dashboard`, aim for 60 frames a second).
- The projection bullet on the overview card comes from `dashboard\projection_override.json` (set by hand on 4 Dec 2026). To go back to the computed projection, remove or edit that file. `update.py` never overwrites it.
- `dashboard\projection_override.json` is public: it is deployed with the site, so keep names, tokens and environment details out of it.
- Optional: a private copy also exists at https://claude.ai/artifact/CeSNAZoWBhF42ifo1pheBH. Update it only if asked.
