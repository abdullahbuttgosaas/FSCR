"""Update one row of MODULE_TRACKER.csv (or MODULE_TRACKER_NEW.csv when the first is locked).
Usage: python tracker_set.py <GF module folder> <TASK_CODE> key=value ..."""
import csv, sys, os, datetime
d, code, *kv = sys.argv[1:]
p = os.path.join(d, "MODULE_TRACKER.csv")
rows = list(csv.DictReader(open(p, encoding="utf-8")))
hdr = list(rows[0].keys())
for r in rows:
    if r["task_code"] == code:
        for x in kv:
            k, v = x.split("=", 1); r[k] = v
        r["date"] = r["date"] or datetime.date.today().isoformat()
        break
else:
    sys.exit("task not in tracker")
try:
    f = open(p, "w", newline="", encoding="utf-8")
except PermissionError:
    f = open(os.path.join(d, "MODULE_TRACKER_NEW.csv"), "w", newline="", encoding="utf-8")
w = csv.DictWriter(f, fieldnames=hdr); w.writeheader(); w.writerows(rows); f.close()
print("tracker:", code, kv)
