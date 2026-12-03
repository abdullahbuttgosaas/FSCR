"""Put a descriptive flexfield's PARENT row, read live by REST, UNCHANGED into an FSM import package.

Use when the flexfield is not in the read-only export (it has no configuration yet), so its row cannot be
copied from the export. The row is built only from REST descriptiveFlexfields values (code, application id,
name, description, delimiter), i.e. exactly what Oracle already holds; who/date columns stay empty.

Usage (from the FSCR root; sign-in must exist):
  python3 dff_parent_from_rest.py --dff IBY_PAYMENT_METHODS --zip-in load_ctx.zip --zip-out load.zip --run <RUN>
Writes <RUN>/dff_parent_before.json (REST values) and prints them. Standard library only.
"""
import argparse, csv, io, json, os, subprocess, sys, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
COLS = ("DescriptiveFlexfieldCode", "ApplicationId", "Name", "Description", "Delimiter")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dff", required=True)
    ap.add_argument("--zip-in", required=True)
    ap.add_argument("--zip-out", required=True)
    ap.add_argument("--run", required=True)
    a = ap.parse_args()
    out = os.path.join(a.run, "dff_parent_before.json")
    p = subprocess.run([sys.executable, os.path.join(HERE, "rest_read.py"), "--endpoint",
                        "/fscmRestApi/resources/11.13.18.05/descriptiveFlexfields",
                        "--q", "DescriptiveFlexfieldCode='%s'" % a.dff,
                        "--fields", ",".join(COLS) + ",DeploymentStatus,LastUpdateDate", "--out", out],
                       capture_output=True, text=True)
    print(p.stdout.strip())
    items = json.load(open(out, encoding="utf-8")).get("items", [])
    if len(items) != 1:
        sys.exit("flexfield %s not found by REST (items %d)" % (a.dff, len(items)))
    par = {c: ("" if items[0].get(c) is None else str(items[0][c])) for c in COLS}
    zi = zipfile.ZipFile(a.zip_in)
    with zipfile.ZipFile(a.zip_out, "w", zipfile.ZIP_DEFLATED) as zo:
        for n in zi.namelist():
            d = zi.read(n)
            if n == "FND_APP_DESCRIPTIVE_FLEXFIELD.csv":
                rows = list(csv.reader(io.StringIO(d.decode("utf-8-sig"))))
                hdr = rows[0]
                if len(rows) > 1:
                    sys.exit("the input package already has a flexfield row; build it without parent rows")
                b = io.StringIO()
                w = csv.writer(b, lineterminator="\r\n")
                w.writerow(hdr)
                w.writerow([par.get(h, "") for h in hdr])
                d = b.getvalue().encode("utf-8")
            zo.writestr(n, d)
    print("wrote", os.path.basename(a.zip_out), "with the unchanged parent row of", a.dff)
    return 0


if __name__ == "__main__":
    sys.exit(main())
