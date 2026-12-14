"""Write the three rows files of a test-and-restore on ONE existing row of an FSM export.

Reads the row of --file whose --match columns equal the given values (exactly one row must match), keeps its
non-empty values except who/date columns, and writes:
  <out-prefix>_rt.json   the row unchanged (round trip)
  <out-prefix>_chg.json  --column set to --new
  <out-prefix>_rst.json  --column set back to the value read from the export (the old value)
It prints only the column name and its old and new values. Refuses when the old value is empty (an empty
cell may not clear a value, so the restore could not be proven) or equals --new.

Usage:
  python3 test_restore_rows.py --export before.zip --file AP_SYSTEM_PARAMETER.csv --match "BuName=<BU>" \
      --column CombinedFilingFlag --new Y --out-prefix <RUN>/rows
  (--match "BuName=" matches an empty BuName; repeat --match for more key columns;
   --also COL=VAL changes a paired column in the same row and restores it too)
Standard library only; writes local files only.
"""
import argparse, csv, io, json, re, sys, zipfile

WHO = re.compile(r"(CreatedBy|CreationDate|LastUpdatedBy|LastUpdateDate|LastUpdateLogin)$")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--export", required=True)
    ap.add_argument("--file", required=True)
    ap.add_argument("--match", action="append", required=True)
    ap.add_argument("--column", required=True)
    ap.add_argument("--new", required=True)
    ap.add_argument("--also", action="append", default=[],
                    help="COL=VAL: another column changed together with --column (paired options); restored too")
    ap.add_argument("--out-prefix", required=True)
    a = ap.parse_args()
    z = zipfile.ZipFile(a.export)
    rows = list(csv.DictReader(io.StringIO(z.read(a.file).decode("utf-8-sig"))))
    conds = [m.split("=", 1) for m in a.match]
    hit = [r for r in rows if all(r.get(c, None) == v for c, v in conds)]
    if len(hit) != 1:
        sys.exit("expected exactly 1 matching row, found %d" % len(hit))
    r = hit[0]
    if a.column not in r:
        sys.exit("column not in the CSV")
    old = r[a.column]
    if old == "":
        sys.exit("the old value is empty: choose another column (the restore could not be proven)")
    if old == a.new:
        sys.exit("--new equals the old value")
    base = {k: v for k, v in r.items() if v != "" and not WHO.search(k)}
    for c, v in conds:  # keep an empty key column (e.g. BuName = enterprise row) out; it is empty anyway
        if v != "":
            base[c] = v
    also = [x.split("=", 1) for x in a.also]
    for c, v in also:
        if r.get(c, "") == "":
            sys.exit("--also column %s: old value empty or column missing" % c)
    for lab, val in (("rt", old), ("chg", a.new), ("rst", old)):
        d = dict(base)
        d[a.column] = val
        for c, v in also:
            d[c] = v if lab == "chg" else r[c]
        with open("%s_%s.json" % (a.out_prefix, lab), "w", encoding="utf-8") as fh:
            json.dump({a.file: [d]}, fh, indent=1)
    print("column %s: old %s -> new %s%s; wrote _rt/_chg/_rst rows files" % (
        a.column, old, a.new, "".join("; %s: old %s -> new %s" % (c, r[c], v) for c, v in also)))


if __name__ == "__main__":
    main()
