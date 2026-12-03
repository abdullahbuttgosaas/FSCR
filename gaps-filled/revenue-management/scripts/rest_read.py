"""Added by GoSaaS, not part of official FSCR. Gap fill, Maintenance, 2026-12-02 (copied for Cost Management, 2026-12-03).
Read-only REST GET of one Oracle Fusion fscmRestApi resource through FSCR's own client (via rest_call.py in this
folder, which shows Oracle's real error text). Prints `count`, `hasMore` and, per item, only the fields you ask for.
Never prints tokens, the server address or audit columns (CreatedBy, LastUpdatedBy hold user names).

Usage (run from anywhere):
  python3 rest_read.py <FSCR_ROOT> <resource path after /fscmRestApi/resources/11.13.18.05/> [name=value ...] --fields A,B,C
Examples:
  python3 rest_read.py <FSCR_ROOT> workAreas "q=WorkAreaCode='MY_CODE'" --fields OrganizationCode,WorkAreaCode
  python3 rest_read.py <FSCR_ROOT> inventoryOrganizations "q=MaintenanceEnabledFlag=true" limit=200 --fields OrganizationCode
Exit 0 = HTTP 200; exit 1 = an error (the last line says why, e.g. `HTTP 404: ...`).
"""
import json, os, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
AUDIT = ("CreatedBy", "LastUpdatedBy", "LastUpdateLogin")


def main():
    args = sys.argv[1:]
    if len(args) < 2 or "--fields" not in args:
        print(__doc__); return 2
    i = args.index("--fields"); fields = [f for f in args[i + 1].split(",") if f and f not in AUDIT]; del args[i:i + 2]
    fscr, res, queries = Path(args[0]).resolve(), args[1], args[2:]
    ep = res if res.startswith("/") else "/fscmRestApi/resources/11.13.18.05/" + res
    fd, out = tempfile.mkstemp(suffix=".json"); os.close(fd); os.remove(out)
    cmd = [sys.executable, "-B", str(HERE / "rest_call.py"), str(fscr), ep, "--output", out,
           "--token-cache", "auto", "--no-open-browser", "--timeout", "120"]
    for q in queries:
        cmd += ["--query", q]
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=str(fscr))
    if not os.path.exists(out) or os.path.getsize(out) == 0:
        msg = (r.stdout + r.stderr).strip().splitlines()
        print(msg[-1][:1500] if msg else "no answer"); return 1
    d = json.load(open(out, encoding="utf-8")); os.remove(out)
    items = d.get("items")
    if items is None:
        print("single:", {k: d.get(k) for k in fields}); return 0
    print("count", d.get("count"), "hasMore", d.get("hasMore"))
    for it in items:
        print({k: it.get(k) for k in fields})
    return 0


if __name__ == "__main__":
    sys.exit(main())
