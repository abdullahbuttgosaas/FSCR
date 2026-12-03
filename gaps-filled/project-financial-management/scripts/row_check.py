"""Added by GoSaaS, not part of official FSCR. Offline: no Oracle call.

Check that a CSV of an export holds the row(s) whose KEYCOL equals KEY and that every given
column has the expected value. Prints only the checked columns (never audit columns).

  python -I row_check.py <file.csv> <KEYCOL> <KEY> Column=expected [Column=expected ...] [--count N]

--count N: expect exactly N rows with that key (default: at least 1); every row must match.
Exit 0 and "CHECK: PASS", else "CHECK: FAIL".
"""
import csv, sys

a = sys.argv[1:]
n = None
if "--count" in a:
    i = a.index("--count"); n = int(a[i + 1]); del a[i:i + 2]
f, kc, kv, exp = a[0], a[1], a[2], [x.split("=", 1) for x in a[3:]]
rows = [r for r in csv.DictReader(open(f, encoding="utf-8-sig")) if r.get(kc) == kv]
ok = bool(rows) and (n is None or len(rows) == n)
print(f"{kv}: {len(rows)} row(s) in {f.replace(chr(92), '/').split('/')[-1]}" + (f" (expected {n})" if n is not None else ""))
for c, v in exp:
    vals = sorted({r.get(c, "<no column>") for r in rows})
    good = vals == [v]
    ok = ok and good
    print(f"  {c} = {', '.join(vals) or '-'} ({'ok' if good else 'expected ' + v})")
print("CHECK: PASS" if ok else "CHECK: FAIL")
sys.exit(0 if ok else 1)
