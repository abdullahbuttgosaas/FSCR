"""Added by GoSaaS, not part of official FSCR. Offline: no Oracle call.

Scan gap-fill output files for things that must never be shared: server addresses,
environment names, the submitting user name of an export (read at run time from any
ASM_SETUP_CSV_METADATA.xml under --meta-root, never printed), tokens and e-mail addresses.

  python -I scan_evidence.py <folder> [<folder> ...] --meta-root <WORK runs folder> [--env-file <fusionEnv.properties>]

Prints only file names and the KIND of hit, never the value. Exit 1 on any hit.
"""
import argparse, re, sys
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("folders", nargs="+")
ap.add_argument("--meta-root", required=True)
ap.add_argument("--env-file")
a = ap.parse_args()

secrets = {}
for m in Path(a.meta_root).rglob("ASM_SETUP_CSV_METADATA.xml"):
    for v in re.findall(rb"<SubmittedBy>([^<]+)</SubmittedBy>", m.read_bytes()):
        secrets[v.decode("utf-8", "replace").strip()] = "user name"
if a.env_file:
    for line in Path(a.env_file).read_text(encoding="utf-8").splitlines():
        k, sep, v = line.partition("=")
        v = v.strip()
        if sep and v and k.strip() in ("environment", "restBaseUrl", "clientId", "fs_restBaseUrl", "cdp_restBaseUrl"):
            secrets[v] = "environment value (" + k.strip() + ")"
            if k.strip() == "restBaseUrl":
                host = re.sub(r"^https?://", "", v).split("/")[0]
                if host:
                    secrets[host] = "server address"
pats = [(re.compile(r"https?://", re.I), "URL"),
        (re.compile(r"oraclecloud\.com", re.I), "server address"),
        (re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), "e-mail address"),
        (re.compile(r"eyJ[A-Za-z0-9_-]{20,}"), "token"),
        (re.compile(r"(?i)bearer\s+[A-Za-z0-9._-]{10,}"), "token")]
hits = 0
for f in a.folders:
    for p in Path(f).rglob("*"):
        if not p.is_file() or p.suffix.lower() not in (".md", ".txt", ".csv", ".py", ".json"):
            continue
        t = p.read_text(encoding="utf-8", errors="replace")
        kinds = set()
        for s, kind in secrets.items():
            if len(s) >= 4 and s in t:
                kinds.add(kind)
        for rx, kind in pats:
            if rx.search(t):
                kinds.add(kind)
        if kinds:
            hits += 1
            print(f"HIT {p}: {', '.join(sorted(kinds))}")
print(f"SCAN: {'FAIL' if hits else 'PASS'} ({hits} file(s) with hits; {len(secrets)} private values checked)")
sys.exit(1 if hits else 0)
