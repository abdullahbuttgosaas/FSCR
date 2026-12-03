"""Added by GoSaaS, not part of official FSCR. Offline: no Oracle call.

Compare two read-only exports of a module-scoped attachment-category task.
PASS = no category row removed or changed (Description, ModuleId, ApplicationId,
UserName), no entity row removed, and NAME was added with ModuleId = MODULE_ID.
Never prints the audit or UserName columns.

  python -I attachment_category_readback.py <before/unz> <after/unz> <NAME> <MODULE_ID>
"""
import csv, sys
from pathlib import Path

CAT = "FND_APP_ATTACHMENT_CATEGORY.csv"
MAP = "ORA_FND_APP_ATTACHMENT_CATEGORY.csv"
KEEP = ("CategoryName", "ApplicationId", "Description", "ModuleId", "UserName")


def rows(d, f):
    p = Path(d) / f
    if not p.exists():
        sys.exit(f"STOP: {f} missing in {d} (export again into a new folder)")
    with open(p, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


b, a, name, mid = sys.argv[1:5]
cb = {r["CategoryName"]: tuple(r.get(k, "") for k in KEEP) for r in rows(b, CAT)}
ca = {r["CategoryName"]: tuple(r.get(k, "") for k in KEEP) for r in rows(a, CAT)}
mb = {(r["CategoryName"], r["EntityName"]) for r in rows(b, MAP)}
ma = {(r["CategoryName"], r["EntityName"]) for r in rows(a, MAP)}
removed = [k for k in cb if k not in ca]
changed = [k for k in cb if k in ca and cb[k] != ca[k]]
added = [k for k in ca if k not in cb]
mremoved = [k for k in mb if k not in ma]
print(f"categories before {len(cb)}, after {len(ca)}: added {len(added)}, removed {len(removed)}, changed {len(changed)}")
print(f"entity rows before {len(mb)}, after {len(ma)}: removed {len(mremoved)}")
ok = not removed and not changed and not mremoved
if name in ca:
    row = dict(zip(KEEP, ca[name]))
    print(f"{name}: found, ModuleId {'matches' if row['ModuleId'] == mid else 'DIFFERS'}")
    ok = ok and row["ModuleId"] == mid and name in added
else:
    print(f"{name}: NOT in the after-export")
    ok = False
print("READBACK: PASS" if ok else "READBACK: FAIL")
sys.exit(0 if ok else 1)
