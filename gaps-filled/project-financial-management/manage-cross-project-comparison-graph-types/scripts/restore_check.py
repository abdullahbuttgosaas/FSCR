"""Test-and-restore helper for ONE seeded lookup code's Description (REST standardLookups). Offline: no Oracle call.

  python -I restore_check.py bodies RUN CODE MARKER   -> writes RUN/patch_change.json (old description + " " + MARKER)
                                                        and RUN/patch_restore.json (old description), from RUN/codes_before.json
  python -I restore_check.py check RUN CODE            -> compares RUN/codes_before.json, codes_changed.json, codes_restored.json
                                                        and type_before.json / type_restored.json; prints RESTORE: PASS or FAIL
Files are REST reads with onlyData=true (codes: child/lookupCodes?limit=500). Prints no user name.
"""
import json
import sys
from pathlib import Path

F = ("Meaning", "Description", "EnabledFlag", "DisplaySequence", "StartDateActive", "EndDateActive", "Tag")


def codes(p):
    d = json.load(open(p, encoding="utf-8"))
    if d.get("hasMore"):
        sys.exit(f"STOP: {p.name} incomplete (hasMore): read with limit=500")
    return {x["LookupCode"]: tuple(x.get(f) for f in F) for x in d["items"]}


def main():
    mode, run, code = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
    b = codes(run / "codes_before.json")
    if code not in b:
        sys.exit(f"STOP: {code} is not a code of this type")
    old = b[code][1] or ""
    if mode == "bodies":
        marker = sys.argv[4]
        if "|" in marker or len(old + " " + marker) > 240:
            sys.exit("STOP: marker has | or the description would pass 240 characters")
        json.dump({"Description": (old + " " + marker).strip()}, open(run / "patch_change.json", "w", encoding="utf-8"))
        json.dump({"Description": old}, open(run / "patch_restore.json", "w", encoding="utf-8"))
        print("old description:", old)
        print("bodies written: patch_change.json, patch_restore.json")
        return
    c = codes(run / "codes_changed.json")
    r = codes(run / "codes_restored.json")
    changed = sorted(k for k in set(b) | set(c) if b.get(k) != c.get(k))
    print("codes before / changed / restored:", len(b), len(c), len(r))
    print("changed by the test:", changed)
    ok_change = changed == [code] and c[code][1] != b[code][1] and c[code][:1] + c[code][2:] == b[code][:1] + b[code][2:]
    print("only the Description of", code, "changed:", ok_change)
    ok_restore = r == b
    print("restored == before (all codes, %d fields):" % len(F), ok_restore)
    drop = lambda t: {k: v for k, v in t.items() if k != "links"}
    ok_type = drop(json.load(open(run / "type_before.json", encoding="utf-8"))) == drop(json.load(open(run / "type_restored.json", encoding="utf-8")))
    print("type row unchanged:", ok_type)
    print("RESTORE: PASS" if ok_change and ok_restore and ok_type else "RESTORE: FAIL")


if __name__ == "__main__":
    main()
