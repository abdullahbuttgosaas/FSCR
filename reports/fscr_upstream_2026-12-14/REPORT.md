# Official FSCR repo vs our copy (2026-12-14)

| Start | Finish | Minutes |
|---|---|---:|
| 2026-12-14 | 2026-12-14 | ~15 |

Read only. Nothing signed in, nothing changed in our FSCR copies.

## Where we stand
- Our copy: `fscr-official-clone\` and `fscr-main\fscr-main\` = oracle/fscr commit `2801695` "FSCR 26D Release" (the FIRST commit).
- Official repo (`oracle/Fusion-Setup-Configuration-Registry`, same history, renamed): 6 newer updates, latest `7cc94a6` (7 Dec 2026): 6 Nov, 10 Nov, 13 Nov, 20 Nov, 4 Dec, 7 Dec.
- Size of change: 2,893 files (2,073 added, 805 changed, 5 deleted, 10 renamed). ERP 1,595 new files, SCM 238, CX 117.

## Skills
- SKILL.md files: 1,124 -> 1,309. Task codes with a skill (frontmatter `task_code`): 699 -> 855 (+156, none lost).
- **137 of our 935 gaps now have an Oracle skill** (`overlap.csv`):
  - by our status: 112 tested, 6 written, 6 failed, 3 screen-only, 10 open
  - by module: PFM 36, Receivables 29, Payables 20, Expenses 10, Inventory 9, GL 8, Purchasing 8, Common Features 4, Fixed Assets 4, Procurement 3, Cash 2, Cost, Manufacturing, Revenue, Supply Planning 1 each
  - Oracle route: 118 FSM CSV, 14 REST, 2 ESS, 3 none/manual
- 19 new Oracle skills are for tasks outside our gap list.
- 25 overlaps where Oracle now has a skill and we are NOT tested (worth a look first): see `overlap.csv` rows with `our_status` not `tested`.

## Catalog
- Effective task list: 2,616 -> 2,558 (11 added, all CUSTOM_ tasks; 69 removed). Release list unchanged (2,501).
- 57 of our gaps left the effective list (Inventory 34, Cost 23; 53 of them tested by us). All 57 are still in the release list: dropped from the effective view, not deleted (`gone.csv`).

## Framework (what our skills use)
- Sign-in (`core/auth/fusion-oauth-authentication`): unchanged.
- Task export/import scripts (`shared/setup-export/task-level-export`, `get_setup_task_csv_*_result.py`): still there, changed (export paths, result fetch).
- New: `core/validation` (validation reports), SVF validation framework docs, `SKILLS_TAXONOMY.md`, new schemas, data-loader processing limits.

## What it means (not decided)
- Dashboard "Oracle-delivered" (391) would rise by about 137, and our "gaps filled" fall by the same, if we re-base on the new repo.
- Our tested skills are still valid proof; for the 112 overlaps Oracle's skill and ours can be compared later.
- Updating `fscr-official-clone` needs care: it has local filled config files and an untracked project folder.
