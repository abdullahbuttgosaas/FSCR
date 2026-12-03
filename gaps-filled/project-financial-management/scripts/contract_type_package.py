"""Added by GoSaaS, not part of official FSCR. Offline: no Oracle call.

Build an FSM CSV ZIP for ONE new contract type (header row only; no party roles or line types)
for the tasks Manage Contract Types and its Intercompany / Interproject Billing Indicator variants.

  python -I contract_type_package.py --export-dir <RUN>/export_before/unz --out <RUN>/payload/new.zip \
      --prefix <PREFIX> --code <NAME> --sets-json <RUN>/sets.json --set-code COMMON \
      [--intent S] [--contract-class CONTRACT] [--start-date 2026/01/01] \
      [--intercompany Y|N] [--interproject Y|N] [--description "..."] [--max-len 30]

- The set NAME is read from --sets-json (REST setIdSets) for --set-code; Oracle needs BOTH
  SetCode and SetNameTrans (SetCode alone: "You must enter a valid contract types set").
- Name = code. Every other Y/N option is N. Refuses a code without PREFIX, too long,
  or already in the export.
"""
import argparse, csv, io, json, sys, zipfile
from pathlib import Path

META, TOP = "ASM_SETUP_CSV_METADATA.xml", "OKC_CONTRACT_TYPE.csv"
NFLAGS = ("SignatureRequiredFlag", "LineAutonumberEnabledFlag", "EnableBillingCtrlFlag", "InteractionsEnabledFlag",
          "RelatedKEnabledFlag", "RisksEnabledFlag", "TermsEnabledFlag", "NotifyBeforeExpFlag", "AgreementEnabledFlag",
          "AllowLinesFlag")

ap = argparse.ArgumentParser()
for k in ("--export-dir", "--out", "--prefix", "--code", "--sets-json"):
    ap.add_argument(k, required=True)
ap.add_argument("--set-code", default="COMMON")
ap.add_argument("--intent", default="S")
ap.add_argument("--contract-class", default="CONTRACT")
ap.add_argument("--start-date", default="2026/01/01")
ap.add_argument("--intercompany", default="N", choices=("Y", "N"))
ap.add_argument("--interproject", default="N", choices=("Y", "N"))
ap.add_argument("--description", default="GoSaaS gap fill test contract type")
ap.add_argument("--max-len", type=int, default=30)
a = ap.parse_args()

if not a.code.startswith(a.prefix):
    sys.exit("STOP: code must start with PREFIX")
if len(a.code) > a.max_len:
    sys.exit(f"STOP: code is longer than {a.max_len} characters")
sets = [i for i in json.load(open(a.sets_json, encoding="utf-8")).get("items", []) if i.get("SetCode") == a.set_code]
if len(sets) != 1:
    sys.exit(f"STOP: set code {a.set_code} not found in the setIdSets read")
d = Path(a.export_dir)
files = {}
for p in sorted(d.glob("*.csv")):
    with open(p, encoding="utf-8-sig", newline="") as f:
        r = list(csv.reader(f))
    files[p.name] = (r[0], [])
    if p.name == TOP:
        ki = r[0].index("ContractTypeCode")
        if any(x[ki] == a.code for x in r[1:]):
            sys.exit("STOP: code already in the export")
h = files[TOP][0]
vals = {"ContractTypeCode": a.code, "Name": a.code, "Description": a.description, "Intent": a.intent,
        "ContractClass": a.contract_class, "StartDate": a.start_date, "SetCode": a.set_code,
        "SetNameTrans": sets[0]["SetName"], "InterCompanyFlag": a.intercompany, "InterProjectFlag": a.interproject}
vals.update({k: "N" for k in NFLAGS})
row = [""] * len(h)
for k, v in vals.items():
    if k not in h:
        sys.exit(f"STOP: column {k} missing in {TOP}")
    row[h.index(k)] = v
files[TOP] = (h, [row])
out = Path(a.out)
out.parent.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr(META, (d / META).read_bytes())
    for n, (hh, rows) in files.items():
        s = io.StringIO()
        w = csv.writer(s, quoting=csv.QUOTE_ALL, lineterminator="\n")
        w.writerow(hh)
        w.writerows(rows)
        z.writestr(n, s.getvalue().encode("utf-8"))
        print(f"{n}: {len(rows)} row(s)")
print(f"ZIP: {out}")
