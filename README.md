# FSCR with filled gaps

**FSCR** is Oracle's toolkit of AI skills that set up Oracle Fusion Cloud (ERP and SCM) tasks.
Out of the box it has a skill for 391 of the 1,326 tasks in our 18 modules. The other 935 tasks were "gaps".
The **gaps-filled** skills add a skill for most of those gaps, each with a STATUS card and test evidence.
Use both together, just like normal FSCR.

Start with **INDEX.md** (people) or **index.json** (AI agents). It lists every task and says if it can work.

## Folder map

| Folder or file | What it is |
|---|---|
| `INDEX.md`, `index.json` | the task index: every task, can work or not, link to the skill or the reason. Generated, do not edit |
| `AGENTS.md`, `CLAUDE.md` | rules for any AI agent working in this folder |
| `gaps-filled/` | our filled gaps: one folder per module, one folder per task (`SKILL.md`, `STATUS.md` card, `scripts/`), `evidence/` per module, `rebuild_index.py` |
| `fscr-main/fscr-module-test-pack/` | the Oracle FSCR pack (Oracle skills under `pillars/`) plus our test kit. Zip: `fscr-main/fscr-module-test-pack_v3.zip` |
| `fscr-main/` (other folders) | run reports, specs, task counts and the scope map the index is built from |
| `_patches/` | one fix to an Oracle file and the sign-in config template (`fusionEnv.properties.example`) |
| `prompts/` | the team's prompts for filling gaps and updating tables (see `prompts/README.md`) |
| `drive_top_level/` | copies of README.md and INDEX.md for the top FSCR folder on Drive |
| `dashboard/` | progress dashboard (team use) |
| `Configuration Automation/` | a separate tool (Order Management setup from one workbook) |
| `CONTEXT.md`, `CHANGELOG.md` and other `.md` files at the top | team working notes |

On Drive the top FSCR folder holds `Pack/` (the pack zip), `Sign-in/`, `Evidence/` and `gaps-filled/`. Unzip the pack zip inside `Pack/` before you use Oracle skills there.

## How to use

1. Open this folder in your AI agent (Claude Code, Claude Desktop, Codex or another).
2. Ask for a task in plain words, for example "set up payment terms".
3. The agent finds the task in `index.json` / `INDEX.md` and uses the skill it points to.
4. It runs against YOUR OWN Oracle environment with YOUR OWN login.

## What you need

- Your own Oracle Fusion environment (a test environment) and your own login with setup roles.
- The FSCR sign-in config: copy `_patches/fusionEnv.properties.example` to `core/auth/fusionEnv.properties` inside the pack and fill it yourself. Variable names: `environment`, `restBaseUrl`, `clientId`, `redirectUrl`, `scope` and the `*_scope` lines. Never commit or share the filled file.
- Python 3.12 (standard library is enough for our scripts; on Windows set `PYTHONUTF8=1`).

## How to read the index

**CAN WORK: use the skill.**
- If it carries the caution "not tested, check the card first", the skill was written but never tested, because testing was unsafe (it would overwrite a record, change a shared setting that cannot be put back, use a permanent slot, or it needs real credentials). Read the card first.

**CANNOT WORK (yet):**
- **failed**: the card has the proven cause. Do not try blind.
- **screen-only**: no CSV package or REST route exists. Do it on the Oracle screen using the card's steps. These are listed under "Screen-only: to be done by a consultant".
- **open**: not filled yet. Use normal FSCR and tell the user.

`index.json` also has a `detail` field per task: `oracle-delivered`, `tested`, `written`, `failed`, `screen-only` or `open`.

## STATUS card

Each filled task has a `STATUS.md` card with these keys, in this order: `task_code, task_name, module, status (tested|written|failed|screen-only|open), filled_by, date, minutes_to_write, minutes_to_test, waiting_minutes, fresh_claude_pass, route, depends_on, test_records, notes`. Optional: `retest_after_wording_fix`.

For a screen-only task, once a consultant has done it on the Oracle screen, add this exact line to its card:

```
Screen done: yes
```

The index then shows the task as can work, with the note "done on the Oracle screen, follow the card steps".

## Add a new gap

1. Follow the sitting method (see `prompts/`): export the task read-only, write a generic `SKILL.md`.
2. Load ONE new test record with a prefix (`FSCRT_` or `GAPFILL_`) and read it back.
3. Write the `STATUS.md` card and save the evidence under the module's `evidence/` folder.
4. Rebuild the index: `python gaps-filled/rebuild_index.py`. Never edit `INDEX.md` or `index.json` by hand.
