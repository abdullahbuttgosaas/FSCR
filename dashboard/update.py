"""Rebuild the FSCR gap-filling dashboard data.

Run from anywhere:  python dashboard\\update.py
Reads (read only):
  gaps-filled/gap_index.csv                         one row per missing task (status, module, date)
  gaps-filled/gap_progress.tsv                      the 19 owned module names, in tracker order
  gaps-filled/<module>/MODULE_TRACKER.csv           cross-check only
  gaps-filled/<module>/MODULE_RESULT.md             cross-check only
  fscr-main/_fscr_all_module_counts/module_totals.csv   total tasks per module (FSCR catalog)
Writes: dashboard/data/data.json, data.js, history.json
Standard library only. No network.

Definitions (see README.md):
  oracle_delivered = total - gaps (skills FSCR already had)
  filled           = tested + written            (both count as filled)
  remaining        = blocked + ui_only + not_worked
  projection       = one expected number: average pace x share of the unsorted gaps expected to be fillable
  eta              = date to fill remaining - (middle of UI_ONLY_ESTIMATE); UI only has no date
  ui_only_modules  = UI only count per module (modules with at least one), most first
  completion_pct   = filled / gaps (module), (oracle_delivered + filled) / total (overall)
"""
import csv
import datetime
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GAPS = os.path.join(ROOT, "gaps-filled")
INDEX = os.path.join(GAPS, "gap_index.csv")
PROGRESS = os.path.join(GAPS, "gap_progress.tsv")
TOTALS = os.path.join(ROOT, "fscr-main", "_fscr_all_module_counts", "module_totals.csv")
OUT = os.path.join(HERE, "data")

# index status -> dashboard key
STATUS_MAP = {
    "tested": "tested",
    "written": "written",
    "skipped-unsafe": "written",
    "written-unsafe": "written",
    "screen-only": "ui_only",
    "failed": "blocked",
    "open": "not_worked",
    "": "not_worked",
}
SEGMENTS = ["tested", "written", "blocked", "ui_only", "not_worked"]
FILLED = ("tested", "written")
LEFT_OUT = {"Security"}  # no gap rows; kept out of every count
WINDOW_DAYS = 7          # projection window and horizon
# Expected final number of UI only tasks once every gap has been checked (team estimate, 2026-12-02).
# Shown next to the current count; change it here when the estimate changes.
UI_ONLY_ESTIMATE = {"low": 150, "high": 200}
# Projection set by hand: dashboard/projection_override.json (public file, never overwritten by this script).
# Fields: gaps_low, gaps_high, gaps_by_date, finish_date, set_on. When the file exists it is used for the
# projection bullet and the chart; delete or edit it to go back to the computed projection.
PROJECTION_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "projection_override.json")


def load_projection_override():
    if not os.path.exists(PROJECTION_FILE):
        return None
    with open(PROJECTION_FILE, encoding="utf-8") as f:
        o = json.load(f)
    need = ("gaps_low", "gaps_high", "gaps_by_date", "finish_date")
    return o if all(k in o for k in need) else None


LABELS = {
    "oracle_delivered": "Oracle-delivered skills",
    "filled": "Gaps filled",
    "remaining": "Remaining gaps",
    "tested": "Tested live",
    "written": "Written",
    "blocked": "Blocked",
    "ui_only": "UI only",
    "not_worked": "Remaining (not yet worked)",
    "gaps": "Gaps",
    "total": "Total tasks",
    "completion_pct": "Completion",
}

# Days before the updater kept a snapshot for, or days it missed, rebuilt from the last
# "index rebuilt (N tested, M written ...)" figure of that day in CHANGELOG.md (whole index).
#   2026-11-24: "44 gaps tested, 0 failed" (batch 4 line; nothing written yet)
#   2026-11-28: "index rebuilt (177 tested, 19 written, 58 screen-only of 935)" (Sourcing sitting 3)
# 2026-11-29 has no CHANGELOG line, so it has no snapshot (nothing is made up).
BACKFILL = [
    {"date": "2026-11-24", "tested": 44, "written": 0, "source": "CHANGELOG.md"},
    {"date": "2026-11-28", "tested": 177, "written": 19, "source": "CHANGELOG.md"},
]


def rnd(x):
    """Round half up to a whole number (Python's round() rounds half to even)."""
    return int(math.floor(x + 0.5))


def pct(a, b):
    return rnd(100.0 * a / b) if b else 0


def dget(s):
    return datetime.date.fromisoformat(s)


def nice(d):
    """2 Dec 2026"""
    if isinstance(d, str):
        d = dget(d)
    return f"{d.day} {d.strftime('%b %Y')}"


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def owned_modules():
    """The 19 owned modules, in tracker order, from gap_progress.tsv."""
    with open(PROGRESS, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    return [r["Module"].strip() for r in rows if not r["Module"].startswith("All ")]


def catalog_totals():
    out = {}
    for r in read_csv(TOTALS):
        out[r["Module"].strip()] = {
            "pillar": r["Pillar"].strip(),
            "total": int(r["Total Tasks"]),
            "catalog_missing": int(r["Missing (b+c)"]),
        }
    return out


def tracker_counts():
    """Counts from each module's MODULE_TRACKER.csv and MODULE_RESULT.md (cross-check)."""
    trackers, results = {}, {}
    for d in sorted(os.listdir(GAPS)):
        p = os.path.join(GAPS, d)
        if not os.path.isdir(p) or d.startswith("_"):
            continue
        t = os.path.join(p, "MODULE_TRACKER.csv")
        if os.path.isfile(t):
            c = {k: 0 for k in SEGMENTS}
            for r in read_csv(t):
                c[STATUS_MAP.get(r.get("status", "").strip().lower(), "not_worked")] += 1
            trackers[d] = c
        m = os.path.join(p, "MODULE_RESULT.md")
        if os.path.isfile(m):
            with open(m, encoding="utf-8") as f:
                text = f.read()
            part = text.split("Cumulative counts", 1)[-1]
            tested = re.search(r"^\|\s*tested\s*\|\s*(\d+)", part, re.M)
            written = re.findall(r"^\|\s*written[^|]*\|\s*(\d+)", part.split("\n## ", 1)[0], re.M)
            if tested:
                results[d] = {"tested": int(tested.group(1)),
                              "written": sum(int(x) for x in written)}
    return trackers, results


def parse_date(s):
    """Card dates are ISO (yyyy-mm-dd) or dd/mm/yyyy; anything else -> None."""
    s = (s or "").strip()[:10]
    try:
        return datetime.date.fromisoformat(s)
    except ValueError:
        pass
    m = re.match(r"(\d{1,2})/(\d{1,2})/(\d{4})$", s)
    if m:
        try:
            return datetime.date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
        except ValueError:
            return None
    return None


def project(series, cap, window=WINDOW_DAYS):
    """series: sorted [(date, value)]. Uses the snapshots of the last `window` days up to the
    last one. Returns None when fewer than two snapshots or no change in the window."""
    if not series:
        return None
    last_d, last_v = series[-1]
    start = last_d - datetime.timedelta(days=window)
    pts = [(d, v) for d, v in series if d >= start]
    if len(pts) < 2 or len({v for _, v in pts}) < 2:
        return None
    paces = [(v2 - v1) / (d2 - d1).days for (d1, v1), (d2, v2) in zip(pts, pts[1:])]
    span = (last_d - pts[0][0]).days
    avg = (last_v - pts[0][1]) / span
    low_pace, high_pace = max(0.0, min(paces)), max(0.0, avg)
    low = min(cap, last_v + int(math.floor(low_pace * window)))
    high = min(cap, last_v + rnd(high_pace * window))
    days = {pts[0][0] + datetime.timedelta(days=i) for i in range(span + 1)}
    missing_days = sorted(days - {d for d, _ in pts})
    return {
        "from": pts[0][0].isoformat(), "to": last_d.isoformat(),
        "by": (last_d + datetime.timedelta(days=window)).isoformat(),
        "snapshots": len(pts), "days": span,
        "days_without_snapshot": [d.isoformat() for d in missing_days],
        "pace_low_per_day": round(low_pace, 2), "pace_avg_per_day": round(avg, 2),
        "low": low, "high": high,
    }


def main():
    today = datetime.date.today()
    today_s = today.isoformat()
    rows = read_csv(INDEX)
    totals = catalog_totals()
    names = owned_modules()
    trackers, results = tracker_counts()

    per = {n: {k: 0 for k in SEGMENTS} for n in names}
    filled_dates = {}  # module -> [date of each filled task]
    unknown_status = undated = 0
    for r in rows:
        mod = r["module"].strip()
        st = r["status"].strip().lower()
        if st not in STATUS_MAP:
            unknown_status += 1
        k = STATUS_MAP.get(st, "not_worked")
        per.setdefault(mod, {x: 0 for x in SEGMENTS})[k] += 1
        if k in FILLED:
            d = parse_date(r.get("date"))
            if d is None:
                undated += 1
                d = today
            filled_dates.setdefault(mod, []).append(min(d, today))

    modules, notes = [], []
    for n in names:
        c = per.get(n, {k: 0 for k in SEGMENTS})
        gaps = sum(c.values())
        t = totals.get(n)
        filled = c["tested"] + c["written"]
        remaining = c["blocked"] + c["ui_only"] + c["not_worked"]
        m = {"name": n, "pillar": t["pillar"] if t else "", "gaps": gaps, **c,
             "filled": filled, "remaining": remaining, "completion_pct": pct(filled, gaps)}
        if t is None:
            m.update(total=None, oracle_delivered=None, check="total not found")
            notes.append(f"{n}: total not found")
        else:
            od = t["total"] - gaps
            m.update(total=t["total"], oracle_delivered=od)
            ok = od >= 0 and gaps == t["catalog_missing"] and filled + remaining == gaps
            m["check"] = "ok" if ok else f"index has {gaps} gaps, catalog says {t['catalog_missing']}"
            if not ok:
                notes.append(f"{n}: {m['check']}")
        m["in_charts"] = n not in LEFT_OUT and gaps > 0
        modules.append(m)

    # cross-check our own module folders only (colleague folders: the cards are the truth)
    folder_of = {"common-features": "Common Features", "procurement": "Procurement"}
    for d, c in trackers.items():
        n = folder_of.get(d)
        if n and n in per:
            for k in SEGMENTS:
                if per[n][k] != c[k]:
                    notes.append(f"{n}: tracker {k} {c[k]} vs index {per[n][k]}")
    for d, c in results.items():
        n = folder_of.get(d)
        if n and n in per:
            if per[n]["tested"] != c["tested"] or per[n]["written"] != c["written"]:
                notes.append(f"{n}: MODULE_RESULT tested/written {c['tested']}/{c['written']}"
                             f" vs index {per[n]['tested']}/{per[n]['written']}")
    extra = sorted(set(per) - set(names))
    if extra:
        notes.append("modules in index but not owned: " + ", ".join(extra))
    if unknown_status:
        notes.append(f"{unknown_status} rows with an unknown status, counted as remaining")
    if undated:
        notes.append(f"{undated} filled rows without a readable date (trend counts them today)")

    shown = [m for m in modules if m["in_charts"] and m["total"] is not None]
    S = lambda k: sum(m[k] for m in shown)
    summary = {k: S(k) for k in ["total", "oracle_delivered", "gaps", "filled", "remaining"] + SEGMENTS}
    summary["completion_pct"] = pct(summary["oracle_delivered"] + summary["filled"], summary["total"])
    summary["share_pct"] = {k: pct(summary[k], summary["total"])
                            for k in ["oracle_delivered", "filled", "remaining"]}
    summary["index_rows"] = len(rows)
    summary["eta_remaining"] = summary["remaining"] - summary["ui_only"]
    summary["ui_only_line"] = ("UI only tasks need a consultant on the Oracle screen and have no date; "
                               "the count will grow as more tasks are checked")
    summary["ui_only_estimate"] = UI_ONLY_ESTIMATE
    summary["still_to_work"] = summary["remaining"] - summary["ui_only"]   # not sorted yet
    ui_final = max(summary["ui_only"], rnd((UI_ONLY_ESTIMATE["low"] + UI_ONLY_ESTIMATE["high"]) / 2))
    summary["ui_only_final_mid"] = ui_final
    # gaps Claude is expected to fill, if the UI only total ends at the middle of the estimate
    summary["fillable_left"] = max(0, summary["remaining"] - ui_final)
    summary["fillable_max_low"] = summary["gaps"] - UI_ONLY_ESTIMATE["high"]
    summary["fillable_max_high"] = summary["gaps"] - UI_ONLY_ESTIMATE["low"]
    # UI only (screen-only) tasks: share of the remaining gaps and count per module, most first
    summary["ui_only_share_pct"] = pct(summary["ui_only"], summary["remaining"])
    summary["ui_only_modules"] = [{"name": m["name"], "ui_only": m["ui_only"]} for m in
                                  sorted(shown, key=lambda m: (-m["ui_only"], m["name"])) if m["ui_only"] > 0]

    # own checks: three bars = total; filled + remaining = gaps; module % match; overall % formula
    s = summary
    if s["oracle_delivered"] + s["filled"] + s["remaining"] != s["total"]:
        notes.append("three bars do not add up to the total")
    if s["filled"] + s["remaining"] != s["gaps"]:
        notes.append("filled + remaining is not the number of gaps")
    for k in ["oracle_delivered", "filled", "remaining", "total"]:
        if sum(m[k] for m in shown) != s[k]:
            notes.append(f"module rows do not sum to the overall {k}")
    if sum(x["ui_only"] for x in s["ui_only_modules"]) != s["ui_only"]:
        notes.append("UI only per module does not sum to the overall UI only count")
    for m in shown:
        if m["oracle_delivered"] + m["filled"] + m["remaining"] != m["total"]:
            notes.append(f"{m['name']}: Oracle-delivered + filled + remaining is not the module total")
        if m["filled"] + m["remaining"] != m["gaps"] or m["completion_pct"] != pct(m["filled"], m["gaps"]):
            notes.append(f"{m['name']}: filled + remaining or completion % wrong")
    if sum(per[n][k] for n in per for k in SEGMENTS) != len(rows):
        notes.append("index rows not all counted")

    # ---- history: one snapshot per day (today's is replaced on a second run) ----
    os.makedirs(OUT, exist_ok=True)
    hist_path = os.path.join(OUT, "history.json")
    history = []
    if os.path.isfile(hist_path):
        try:
            with open(hist_path, encoding="utf-8") as f:
                history = json.load(f)
        except (ValueError, OSError):
            history = []
    by_date = {}
    for h in history:
        if h.get("date") and h["date"] != today_s:
            h = dict(h)
            h.pop("skills_available", None)  # old field (before + filled); not used any more
            h["filled"] = h.get("tested", 0) + h.get("written", 0)
            h.setdefault("source", "update.py")
            by_date[h["date"]] = h
    for b in BACKFILL:
        if b["date"] not in by_date and b["date"] != today_s:
            by_date[b["date"]] = dict(b, filled=b["tested"] + b["written"])
    shown_names = [m["name"] for m in shown]
    for d, h in by_date.items():
        if "modules" not in h:  # per-module values rebuilt from the task dates in gap_index.csv
            dd = dget(d)
            h["modules"] = {n: sum(1 for x in filled_dates.get(n, []) if x <= dd) for n in shown_names}
            h["modules_source"] = "task dates in gap_index.csv"
    by_date[today_s] = {"date": today_s, "filled": s["filled"], "tested": s["tested"],
                        "written": s["written"], "source": "update.py",
                        "modules": {m["name"]: m["filled"] for m in shown},
                        "modules_source": "gap_index.csv"}
    history = [by_date[d] for d in sorted(by_date)]

    # ---- projection ----
    series = [(dget(h["date"]), h["filled"]) for h in history]
    pj = project(series, cap=s["gaps"])
    projection = None
    if pj:
        od, total = s["oracle_delivered"], s["total"]
        pj["pct_low"] = pct(od + pj["low"], total)
        pj["pct_high"] = pct(od + pj["high"], total)
        avg = pj["pace_avg_per_day"]
        # One expected number. Assumes the UI only total ends at the middle of UI_ONLY_ESTIMATE:
        # of the gaps still to be worked on, only this share will be filled; the rest turn out UI only.
        left = s["fillable_left"]
        share = (left / s["still_to_work"]) if s["still_to_work"] else 0.0
        exact = (series[-1][1] - dict(series)[dget(pj["from"])]) / pj["days"]
        pace = max(0.0, exact) * share
        pj["fill_share"] = round(share, 3)
        pj["pace_expected_per_day"] = round(pace, 2)
        pj["expected"] = min(s["filled"] + left, s["filled"] + rnd(pace * WINDOW_DAYS))
        pj["computed_expected"] = pj["expected"]
        ov = load_projection_override()
        pj["override"] = bool(ov)
        if ov:
            pj["by"] = ov["gaps_by_date"]
            pj["expected_low"], pj["expected_high"] = ov["gaps_low"], ov["gaps_high"]
            pj["expected"] = rnd((ov["gaps_low"] + ov["gaps_high"]) / 2)
            pj["pace_expected_per_day"] = round(
                (pj["expected"] - s["filled"]) / max(1, (dget(ov["gaps_by_date"]) - dget(pj["to"])).days), 2)
            pj["expected_text"] = f"{ov['gaps_low']:,} to {ov['gaps_high']:,}"
            pj["pct_expected_text"] = f"about {pct(od + pj['expected'], total)}%"
        else:
            pj["expected_low"] = pj["expected_high"] = pj["expected"]
            pj["expected_text"] = f"{pj['expected']:,}"
            pj["pct_expected_text"] = f"{pct(od + pj['expected'], total)}%"
        pj["pct_expected"] = pct(od + pj["expected"], total)
        pj["eta_tasks"] = left
        if pace > 0 and left > 0:
            days = math.ceil(left / pace)
            pj["eta"] = (dget(pj["to"]) + datetime.timedelta(days=days)).isoformat()
        else:
            pj["eta"] = None
        if ov:
            pj["eta"] = ov["finish_date"]
        pj["all_filled_estimate"] = pj["eta"]  # old name, same value
        pj["eta_line"] = ("Expected finish for the gaps Claude can fill: "
                          + (nice(pj["eta"]) if pj["eta"] else "no date yet"))
        pj["bullet"] = (f"Projection: About {pj['expected_text']} gaps filled by {nice(pj['by'])}. "
                        f"Expected finish: {nice(pj['eta']) if pj['eta'] else 'no date yet'}, not counting UI-only tasks.")
        limited = pj["days"] < WINDOW_DAYS
        gaps_txt = ", ".join(nice(x)[:-5] for x in pj["days_without_snapshot"])
        pj["history_note"] = (
            f"Based on {pj['snapshots']} daily snapshots over the last {pj['days']} days"
            + (f" (no snapshot for {gaps_txt})" if gaps_txt else "") + "."
            + (" Limited history." if pj["days"] < WINDOW_DAYS else ""))
        pj["limited_history"] = limited
        pj["line"] = (f"Projected by {nice(pj['by'])}: about {pj['expected_text']} gaps filled "
                      f"({pj['pct_expected_text']} overall completion)")
        pj["method"] = (f"Based on the average daily pace of the last {pj['days']} days, reduced for the gaps "
                        "expected to turn out UI only; actual progress depends on owners' availability and environment access.")
        projection = pj

    first_d = series[0][0]
    for m in modules:
        m["projection"] = None
        if not m["in_charts"]:
            continue
        ms = [(dget(h["date"]), h["modules"].get(m["name"], 0)) for h in history if "modules" in h]
        mp = project(ms, cap=m["gaps"])
        if mp:
            m["projection"] = {"by": mp["by"], "low": mp["low"], "high": mp["high"],
                               "expected": rnd((mp["low"] + mp["high"]) / 2),
                               "pct_low": pct(mp["low"], m["gaps"]), "pct_high": pct(mp["high"], m["gaps"]),
                               "pace_avg_per_day": mp["pace_avg_per_day"]}
    with_proj = sum(1 for m in shown if m["projection"])

    data = {
        "title": "FSCR Gap Filling: ERP and SCM",
        "updated": today_s,
        "updated_text": nice(today),
        "labels": LABELS,
        "summary": summary,
        "projection": projection,
        "modules_with_projection": with_proj,
        "modules": modules,
        "left_out": [m["name"] for m in modules if not m["in_charts"]],
        "history_from": first_d.isoformat(),
        "checks": notes or ["all checks passed"],
    }

    with open(os.path.join(OUT, "data.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)
    with open(hist_path, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=1)
    with open(os.path.join(OUT, "data.js"), "w", encoding="utf-8") as f:
        f.write("window.DASHBOARD_DATA = ")
        json.dump(dict(data, history=history), f, separators=(",", ":"))
        f.write(";\n")

    lo = min(shown, key=lambda m: (m["completion_pct"], m["name"]))
    hi = max(shown, key=lambda m: (m["completion_pct"], m["name"]))
    print(f"Updated {today_s}: {len(shown)} modules (left out: {', '.join(data['left_out']) or 'none'}); "
          f"total tasks {s['total']}")
    print(f"Oracle-delivered {s['oracle_delivered']} ({s['share_pct']['oracle_delivered']}%), gaps filled {s['filled']} "
          f"({s['share_pct']['filled']}%; tested live {s['tested']}, written {s['written']}), remaining gaps {s['remaining']} "
          f"({s['share_pct']['remaining']}%; blocked {s['blocked']}, UI only {s['ui_only']}, not yet worked {s['not_worked']})")
    print(f"Overall completion {s['completion_pct']}%; modules {lo['name']} {lo['completion_pct']}% lowest, "
          f"{hi['name']} {hi['completion_pct']}% highest")
    if projection:
        print(projection["eta_line"] + f"; UI only {s['ui_only']} tasks ({s['ui_only_share_pct']}% of remaining), no date; "
              f"{with_proj} of {len(shown)} modules have a projection")
    else:
        print("Projection: no trend yet")
    print("Checks: " + "; ".join(data["checks"]) + f" | history points: {len(history)}")
    return 0 if not notes else 1


if __name__ == "__main__":
    sys.exit(main())
