"""Update one row of MODULE_TRACKER.csv: python tracker_set.py TASK_CODE key=value [key=value ...]
Writes MODULE_TRACKER_NEW.csv if the tracker is locked."""
import csv, sys, os, datetime
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(here, "MODULE_TRACKER.csv")
alt = os.path.join(here, "MODULE_TRACKER_NEW.csv")
src = alt if os.path.exists(alt) else p
rows = list(csv.DictReader(open(src, encoding="utf-8")))
code, kv = sys.argv[1], dict(a.split("=", 1) for a in sys.argv[2:])
for r in rows:
    if r["task_code"] == code:
        r.update(kv); r.setdefault("date", ""); r["date"] = r["date"] or datetime.date.today().strftime("%d/%m/%Y")
        break
else:
    sys.exit("no row " + code)
def write(path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
try:
    write(src)
except PermissionError:
    write(alt)
print("tracker:", code, kv)
