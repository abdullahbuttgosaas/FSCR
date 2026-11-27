"""Supplier import by FBDI through REST erpintegrations (GoSaaS gap fill helper).

Steps (one subcommand each; every call goes through common-features/scripts/rest_call.py,
so Oracle's real error text is shown and no token or server address is printed):

  build    write PozSuppliersInt.csv (ONE new supplier row: CREATE, PROSPECTIVE, your own
           batch id) and zip it as <RUN>/<FILE>.zip
  check    prove the supplier name check works on a known supplier, then count SUP (must be 0)
  bulk     ONE call importBulkData: uploads the zip to the supplier import account
           prc$/supplier$/import$, runs "Load Interface File for Import" (import process 24 =
           suppliers) and then "Import Suppliers" with parameters NEW,N,<your batch id>, so
           only rows of YOUR batch are imported. Prints the load request id.
  status   ESS job status of a request id; with --wait it checks every 20 seconds, up to
           15 times, until SUCCEEDED, ERROR, WARNING or CANCELED (READY, RUNNING, WAIT and
           PAUSED are normal in-between states)
  details  download a job's log/output files; prints the lines about rows, counts, errors;
           with --file it also checks that the CSV Oracle returns equals the CSV you sent
  import   fallback only: submit "Import Suppliers" again for NEW rows of YOUR batch id
  readback REST suppliers q=Supplier='<SUP>' (PASS = one PROSPECTIVE supplier)

The CSV column order comes from Oracle's control file PozSuppliersInt.ctl (156 data
columns; BATCH_ID is column 149). Prints no token, server address or user name.

Usage: python -I supplier_fbdi.py <subcommand> --fscr <FSCR> --rest-call <rest_call.py>
          --run <RUN> [--sup NAME] [--batch ID] [--file NAME] [--request-id N]
"""
from __future__ import annotations

import argparse
import base64
import csv
import io
import json
import re
import subprocess
import sys
import time
import zipfile
from pathlib import Path

API = "/fscmRestApi/resources/11.13.18.05"
ACCOUNT = "prc$/supplier$/import$"
SUPPLIER_IMPORT_PROCESS = "24"  # InterfaceDetails value for suppliers (VERIFIED: loads POZ_SUPPLIERS_INT)
IMP_PKG = "/oracle/apps/ess/prc/poz/supplierImport"
IMP_DEF = "ImportSuppliers"
NCOLS = 156
BATCH_COL = 149
NAME = re.compile(r"[A-Z0-9_]{3,80}")


def rest(a, name, endpoint, *extra):
    out = Path(a.run) / f"{name}.json"
    cmd = [sys.executable, "-B", a.rest_call, a.fscr, endpoint, *extra, "--no-open-browser", "--output", str(out)]
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
    log = p.stdout + p.stderr
    (Path(a.run) / f"{name}.log").write_text(log, encoding="utf-8")
    if p.returncode != 0:
        msg = [l for l in log.splitlines() if l.startswith("HTTP") or "rror" in l]
        raise SystemExit(f"STOP: REST call '{name}' failed: {' | '.join(msg)[-800:] or 'see ' + name + '.log'}")
    return json.loads(out.read_text(encoding="utf-8")) if out.exists() and out.stat().st_size else {}


def post(a, name, body):
    bf = Path(a.run) / f"{name}_body.json"
    bf.write_text(json.dumps(body), encoding="utf-8")
    return rest(a, name, f"{API}/erpintegrations", "--method", "POST", "--body-file", str(bf.resolve()))


def need(a, *keys):
    for k in keys:
        v = getattr(a, k)
        if not v:
            raise SystemExit(f"STOP: --{k.replace('_', '-')} is needed")
        if k in ("sup", "batch", "file") and not NAME.fullmatch(v):
            raise SystemExit(f"STOP: --{k} must be upper case letters, digits and underscores (3 to 80)")


def cmd_build(a):
    need(a, "sup", "batch", "file")
    row = [""] * NCOLS
    row[0], row[1], row[5], row[6], row[8] = "CREATE", a.sup, "Corporation", "Supplier", "PROSPECTIVE"
    row[BATCH_COL - 1] = a.batch
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\n").writerow(row)
    z = Path(a.run) / f"{a.file}.zip"
    if z.exists():
        raise SystemExit(f"STOP: {z.name} exists already; use a new --file name")
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("PozSuppliersInt.csv", buf.getvalue())
    print(f"built {z.name}: PozSuppliersInt.csv, 1 row: CREATE, {a.sup}, Corporation, Supplier, PROSPECTIVE, "
          f"batch {a.batch} (column {BATCH_COL} of {NCOLS})")


def cmd_check(a):
    need(a, "sup")
    any_ = rest(a, "any", f"{API}/suppliers", "--query", "limit=1", "--query", "onlyData=true", "--query", "fields=Supplier")
    known = any_["items"][0]["Supplier"].replace("'", "''")
    c = rest(a, "control", f"{API}/suppliers", "--query", f"q=Supplier='{known}'", "--query", "onlyData=true", "--query", "fields=SupplierId")
    b = rest(a, "before", f"{API}/suppliers", "--query", f"q=Supplier='{a.sup}'", "--query", "onlyData=true", "--query", "fields=SupplierId")
    print(("check works" if c["count"] >= 1 else "STOP: the name check does not find a known supplier")
          + (" | SUP is new" if b["count"] == 0 else f" | STOP: SUP exists ({b['count']})"))


def cmd_bulk(a):
    need(a, "file", "batch")
    z = Path(a.run) / f"{a.file}.zip"
    if (Path(a.run) / "bulk.json").exists():
        raise SystemExit("STOP: bulk was already sent from this RUN folder; never send twice (check status/readback first)")
    body = {"OperationName": "importBulkData", "DocumentContent": base64.b64encode(z.read_bytes()).decode(),
            "ContentType": "zip", "FileName": z.name, "DocumentAccount": ACCOUNT,
            "JobName": f"{IMP_PKG},{IMP_DEF}", "ParameterList": f"NEW,N,{a.batch}",
            "JobOptions": f"InterfaceDetails={SUPPLIER_IMPORT_PROCESS},ImportOption=Y,PurgeOption=N,ExtractFileType=ALL"}
    r = post(a, "bulk", body)
    print(f"bulk accepted: load request id {r.get('ReqstId')} (file {z.name}, Import Suppliers NEW,N,{a.batch})")


END = ("SUCCEEDED", "ERROR", "WARNING", "CANCELED", "CANCELLED", "EXPIRED")


def cmd_status(a):
    need(a, "request_id")
    tries = 15 if a.wait else 1
    for i in range(tries):
        r = rest(a, f"status_{a.request_id}", f"{API}/erpintegrations", "--query",
                 f"finder=ESSJobStatusRF;requestId={a.request_id}", "--query", "onlyData=true")
        st = (r.get("items") or [{}])[0].get("RequestStatus") or "UNKNOWN"
        print(f"request {a.request_id}: {st}")
        if st.upper() in END:
            return
        if i < tries - 1:
            time.sleep(20)
    if a.wait:
        print(f"STOP: request {a.request_id} not finished after {tries} checks (5 minutes); report it, do not send again")


def cmd_details(a):
    need(a, "request_id")
    r = rest(a, f"details_{a.request_id}", f"{API}/erpintegrations", "--query",
             f"finder=ESSJobExecutionDetailsRF;requestId={a.request_id},fileType=ALL", "--query", "onlyData=true")
    d = Path(a.run) / f"details_{a.request_id}"
    d.mkdir(exist_ok=True)
    names = []
    for x in r.get("items", []):
        if x.get("DocumentContent"):
            with zipfile.ZipFile(io.BytesIO(base64.b64decode(x["DocumentContent"]))) as zf:
                zf.extractall(d)
                names = zf.namelist()
    print(f"details of {a.request_id}: {len(names)} file(s)")
    pat = re.compile(r"(row|record|count|reject|error|fail|transferred|batch id|import options)", re.I)
    skip = re.compile(r"(http|@|user|token|constant|sql string|char|bind array|space allocated|purge)", re.I)
    for f in sorted(d.glob("*.log")):
        for line in f.read_text(encoding="utf-8", errors="replace").splitlines():
            if pat.search(line) and not skip.search(line):
                print(f"  {f.name}: {line.strip()[:160]}")
    if a.file and (d / "PozSuppliersInt.csv").exists():
        sent = zipfile.ZipFile(Path(a.run) / f"{a.file}.zip").read("PozSuppliersInt.csv")
        got = (d / "PozSuppliersInt.csv").read_bytes()
        print("UPLOAD CHECK:", "PASS (the CSV Oracle took from the import account equals the CSV sent)" if sent == got
              else "FAIL (the returned CSV differs)")


def cmd_import(a):
    need(a, "batch")
    r = post(a, "import", {"OperationName": "submitESSJobRequest", "JobPackageName": IMP_PKG, "JobDefName": IMP_DEF,
                           "ESSParameters": f"NEW,N,{a.batch}"})
    print(f"import submitted: request id {r.get('ReqstId')} (Import Suppliers NEW,N,{a.batch})")


def cmd_readback(a):
    need(a, "sup")
    r = rest(a, "readback", f"{API}/suppliers", "--query", f"q=Supplier='{a.sup}'", "--query", "onlyData=true")
    items = r.get("items", [])
    for x in items:
        print({k: x.get(k) for k in ("Supplier", "SupplierNumber", "BusinessRelationshipCode", "TaxOrganizationTypeCode",
                                     "SupplierTypeCode", "Status", "CreationSourceCode")})
    print("READBACK:", "PASS" if len(items) == 1 and items[0].get("BusinessRelationshipCode") == "PROSPECTIVE" else "FAIL")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["build", "check", "bulk", "status", "details", "import", "readback"])
    for k in ("--fscr", "--rest-call", "--run"):
        ap.add_argument(k, required=True)
    for k in ("--sup", "--batch", "--file", "--request-id"):
        ap.add_argument(k)
    ap.add_argument("--wait", action="store_true", help="status: check every 20 s, up to 15 times, until the job ends")
    a = ap.parse_args()
    Path(a.run).mkdir(parents=True, exist_ok=True)
    globals()["cmd_" + a.cmd](a)


if __name__ == "__main__":
    main()
