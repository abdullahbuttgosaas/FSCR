"""Write the 5 evidence text files for one task (01_missing .. 05_fresh_test) and scan them.

Usage (from the pack root):
  python3 make_evidence.py --task-code CODE --batch 01 --skill-dir <task folder> --own-run <WORK task folder>
      [--fresh-run <WORK fresh run> ...] [--fresh-note "text"] [--written]
PNG is not used: the pack's CLAUDE.md allows only 4 images, made by make_images.py; evidence is .txt.
The scan refuses user names (from the export metadata), server addresses, environment names and tokens.
"""
import argparse
import csv
import glob
import io
import json
import os
import re
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.dirname(HERE)
PACK = os.path.dirname(os.path.dirname(MOD))
COMMON = os.path.join(PACK, "gaps-filled", "common-features", "scripts")


def secrets_from(zips):
    """Collect values that must never appear: SubmittedBy/CreatedBy values and environment prefixes."""
    bad = set()
    for z in zips:
        name = os.path.basename(z)
        if "_setup_task_csv_export_" in name:
            bad.add(name.split("_setup_task_csv_export_")[0])
        try:
            zf = zipfile.ZipFile(z)
        except Exception:
            continue
        for n in zf.namelist():
            txt = zf.read(n).decode("utf-8", "replace")
            if n.lower().endswith(".csv"):
                rows = list(csv.reader(io.StringIO(txt.lstrip("﻿"))))
                if rows:
                    for c in ("CreatedBy", "LastUpdatedBy"):
                        if c in rows[0]:
                            i = rows[0].index(c)
                            bad.update(r[i] for r in rows[1:] if len(r) > i and r[i])
            else:
                bad.update(re.findall(r"<(?:\w+:)?SubmittedBy>([^<]+)<", txt))
    return {b for b in bad if len(b) > 2}


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--task-code", required=True)
    ap.add_argument("--batch", required=True)
    ap.add_argument("--skill-dir", required=True)
    ap.add_argument("--own-run", required=True)
    ap.add_argument("--fresh-run", action="append", default=[])
    ap.add_argument("--fresh-note", default="")
    ap.add_argument("--written", action="store_true")
    a = ap.parse_args()
    out = os.path.join(MOD, "evidence", f"batch-{a.batch}", a.task_code)
    os.makedirs(out, exist_ok=True)
    gaps = {r["task_code"]: r for r in csv.DictReader(open(os.path.join(MOD, "my_gaps.csv"), encoding="utf-8"))}
    g = gaps.get(a.task_code, {})
    files = {}
    files["01_missing.txt"] = (f"Task {a.task_code} - {g.get('task_name','')}\nFSCR coverage level: {g.get('level','')}"
                               " (no FSCR skill or guide for this task; source: evidence coverage/scope files of the module test)\n")
    before = sorted(glob.glob(os.path.join(a.own_run, "before", "*.zip")))
    found = "Read-only FSM task export (file name withheld: it names the environment)\n"
    if before:
        found += run([sys.executable, "-I", os.path.join(COMMON, "inspect_export.py"), before[0]])
    files["02_found.txt"] = found
    files["03_skill.txt"] = open(os.path.join(a.skill_dir, "SKILL.md"), encoding="utf-8").read()
    if not a.written:
        res = ""
        for f in sorted(glob.glob(os.path.join(a.own_run, "run*", "import_result.json"))):
            d = json.load(open(f, encoding="utf-8"))
            res += json.dumps({k: d.get(k) for k in ("zip", "task_name", "status", "total", "loaded", "failed", "fsm_process_id")}) + "\n"
        cmp_ = os.path.join(a.own_run, "compare.txt")
        res += "\nBefore/after export compare:\n" + (open(cmp_).read() if os.path.exists(cmp_) else "(none)\n")
        files["04_test_result.txt"] = res
        fr = a.fresh_note + "\n"
        for r in a.fresh_run:
            for f in glob.glob(os.path.join(r, "import", "import_result.json")):
                d = json.load(open(f, encoding="utf-8"))
                fr += json.dumps({k: d.get(k) for k in ("zip", "status", "loaded", "failed", "fsm_process_id")}) + "\n"
            b = sorted(glob.glob(os.path.join(r, "before", "*.zip")))
            af = sorted(glob.glob(os.path.join(r, "after", "*.zip")))
            if b and af:
                fr += run([sys.executable, "-I", os.path.join(COMMON, "compare_fsm_exports.py"), "--before", b[0],
                           "--after", af[0], "--prefix", "FSCRT_"]).splitlines()[-1] + "\n"
        files["05_fresh_test.txt"] = fr
    zips = before + [z for r in a.fresh_run for z in glob.glob(os.path.join(r, "*", "*.zip"))]
    bad = secrets_from(zips)
    pat = re.compile(r"https?://|oraclecloud|Bearer |eyJ[A-Za-z0-9_-]{10,}|" + "|".join(map(re.escape, bad)) if bad else r"https?://|oraclecloud|Bearer |eyJ[A-Za-z0-9_-]{10,}")
    for n, t in files.items():
        t = re.sub(r"(CreatedBy|LastUpdatedBy)'?: '?[^,'}]*", r"\1: <hidden>", t)
        hits = pat.findall(t)
        if hits:
            sys.exit(f"SCAN FAILED in {n}: {len(hits)} hit(s); nothing written for it")
        open(os.path.join(out, n), "w", encoding="utf-8").write(t)
    print("evidence:", out, sorted(files), "scan clean")


if __name__ == "__main__":
    main()
