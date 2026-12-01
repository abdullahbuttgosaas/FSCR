"""Added by GoSaaS, not part of official FSCR. Gap fill, Expenses, 2026-11-30. Offline: no Oracle call.

Compares a lookup type and ALL its codes read by REST before and after an import.
Needs in <RUN>: type_before.json, type_after.json (standardLookups/<TYPE>?onlyData=true) and
codes_before.json, codes_after.json (standardLookups/<TYPE>/child/lookupCodes?limit=500&onlyData=true).
Prints counts, the added codes, removed / changed counts, and
READBACK: PASS when the type row did not change, no code was removed or changed, and CODE is added with the expected EnabledFlag.
Never prints user names (audit columns are ignored and never printed).

Usage: python -I lookup_readback.py <RUN> <CODE> [Y|N]   (expected EnabledFlag, default Y)
"""
import json
import sys
from pathlib import Path

SKIP = ("LastUpdateDate", "LastUpdatedBy", "LastUpdateLogin", "links")


def main():
    if len(sys.argv) not in (3, 4):
        print(__doc__)
        return 2
    run, code = Path(sys.argv[1]), sys.argv[2]
    flag = sys.argv[3] if len(sys.argv) == 4 else "Y"
    ld = lambda n: json.load(open(run / n, encoding="utf-8"))
    ta, tb, ca, cb = ld("type_before.json"), ld("type_after.json"), ld("codes_before.json"), ld("codes_after.json")
    if ca.get("hasMore") or cb.get("hasMore"):
        print("READBACK: FAIL (a codes read has more pages: read with a larger limit)")
        return 1
    k = lambda d: {c["LookupCode"]: {x: y for x, y in c.items() if x not in SKIP} for c in d["items"]}
    a, b = k(ca), k(cb)
    tchg = [x for x in ta if x not in SKIP and ta[x] != tb.get(x)]
    added = [c for c in b if c not in a]
    gone = [c for c in a if c not in b]
    ch = [c for c in a if c in b and a[c] != b[c]]
    print("TYPE", ta.get("LookupType"), "level", ta.get("CustomizationLevel"), "type changed", tchg)
    print("codes before", len(a), "after", len(b), "added", added, "removed", len(gone), "changed", len(ch))
    if code in b:
        print("CODE", code, "Meaning", b[code].get("Meaning"), "EnabledFlag", b[code].get("EnabledFlag"))
    ok = added == [code] and not (tchg or gone or ch) and b.get(code, {}).get("EnabledFlag") == flag
    print("READBACK:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
