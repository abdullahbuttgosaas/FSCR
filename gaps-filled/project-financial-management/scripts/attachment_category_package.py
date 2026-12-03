"""Added by GoSaaS, not part of official FSCR. Offline: no Oracle call.

Build an FSM CSV ZIP that adds ONE new attachment category to a module-scoped
"Manage ... Attachment Categories" task, from that task's own read-only export.

  python -I attachment_category_package.py --export-dir <RUN>/export_before/unz \
      --out <RUN>/payload/new.zip --prefix <PREFIX> --name <CATEGORY> \
      [--description "..."] [--user-name "..."] [--module-id <hex>] [--application-id <n>] \
      [--entity <ENTITY_NAME>] [--audit-from-metadata] [--max-len 30]

- Copies ASM_SETUP_CSV_METADATA.xml unchanged and keeps the CSV headers of the export.
- Refuses a name without PREFIX, longer than --max-len, or already in the export.
- Empty --module-id / --application-id leave the columns empty (Oracle fills them
  from the task scope when it can; see the SKILL.md).
- --entity adds an ORA_FND_APP_ATTACHMENT_CATEGORY row (category to entity mapping).
- --audit-from-metadata fills CreatedBy/LastUpdatedBy with the metadata's
  SubmittedBy value read at run time (never printed).
"""
import argparse, csv, io, re, sys, zipfile
from pathlib import Path

CAT = "FND_APP_ATTACHMENT_CATEGORY.csv"
MAP = "ORA_FND_APP_ATTACHMENT_CATEGORY.csv"
META = "ASM_SETUP_CSV_METADATA.xml"


def read(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        r = csv.reader(f)
        rows = list(r)
    return rows[0], rows[1:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--export-dir", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--prefix", required=True)
    ap.add_argument("--name", required=True)
    ap.add_argument("--description", default="GoSaaS gap fill test attachment category")
    ap.add_argument("--user-name", default="")
    ap.add_argument("--module-id", default="")
    ap.add_argument("--application-id", default="")
    ap.add_argument("--entity", default="")
    ap.add_argument("--audit-from-metadata", action="store_true")
    ap.add_argument("--max-len", type=int, default=30)
    a = ap.parse_args()

    d = Path(a.export_dir)
    for f in (CAT, MAP, META):
        if not (d / f).exists():
            sys.exit(f"STOP: {f} not in the export folder")
    if not a.name.startswith(a.prefix):
        sys.exit("STOP: the category name must start with PREFIX")
    if len(a.name) > a.max_len:
        sys.exit(f"STOP: the category name is longer than {a.max_len} characters")
    if not re.fullmatch(r"[A-Z0-9_]+", a.name):
        sys.exit("STOP: use upper case letters, digits and _ only")
    ch, crows = read(d / CAT)
    mh, mrows = read(d / MAP)
    ci = ch.index("CategoryName")
    if any(r[ci] == a.name for r in crows) or any(r[mh.index("CategoryName")] == a.name for r in mrows):
        sys.exit("STOP: the category name is already in the export")

    meta = (d / META).read_bytes()
    who = ""
    if a.audit_from_metadata:
        m = re.search(rb"<SubmittedBy>([^<]*)</SubmittedBy>", meta)
        if not m:
            sys.exit("STOP: SubmittedBy not found in the metadata")
        who = m.group(1).decode("utf-8")

    vals = {"CategoryName": a.name, "ApplicationId": a.application_id, "Description": a.description,
            "ModuleId": a.module_id, "UserName": a.user_name or a.name,
            "CreatedBy": who, "LastUpdatedBy": who}
    cat_row = [vals.get(h, "") for h in ch]
    map_rows = []
    if a.entity:
        mv = {"CategoryName": a.name, "EntityName": a.entity, "ModuleId": a.module_id,
              "CreatedBy": who, "LastUpdatedBy": who}
        map_rows.append([mv.get(h, "") for h in mh])

    def csv_bytes(head, rows):
        s = io.StringIO()
        w = csv.writer(s, quoting=csv.QUOTE_ALL, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)
        return s.getvalue().encode("utf-8")

    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(META, meta)
        z.writestr(CAT, csv_bytes(ch, [cat_row]))
        z.writestr(MAP, csv_bytes(mh, map_rows))
    print(f"{CAT}: 1 row(s)")
    print(f"{MAP}: {len(map_rows)} row(s)")
    print(f"ZIP: {out}")


if __name__ == "__main__":
    main()
