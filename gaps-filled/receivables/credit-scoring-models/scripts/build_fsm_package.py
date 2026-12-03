"""Build an FSM import ZIP that holds ONLY your new rows (plus optional unchanged parent rows).
Copies the export ZIP's metadata XML and every CSV header; every CSV gets only the rows you give.
Usage:
  python build_fsm_package.py --export <task export.zip> --rows <rows.json> --prefix <PREFIX> --out <new.zip>
         [--fill-audit] [--max-len COLUMN=N ...]
rows.json: {"<CSV file name>": [{"<column>": "<value>", ...}, ...]}
  Each new row must contain the prefix in at least one value. Rows marked {"_parent_unchanged": true, ...}
  must equal an existing export row exactly (they are copied, not changed).
--fill-audit: fill CreatedBy/LastUpdatedBy with the export's SubmittedBy (read at run time, never printed);
  without it audit columns are left empty.
"""
import argparse, json, os, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fsmzip import read_zip, metadata_value, csv_bytes, AUDIT

ap = argparse.ArgumentParser()
ap.add_argument("--export", required=True); ap.add_argument("--rows", required=True)
ap.add_argument("--prefix", required=True); ap.add_argument("--out", required=True)
ap.add_argument("--fill-audit", action="store_true"); ap.add_argument("--max-len", nargs="*", default=[])
a = ap.parse_args()
members, csvs = read_zip(a.export)
spec = json.load(open(a.rows, encoding="utf-8"))
limits = dict((x.split("=")[0], int(x.split("=")[1])) for x in a.max_len)
who = metadata_value(a.export, "SubmittedBy") if a.fill_audit else None
if a.fill_audit and not who:
    sys.exit("SubmittedBy not found in the export metadata")
out_rows = {}
for name, rows in spec.items():
    if name not in csvs:
        sys.exit(f"{name} is not in the export package")
    header, existing, _ = csvs[name]
    built = []
    for r in rows:
        parent = r.pop("_parent_unchanged", False)
        bad = [c for c in r if c not in header]
        if bad:
            sys.exit(f"{name}: unknown columns {bad}")
        if parent:
            match = [e for e in existing if all(e.get(k, "") == v for k, v in r.items())]
            if len(match) != 1:
                sys.exit(f"{name}: parent row must match exactly one export row (found {len(match)})")
            row = dict(match[0])
        else:
            if not any(a.prefix in str(v) for v in r.values()):
                sys.exit(f"{name}: a new row has no value with the prefix {a.prefix}")
            row = {c: "" for c in header}; row.update({k: str(v) for k, v in r.items()})
            for col, n in limits.items():
                if col in row and len(row[col]) > n:
                    sys.exit(f"{name}: {col} is longer than {n} characters")
        for c in AUDIT & set(header):
            if c in ("CreatedBy", "LastUpdatedBy") and who:
                row[c] = who
            elif not parent or c not in ("CreatedBy", "LastUpdatedBy"):
                row[c] = row[c] if parent else ""
        built.append(row)
    out_rows[name] = built
with zipfile.ZipFile(a.out, "w", zipfile.ZIP_DEFLATED) as z:
    for fname, (info, data) in members.items():
        if fname in csvs:
            header, _, bom = csvs[fname]
            data = csv_bytes(header, out_rows.get(fname, []), bom)
        z.writestr(info, data)
print("wrote", os.path.basename(a.out), {k: len(v) for k, v in out_rows.items()})
