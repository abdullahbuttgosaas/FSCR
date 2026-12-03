"""Copy the rows of one existing record (and its child rows) from an FSM export under a new name.
Usage: python copy_record_rows.py --export <zip> --key <CSV>=<column> [...] --from <existing name> --to <new name>
       [--set <CSV>:<column>=<value> ...] --out <rows.json>
Every CSV listed with --key is scanned; rows whose <column> equals --from are copied with every column that holds
--from changed to --to. Audit columns and ModuleId are dropped. Values set with --set override copied values."""
import argparse, csv, io, json, zipfile
AUDIT = {"CreatedBy", "CreationDate", "LastUpdatedBy", "LastUpdateDate", "LastUpdateLogin", "ModuleId"}
ap = argparse.ArgumentParser(); ap.add_argument("--export", required=True); ap.add_argument("--key", nargs="+", required=True)
ap.add_argument("--from", dest="src", required=True); ap.add_argument("--to", required=True)
ap.add_argument("--set", nargs="*", default=[]); ap.add_argument("--out", required=True)
a = ap.parse_args()
z = zipfile.ZipFile(a.export); out = {}
for spec in a.key:
    f, col = spec.split("=", 1)
    rows = list(csv.DictReader(io.StringIO(z.read(f).decode("utf-8-sig"))))
    sel = []
    for r in rows:
        if r.get(col) == a.src:
            sel.append({k: (a.to if v == a.src else v) for k, v in r.items() if v and k not in AUDIT})
    out[f] = sel
for s in a.set:
    fc, v = s.split("=", 1); f, c = fc.split(":", 1)
    for r in out.get(f, []): r[c] = v
json.dump(out, open(a.out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print({k: len(v) for k, v in out.items()})
