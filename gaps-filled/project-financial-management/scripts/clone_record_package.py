"""Added by GoSaaS, not part of official FSCR. Offline: no Oracle call.

Round-trip builder: copy ONE working record of a task export (top row + every child
row that points to it) under a NEW key, and write an FSM CSV ZIP with only those rows.

  python -I clone_record_package.py --export-dir <RUN>/export_before/unz --out <RUN>/payload/new.zip \
      --prefix <PREFIX> --top <TOP>.csv --key <KeyColumn> --source "<existing key>" --new <NEW_KEY> \
      [--set TOP.csv:Column=value ...] [--set "*:Column=value" ...] [--drop-child FILE.csv] \
      [--keep-rows FILE.csv:Column=value ...] [--max-len 30] [--audit-from-metadata]

- Child files are the CSVs with a column "<TOPOBJECT>.<KeyColumn>" (TOPOBJECT = top file name
  without .csv). In a child file, that column and any column named <KeyColumn> that held the
  source key are set to NEW.
- In the top file, every column whose value equals the source key is set to NEW too
  (e.g. a name repeated in a description stays as it was unless it equals the key exactly).
- Audit columns (CreatedBy, CreationDate, LastUpdatedBy, LastUpdateDate, LastUpdateLogin)
  are cleared, or set to the metadata's SubmittedBy (never printed) with --audit-from-metadata.
- --keep-rows keeps only the child rows where Column=value (repeatable per file).
- Refuses NEW without PREFIX, longer than --max-len, or already present in the export.
"""
import argparse, csv, io, re, sys, zipfile
from pathlib import Path

AUDIT = {"CreatedBy", "CreationDate", "LastUpdatedBy", "LastUpdateDate", "LastUpdateLogin"}
META = "ASM_SETUP_CSV_METADATA.xml"


def read(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    return rows[0], rows[1:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--export-dir", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--prefix", required=True)
    ap.add_argument("--top", required=True)
    ap.add_argument("--key", required=True)
    ap.add_argument("--source", required=True)
    ap.add_argument("--new", required=True)
    ap.add_argument("--set", action="append", default=[])
    ap.add_argument("--drop-child", action="append", default=[])
    ap.add_argument("--keep-rows", action="append", default=[])
    ap.add_argument("--max-len", type=int, default=30)
    ap.add_argument("--audit-from-metadata", action="store_true")
    a = ap.parse_args()

    d = Path(a.export_dir)
    if not a.new.startswith(a.prefix):
        sys.exit("STOP: NEW must start with PREFIX")
    if len(a.new) > a.max_len:
        sys.exit(f"STOP: NEW is longer than {a.max_len} characters")
    meta = (d / META).read_bytes()
    who = ""
    if a.audit_from_metadata:
        m = re.search(rb"<SubmittedBy>([^<]*)</SubmittedBy>", meta)
        if not m:
            sys.exit("STOP: SubmittedBy not found in the metadata")
        who = m.group(1).decode("utf-8")
    top_obj = a.top[:-4]
    ref = f"{top_obj}.{a.key}"
    sets = {}
    for s in a.set:
        f, _, kv = s.partition(":")
        k, _, v = kv.partition("=")
        sets.setdefault(f, {})[k] = v
    keep = {}
    for s in a.keep_rows:
        f, _, kv = s.partition(":")
        k, _, v = kv.partition("=")
        keep.setdefault(f, []).append((k, v))

    out_files = {}
    th, trows = read(d / a.top)
    ki = th.index(a.key)
    if any(r[ki] == a.new for r in trows):
        sys.exit("STOP: NEW is already in the export")
    src = [r for r in trows if r[ki] == a.source]
    if len(src) != 1:
        sys.exit(f"STOP: expected 1 top row for the source key, found {len(src)}")

    def fix(head, row, fname, is_top):
        row = list(row)
        for i, h in enumerate(head):
            if h in AUDIT:
                row[i] = who if h in ("CreatedBy", "LastUpdatedBy") else ""
            elif h == ref or (h == a.key and row[i] == a.source) or (is_top and row[i] == a.source):
                row[i] = a.new
        for scope in ("*", fname):
            for k, v in sets.get(scope, {}).items():
                if k in head:
                    row[head.index(k)] = v
                elif scope == fname:
                    sys.exit(f"STOP: column {k} not in {fname}")
        return row

    out_files[a.top] = (th, [fix(th, src[0], a.top, True)])
    for p in sorted(d.glob("*.csv")):
        if p.name == a.top:
            continue
        h, rows = read(p)
        if p.name in a.drop_child or ref not in h:
            out_files[p.name] = (h, [])
            continue
        ri = h.index(ref)
        sel = [r for r in rows if r[ri] == a.source]
        for k, v in keep.get(p.name, []):
            sel = [r for r in sel if r[h.index(k)] == v]
        out_files[p.name] = (h, [fix(h, r, p.name, False) for r in sel])

    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(META, meta)
        for name, (h, rows) in out_files.items():
            s = io.StringIO()
            w = csv.writer(s, quoting=csv.QUOTE_ALL, lineterminator="\n")
            w.writerow(h)
            w.writerows(rows)
            z.writestr(name, s.getvalue().encode("utf-8"))
            print(f"{name}: {len(rows)} row(s)")
    print(f"ZIP: {out}")


if __name__ == "__main__":
    main()
