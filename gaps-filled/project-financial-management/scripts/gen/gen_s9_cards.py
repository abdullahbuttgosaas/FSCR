"""GoSaaS generator (offline). PFM sitting 9 (2026-12-05): writes STATUS.md, CHANGELOG.md and evidence txt files for the profile option tasks.
Input: results.json (made by hand from the fresh testers' reports):
  { "<folder>": {"status":"tested|failed", "fresh":"text for fresh_claude_pass", "fresh_records":"...", "notes":"extra notes", "tester_notes":"...", "wording":"fix text or ''",
                 "minutes_write":n,"minutes_test":n,"waiting":n}, ... }
Usage: python -I gen_s9_cards.py <GAPS dir> <WORK dir> <results.json>"""
import json
import re
import sys
from pathlib import Path

sys.argv += [] if len(sys.argv) > 3 else []
GAPS, WORK, RES = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
MOD = GAPS / "project-financial-management"
src = (MOD / "scripts" / "gen" / "gen_s9_skills.py").read_text(encoding="utf-8")
ns = {}
exec(src.split("HEAD = ")[0].replace("GAPS, WORK = Path(sys.argv[1]), Path(sys.argv[2])", "GAPS, WORK = Path('x'), Path('x')").replace(
    'VER = sys.argv[3] if len(sys.argv) > 3 else "1.0.0"', 'VER = "1"').replace("MOD = GAPS / ", "MOD = Path('x') / "), ns)
T = ns["T"]
res = json.load(open(RES, encoding="utf-8"))


def pid(run, name):
    f = WORK / "own" / run / f"{name}.out"
    m = re.search(r"Started setup task CSV import process: (\d+)", f.read_text(encoding="utf-8", errors="replace")) if f.exists() else None
    return m.group(1) if m else "n/a"


for t in T:
    folder, run, task, name, opt, app, kind, orig, alt, vh, short, batch = t
    r = res[folder]
    d = MOD / folder
    if kind == "SITE":
        own = f"own test-and-restore: change {orig} -> {alt} ProcessId {pid(run, 'import_change')}, restore ProcessId {pid(run, 'import_restore')}, REST proves both"
        route = "FSM CSV (FND profile package: option row from REST + one SITE value row), test-and-restore; REST profileOptions read-back"
        dep = f"profile option {opt} with a SITE value ({orig}); SITE level enabled and updatable"
        recs = f"no new record: SITE value of {opt} changed {orig} -> {alt} and restored (ProcessIds {pid(run, 'import_change')} / {pid(run, 'import_restore')}); fresh test: {r['fresh_records']}"
    else:
        own = f"own test: USER value {alt} for GAPFILL_AB_B11_U1, ProcessId {pid(run, 'import_result')}"
        route = "FSM CSV (FND profile package: option row from REST + one USER value row); REST userProfileOptionValues read-back"
        dep = f"profile option {opt} with USER level enabled and updatable; an own test user with no roles (SCIM id as LevelValue)"
        recs = f"USER value {alt} for GAPFILL_AB_B11_U1 (ProcessId {pid(run, 'import_result')}); fresh test: {r['fresh_records']}"
    notes = f"Batch {batch}. {own}. Fresh: {r['fresh']}. {r.get('notes', '')}".strip()
    card = [("task_code", task), ("task_name", name), ("module", "Project Financial Management"), ("status", r["status"]), ("filled_by", "AB"),
            ("date", "2026-12-05"), ("minutes_to_write", r["minutes_write"]), ("minutes_to_test", r["minutes_test"]), ("waiting_minutes", r["waiting"]),
            ("fresh_claude_pass", r["fresh"]), ("route", route), ("depends_on", dep), ("test_records", recs), ("notes", notes + (" Tester suggestions not applied: " + r["tester_notes"] if r.get("tester_notes") else ""))]
    (d / "STATUS.md").write_text("\n".join(f"{k}: {v}" for k, v in card) + "\n", encoding="utf-8", newline="\n")
    ver = (d / "SKILL.md").read_text(encoding="utf-8")
    vm = re.search(r'^version: "([^"]+)"', ver, re.M).group(1)
    ch = f"# Changelog: {name}\n\n## {vm} (2026-12-05, AB, batch {batch})\n- Written from the empty export of this task, REST and the live test. Own test: {own}.\n- Fresh tests: {r['fresh_records']}\n"
    if r.get("wording"):
        ch += f"- Wording fixed after a fresh tester: {r['wording']}\n"
    ch += f"- Tester notes: {r.get('tester_notes') or 'none'}\n"
    (d / "CHANGELOG.md").write_text(ch, encoding="utf-8", newline="\n")
    ev = MOD / "evidence" / f"batch-{batch}" / task
    ev.mkdir(parents=True, exist_ok=True)
    (ev / "01_missing.txt").write_text(f"task_code: {task}\ntask_name: {name}\nmodule: Project Financial Management\nlevel: route only\nstate before sitting 9: open (no skill, no STATUS card)\n", encoding="utf-8")
    (ev / "02_found.txt").write_text(f"Read-only export (--data), 2026-12-05: 3 files (FND_APP_PROFILE_OPTION, FND_APP_PROFILE_VALUE, ORA_FND_APP_PROFILE_OPTION_LEVEL), 0 rows each.\nOption read by REST: {opt}, application id {app}, SITE value {orig}; levels: {'USER and SITE' if kind == 'USER' else 'SITE only'} enabled and updatable.\n", encoding="utf-8")
    (ev / "03_skill.txt").write_text((d / "SKILL.md").read_text(encoding="utf-8"), encoding="utf-8")
    log = WORK / "own" / run
    tr = ""
    lf = WORK / (run + ".log")
    if lf.exists():
        keep = [l for l in lf.read_text(encoding="utf-8", errors="replace").splitlines()
                if re.match(r"(===|Started|Business object|A total|Total Objects|IMPORT:|SITE|USER|before \[|option row|TEST-AND|user values|ZIP written|hasMore|FND_APP|ORA_FND|parent row)", l)]
        tr = "\n".join(keep)
    (ev / "04_test_result.txt").write_text(f"Own test, {kind} level ({own}).\n\n{tr}\n", encoding="utf-8")
    (ev / "05_fresh_test.txt").write_text(f"Fresh test ({r['status']}): {r['fresh']}\nRecords / ProcessIds: {r['fresh_records']}\nTester notes: {r.get('tester_notes') or 'none'}\n", encoding="utf-8")
    print("cards+evidence", folder)
