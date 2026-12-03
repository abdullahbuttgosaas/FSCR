"""Added by GoSaaS, not part of official FSCR. Offline: no Oracle call.

Compare two read-only exports of a module-scoped value-set task, and optionally a REST read.
PASS = no value set or value row of the before-export removed or changed, CODE added with
ModuleId = MODULE_ID and with EXPECTED_VALUES values; if --rest is given, the REST JSON
(valueSets?q=ValueSetCode='CODE'&expand=values) shows CODE with the same values.
Never prints audit columns.

  python -I value_set_readback.py <before/unz> <after/unz> <CODE> <MODULE_ID> <EXPECTED_VALUES> [--rest file.json]
"""
import csv, json, sys
from pathlib import Path

TOP, VAL = "FND_APP_FLEX_VALUE_SET.csv", "ORA_FND_APP_FLEX_VALUE_SET_VALUE.csv"
AUD = {"CreationDate", "CreatedBy", "LastUpdateDate", "LastUpdatedBy", "LastUpdateLogin"}


def load(d, f):
    p = Path(d) / f
    if not p.exists():
        sys.exit(f"STOP: {f} missing in {d}")
    with open(p, encoding="utf-8-sig", newline="") as fh:
        return [{k: v for k, v in r.items() if k not in AUD} for r in csv.DictReader(fh)]


args = sys.argv[1:]
rest = None
if "--rest" in args:
    i = args.index("--rest"); rest = args[i + 1]; del args[i:i + 2]
b, a, code, mid, nexp = args[0], args[1], args[2], args[3], int(args[4])
key_t = lambda r: r["ValueSetCode"]
key_v = lambda r: (r["FND_APP_FLEX_VALUE_SET.ValueSetCode"], r["Value"])
tb = {key_t(r): r for r in load(b, TOP)}; ta = {key_t(r): r for r in load(a, TOP)}
vb = {key_v(r): r for r in load(b, VAL)}; va = {key_v(r): r for r in load(a, VAL)}
rem = [k for k in tb if k not in ta] + [k for k in vb if k not in va]
chg = [k for k in tb if k in ta and tb[k] != ta[k]] + [k for k in vb if k in va and vb[k] != va[k]]
print(f"value sets before {len(tb)}, after {len(ta)}; values before {len(vb)}, after {len(va)}; removed {len(rem)}, changed {len(chg)}")
ok = not rem and not chg and code not in tb
if code in ta:
    mine = [k for k in va if k[0] == code]
    print(f"{code}: found, ModuleId {'matches' if ta[code]['ModuleId'] == mid else 'DIFFERS'}, "
          f"ValidationType {ta[code]['ValidationType']}, values {len(mine)} (expected {nexp})")
    ok = ok and ta[code]["ModuleId"] == mid and len(mine) == nexp
else:
    print(f"{code}: NOT in the after-export"); ok = False
if rest:
    items = json.load(open(rest, encoding="utf-8")).get("items", [])
    it = [i for i in items if i.get("ValueSetCode") == code]
    vals = it[0].get("values", {}) if it else {}
    vals = vals.get("items", vals) if isinstance(vals, dict) else vals
    print(f"REST: {code} {'found' if it else 'NOT found'}, values {len(vals) if it else 0}")
    ok = ok and bool(it) and len(vals) == nexp
print("READBACK: PASS" if ok else "READBACK: FAIL")
sys.exit(0 if ok else 1)
