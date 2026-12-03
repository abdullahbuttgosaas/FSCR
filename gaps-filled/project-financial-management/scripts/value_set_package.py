"""Added by GoSaaS, not part of official FSCR. Offline: no Oracle call.

Build an FSM CSV ZIP for ONE new independent text value set (and its values) of a
module-scoped "Manage <Product> Value Sets" task. Uses the export's headers and metadata.

  python -I value_set_package.py --export-dir <RUN>/export_before/unz --out <RUN>/payload/new.zip \
      --prefix <PREFIX> --code <NAME> --module-id <MODULE_ID> [--description "..."] \
      [--max-length 10] [--value V1 --value V2 ...] [--max-len 60] [--audit-from-metadata]

Value set: ValidationType INDEP, ValueDataType VARCHAR2, ValueSubtype TEXT, uppercase N,
zero fill N, security N. Each --value becomes one enabled value (SummaryFlag N).
Refuses a code without PREFIX, too long, or already in the export.
"""
import argparse, csv, io, re, sys, zipfile
from pathlib import Path

META = "ASM_SETUP_CSV_METADATA.xml"
TOP = "FND_APP_FLEX_VALUE_SET.csv"
VAL = "ORA_FND_APP_FLEX_VALUE_SET_VALUE.csv"


def read(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        r = list(csv.reader(f))
    return r[0], r[1:]


ap = argparse.ArgumentParser()
ap.add_argument("--export-dir", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--prefix", required=True)
ap.add_argument("--code", required=True)
ap.add_argument("--module-id", required=True)
ap.add_argument("--description", default="GoSaaS gap fill test value set")
ap.add_argument("--max-length", default="10")
ap.add_argument("--value", action="append", default=[])
ap.add_argument("--max-len", type=int, default=60)
ap.add_argument("--audit-from-metadata", action="store_true")
a = ap.parse_args()

d = Path(a.export_dir)
if not a.code.startswith(a.prefix):
    sys.exit("STOP: code must start with PREFIX")
if len(a.code) > a.max_len:
    sys.exit(f"STOP: code is longer than {a.max_len} characters")
if len(a.module_id) != 32:
    sys.exit("STOP: ModuleId must be 32 characters (read it live)")
meta = (d / META).read_bytes()
who = ""
if a.audit_from_metadata:
    m = re.search(rb"<SubmittedBy>([^<]*)</SubmittedBy>", meta)
    who = m.group(1).decode() if m else sys.exit("STOP: SubmittedBy not found")

files = {}
for p in sorted(d.glob("*.csv")):
    h, rows = read(p)
    files[p.name] = (h, [])
    if p.name == TOP and any(r[h.index("ValueSetCode")] == a.code for r in rows):
        sys.exit("STOP: code already in the export")


def row(h, vals):
    r = [""] * len(h)
    for k, v in vals.items():
        if k not in h:
            sys.exit(f"STOP: column {k} missing")
        r[h.index(k)] = v
    for k in ("CreatedBy", "LastUpdatedBy"):
        if k in h:
            r[h.index(k)] = who
    return r


h, _ = files[TOP]
files[TOP] = (h, [row(h, {"ValueSetCode": a.code, "ModuleId": a.module_id, "Description": a.description,
                          "ValidationType": "INDEP", "ValueDataType": "VARCHAR2", "ValueSubtype": "TEXT",
                          "MaximumLength": a.max_length, "UppercaseOnlyFlag": "N", "ZeroFillFlag": "N",
                          "SecurityEnabledFlag": "N"})])
h, _ = files[VAL]
files[VAL] = (h, [row(h, {"FND_APP_FLEX_VALUE_SET.ValueSetCode": a.code, "Value": v,
                          "Description": f"Test value {v}", "EnabledFlag": "Y", "SummaryFlag": "N"})
                  for v in a.value])

out = Path(a.out)
out.parent.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr(META, meta)
    for n, (h, rows) in files.items():
        s = io.StringIO()
        w = csv.writer(s, quoting=csv.QUOTE_ALL, lineterminator="\n")
        w.writerow(h)
        w.writerows(rows)
        z.writestr(n, s.getvalue().encode("utf-8"))
        print(f"{n}: {len(rows)} row(s)")
print(f"ZIP: {out}")
