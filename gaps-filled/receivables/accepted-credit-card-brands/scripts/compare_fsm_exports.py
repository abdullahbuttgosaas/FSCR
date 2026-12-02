"""Compare two FSM exports of the same task: rows added, removed and changed per CSV (audit columns ignored).
Usage: python compare_fsm_exports.py <before.zip> <after.zip> [--prefix PREFIX]
Exit code 0 only when at least one row was added, nothing was removed or changed, and every added row holds the prefix (if given)."""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fsmzip import read_zip, AUDIT
ap = argparse.ArgumentParser(); ap.add_argument("before"); ap.add_argument("after"); ap.add_argument("--prefix")
a = ap.parse_args()
_, b = read_zip(a.before); _, c = read_zip(a.after)
ok = True
total_added = 0
def key(r): return tuple(sorted((k, v) for k, v in r.items() if k not in AUDIT))
for name in sorted(set(b) | set(c)):
    rb = [key(r) for r in b.get(name, ([], [], 0))[1]]; rc = [key(r) for r in c.get(name, ([], [], 0))[1]]
    from collections import Counter
    cb, cc = Counter(rb), Counter(rc)
    added = list((cc - cb).elements()); removed = list((cb - cc).elements())
    foreign = [r for r in added if a.prefix and not any(a.prefix in v for _, v in r)]
    total_added += len(added)
    print(f"{name}: before {len(rb)}, after {len(rc)}, added {len(added)}, removed or changed {len(removed)}")
    for r in added:
        print("   + ", {k: v for k, v in r if v})
    if removed or foreign:
        ok = False
        for r in removed: print("   - ", {k: v for k, v in r if v})
if total_added == 0:
    ok = False
    print("no rows were added")
print("RESULT:", "only prefix rows added, nothing removed or changed" if ok else "CHECK FAILED")
sys.exit(0 if ok else 1)
