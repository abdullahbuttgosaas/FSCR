"""Added by GoSaaS, not part of official FSCR. Gap fill, Cost Management, 2026-12-03.
List the cost organizations the SIGNED-IN account has a data grant on (security context "Cost organization").
Cost import rows that name a cost organization (for example overhead cost element groups) are refused with
"The value of the attribute CostOrganizationId isn't valid" for any other cost organization.

The signed-in user name is read at run time from the SubmittedBy value in an FSM export's metadata (any task
export made with the same sign-in) and is never printed. Prints only role and cost organization names.

Usage: python3 cost_org_access.py <FSCR_ROOT> <any export.zip made with this sign-in>
Read only (one REST GET of dataSecurities)."""
import json, os, re, subprocess, sys, tempfile, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    if len(sys.argv) != 3:
        print(__doc__); return 2
    fscr, zp = sys.argv[1], sys.argv[2]
    z = zipfile.ZipFile(zp)
    user = None
    for n in z.namelist():
        if n.lower().endswith(".xml"):
            m = re.search(r"<SubmittedBy>([^<]+)</SubmittedBy>", z.read(n).decode("utf-8", "ignore"))
            if m:
                user = m.group(1)
    if not user:
        print("SubmittedBy not found in the export metadata"); return 1
    fd, out = tempfile.mkstemp(suffix=".json"); os.close(fd); os.remove(out)
    cmd = [sys.executable, "-B", str(HERE / "rest_call.py"), fscr, "/fscmRestApi/resources/11.13.18.05/dataSecurities",
           "--output", out, "--token-cache", "auto", "--no-open-browser", "--timeout", "120",
           "--query", f"q=Userrf='{user}'", "--query", "limit=500"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    try:
        d = json.load(open(out, encoding="utf-8"))
    except Exception:
        print("REST call failed (exit", r.returncode, "); sign in again if it was 401/403"); return 1
    finally:
        if os.path.exists(out):
            os.remove(out)
    rows = [i for i in d.get("items", []) if i.get("SecurityContext") == "Cost organization" and i.get("ActiveFlag") is not False]
    print(f"cost organization grants of the signed-in account: {len(rows)}")
    for i in rows:
        print(f"  role: {i.get('RoleNameCr')} | cost organization: {i.get('SecurityContextValue')}")
    return 0 if rows else 1


if __name__ == "__main__":
    sys.exit(main())
