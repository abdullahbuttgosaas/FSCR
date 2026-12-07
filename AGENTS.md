# Rules for AI agents (Claude, Codex and others)

This folder is Oracle FSCR plus our filled gaps. Follow these rules in this order.

1. **Look the task up first** in `index.json` (or `INDEX.md`). Match on `task` or `task_code`.
2. **If `can_work` is true, use the skill** at `skill` (paths are relative to this folder).
   - If `note` says "not tested, check the card first", read the `card` before you run anything.
   - If `note` says "done on the Oracle screen, follow the card steps", there is no skill: follow the card.
   **If `can_work` is false, read the `note` and do not try blind:**
   - `failed`: the card has the proven cause. Tell the user; do not repeat the failed tries.
   - `screen-only`: no CSV package or REST route exists. Give the user the card's steps for the Oracle screen.
   - `open`: not filled yet. Use normal FSCR and tell the user it is not filled yet.
3. **Never print secrets or environment details**: no tokens, passwords, client IDs, server addresses, environment names or user names, in chat or in files. Use placeholders like `<YOUR_ORACLE_ENVIRONMENT>`.
4. **Safe changes only**: use a test environment only; put a prefix (`FSCRT_` or `GAPFILL_`) on any record you create; never delete anything.
5. **After a change, rebuild the index** with `python gaps-filled/rebuild_index.py`. Never edit `INDEX.md`, `index.json` or `gaps-filled/gap_index.csv` by hand.

## How to read the index

**CAN WORK: use the skill.** If it carries the caution "not tested", it was written but never tested because testing was unsafe (it would overwrite a record, change a shared setting that cannot be put back, use a permanent slot, or it needs real credentials). Read the card first.

**CANNOT WORK (yet):** failed (the card has the proven cause, do not try blind), screen-only (no CSV package or REST route exists; do it on the Oracle screen using the card's steps), or open (not filled yet; use normal FSCR and tell the user).

The Oracle skills live in `fscr-main/fscr-module-test-pack/`. If its `pillars/` folder is missing, unzip `fscr-main/fscr-module-test-pack_v3.zip` into `fscr-main/`. The pack's own `AGENTS.md` explains how FSCR signs in and runs.
