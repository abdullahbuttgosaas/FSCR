# FSCR gap filling dashboard (ERP and SCM)

1. **Update:** run `python dashboard\update.py` from the work folder (standard library, no arguments, no network), then deploy with `vercel --prod --yes` in this folder; full steps in `UPDATE_STEPS.md`. Live site: https://fscr-gap-dashboard.vercel.app (also `/story.html` and `/technical.html`). Only `index.html`, `story.html`, `technical.html`, `assets\` and `data\` are served (see `.vercelignore`). One update refreshes all three pages.
2. **Where numbers come from:** total per module = `Total Tasks` in `fscr-main\_fscr_all_module_counts\module_totals.csv` (FSCR catalog count); gaps and their status = rows of `gaps-filled\gap_index.csv`; the owned module names and order = `gaps-filled\gap_progress.tsv`; `MODULE_TRACKER.csv` and `MODULE_RESULT.md` of our own module folders are cross-checks only (colleague folders: the cards are the truth).

## Definitions (since 2026-12-02)

| Word on the pages | Data key | Meaning |
|---|---|---|
| Oracle-delivered skills | `oracle_delivered` | total tasks minus the module's rows in `gap_index.csv` (skills FSCR already had) |
| Gaps | `gaps` | rows in `gap_index.csv` |
| Gaps filled | `filled` | tested live + written. Both count as filled |
| Tested live | `tested` | status `tested` |
| Written | `written` | status `written` (old tracker words `skipped-unsafe`, `written-unsafe` too) |
| Remaining gaps | `remaining` | blocked + UI only + not yet worked |
| Blocked | `blocked` | status `failed` |
| UI only | `ui_only` | status `screen-only` |
| Remaining (not yet worked) | `not_worked` | status `open` or empty |
| Module completion | `completion_pct` | gaps filled / module gaps, whole number |
| Overall completion | `summary.completion_pct` | (Oracle-delivered + gaps filled) / total tasks, whole number |

The three headline bars (Oracle-delivered, gaps filled, remaining gaps) add up to the total tasks. Security is left out of every count (no gap rows; its 6 tasks all had skills). Rounding is half up. Display words are also in `data.json` → `labels`.

**Data file (`data\data.json`, `data\data.js` for double-click):** `summary` (the numbers above plus `share_pct` for the three bars), `modules` (one per module with the same keys and its own `projection`), `projection` (overall), `modules_with_projection`, `labels`, `updated`, `updated_text`, `checks`. `data.js` also holds `history`. The old keys `before`, `available`, `gain`, `missing`, `screen_only`, `failed`, `open` were renamed (see table) and are gone.

## Projection (computed in `update.py`)

- **History:** `data\history.json`, one point per day (`date`, `filled`, `tested`, `written`, `source`, `modules` = gaps filled per module). A second run on the same day replaces that day's point.
- **Window:** the snapshots of the last 7 days up to the last update (today: 25 Nov to 2 Dec, 7 snapshots; 29 Nov has none). If fewer days exist, the page says "Limited history".
- **Conservative** = the lowest daily pace between two snapshots in the window × 7 (never below zero; a gap of several days is spread over those days). **Likely** = the average daily pace over the window (increase / days) × 7. Both are capped at the number of gaps. Shown as "Projected by <date 7 days after the last update>: low to high gaps filled (overall completion at low to at high)".
- **Single projection (since 2026-12-03):** the page no longer shows a low-to-high range. `projection.expected` = gaps filled + average daily pace × share × 7, where share = `fillable_left` / `still_to_work`, `fillable_left` = remaining − the middle of `UI_ONLY_ESTIMATE` (175 today), `still_to_work` = remaining − UI only so far. `projection.eta` = last update + `fillable_left` / (average pace × share), rounded up. Module projections show `expected` = middle of their low and high. The low/high keys stay in the data.
- **Hand-set projection (4 Dec 2026):** the projection bullet on the first card comes from `dashboard\projection_override.json` (580 to 600 gaps filled by 10 Dec 2026, expected finish 21 Dec 2026, set by hand on 4 Dec 2026). `update.py` reads it when it exists and never overwrites it; remove or edit the file to go back to the computed projection. The file is public (it is deployed with the site): no names, tokens or environment details in it. Bullet text: "Projection: About N to M gaps filled by D. Expected finish: F, not counting UI-only tasks." (`projection.bullet`). The old `PROJECTION_OVERRIDE` constant and the "150 to 200" assumption text are gone from the pages.
- **Old ETA rule (replaced):** for the remaining gaps except UI only = last update + (remaining - UI only) / likely pace (rounded up), only when the pace is above zero. UI only is its own item: its count, its share of the remaining gaps and its count per module, no date or projection. Keys: `summary.eta_remaining`, `summary.ui_only_line`, `summary.ui_only_share_pct`, `summary.ui_only_modules` (name + count, modules with at least one, most first), `projection.eta`, `projection.eta_line`.
- **Per module:** same method on the module's own series, only when it has at least two snapshots with different values in the window; otherwise "no trend yet".
- Method note on the technical page: "Based on the average daily pace of the last N days; actual progress depends on owners' availability and environment access."

## Decisions (2026-12-02, practice lead asked for one very simple summary)

- **Headline replaced** by three vertical bars (blue, green, red) with number and share of total, then one line: overall completion and the ETA, then a separate UI only line. Colours are theme tokens `--c-blue/--c-green/--c-red/--c-grey` in `assets\site.css`, chosen saturated (night/dusk `#3b82f6 #22c55e #ef4444`, light `#1d6fe0 #16a34a #dc2626`) so they read on a projector and a phone; bar heights use one scale (tallest = 62% of the plot, room for the labels).
- **First card (since 2026-12-02, third change):** the three bars, each with its share of the total tasks in a small highlighted pill. Below them, in plain words: "Overall completion: N%" (Oracle-delivered skills plus gaps filled, out of the total), then three short lines: how many of the remaining gaps are identified so far as UI only (links to the UI only section), how many are still to be worked on (not sorted yet: some will be filled, some will turn out UI only), and the projection bullet (see Hand-set projection). No blocked, written or not-yet-worked breakdown on the dashboard.
- **Module view always shown:** one horizontal stacked bar per module in the same three colours (blue = Oracle-delivered skills, green = gaps filled, red = remaining gaps; the three add up to the module's total tasks, each bar is 100% of its own module), counts inside the segments when they fit, and at the end the module's gap completion % (gaps filled / module gaps). Highest gap completion first. A click opens the small panel under that row (total tasks, Oracle-delivered skills, gaps filled, remaining gaps, gap completion %, and the module projection). `update.py` checks that the module rows sum to the overall totals.
- **UI only section** "Tasks that need a consultant on screen": the current UI only count ("found so far"), a note that it is not final (the expected final number is no longer shown), the heading "UI only tasks by module" with a bar per module (only modules with at least one, most first) in violet (`--c-ui`), and a red "Critical" note that Claude cannot configure these tasks and a consultant must set each one up in the Oracle application. No percentage, no date. `update.py` checks the per-module counts sum to the overall UI only count.
- **"Remaining" has two levels.** The spec calls a task that has not been worked "Remaining" and also uses "Remaining gaps" for blocked + UI only + not worked. So the total is "Remaining gaps" everywhere and the not-worked part is "Remaining (not yet worked)" in the panel and the technical page.
- **Trend "Gaps filled over time"** was taken off the dashboard on 2026-12-03 (asked). `history.json` and the projection still use the daily points.
- **History rebuilt where possible.** `update.py` has a small `BACKFILL` list from `CHANGELOG.md`: 24 Nov (44 tested, 0 written; before the updater existed) and 28 Nov (177 tested, 19 written; a day the updater was not run). 29 Nov has no change-log line, so no point (nothing made up). The 28 Nov point lowers the conservative pace (14 a day over the weekend).
- **Per-module history** did not exist. Past points get per-module values from the date on each task card in `gap_index.csv` (filled tasks dated on or before that day); from today each run stores the live per-module counts. Card dates are when the work was done, the overall line is when the index was rebuilt, so on past days the module sums can differ a little from the overall point; the overall projection uses only the overall series. Today: 13 of 18 modules have a trend.
- **Story:** words and numbers only; slide 5 is now "Gaps filled" (ring: Oracle-delivered + gaps filled, badge = overall completion), slide 6 "Where we stand" shows the same three numbers and the projection. "open-source" was reworded so no "open" appears on any page.
- **Technical:** same sections with new labels; table columns Gaps, Filled, Tested live, Written, Blocked, UI only, Remaining, Completion; a new Projection section with the method note and one line per module. It states that tested live and written both count as filled.
- **Checks:** `update.py` checks the three bars add up to the total, filled + remaining = gaps for every module, the module % and the overall % formula, and still the catalog and tracker cross-checks; it exits 1 on any mismatch. `check_pages.py` (Playwright, 1440 and 390 px, all themes) checks every number against the data, sorting, the panel, the trend point count, one history point per day, the old words, overflow, links and console errors, and saves screenshots in `screenshots\`.

## Pages and look (from 2026-11-27, still true)

- Three pages share `assets\site.css` (three themes Night, Dusk, Light as colour tokens; moving background; top bar and theme picker) and `assets\site.js` (theme picker, background, data loading, count-up). Plain HTML, CSS, JavaScript and inline SVG: no CDN, no build step.
- The page reads `data\data.json` + `history.json` when hosted and `data\data.js` when opened by double-click (browsers block fetch on file pages).
- Story: self-playing slideshow (play/pause, back/next, arrow keys, swipe, `#1`–`#6`). Technical: steps for one gap, outcomes, kinds of work, module table, projection, definitions.
- Speed: no blur, backdrop-filter or SVG filters over moving parts; `python dashboard\perf_check.py dashboard` shows 60 frames a second on every page (checked 2026-12-02).
- Motion respects `prefers-reduced-motion`. No names of people; company name GoSaaS only.
