"""Read-only REST GET through FSCR's client; prints only the fields asked for (no links, no server address).
Usage: python rest_read.py --fscr-root <FSCR root> <path> [--q "<q filter>"] [--fields A,B] [--limit N]"""
import argparse, json, os, re, subprocess, sys, tempfile
ap = argparse.ArgumentParser(); ap.add_argument("--fscr-root", required=True); ap.add_argument("path")
ap.add_argument("--q"); ap.add_argument("--fields"); ap.add_argument("--limit", default="25")
a = ap.parse_args()
q = ["onlyData=true", f"limit={a.limit}"] + ([f"q={a.q}"] if a.q else []) + ([f"fields={a.fields}"] if a.fields else [])
out = tempfile.mktemp(suffix=".json")
cmd = [sys.executable, os.path.join(a.fscr_root, "core/fusion-api/rest-api-client/scripts/fusion_rest_client.py"),
       "--method", "GET", a.path, "--output", out, "--no-open-browser"]
for x in q: cmd += ["--query", x]
r = subprocess.run(cmd, capture_output=True, text=True, cwd=a.fscr_root)
if r.returncode or not os.path.exists(out):
    print("GET failed, exit", r.returncode); msg = re.sub(r"https?://[^/\s]+", "<host>", r.stderr or r.stdout); msg = re.sub(r"[\w.-]*\.(?:com|net|org|cloud)\b", "<host>", msg); print(msg[-400:].encode("ascii", "replace").decode()); sys.exit(1)
d = json.load(open(out)); os.remove(out)
items = d.get("items", d if isinstance(d, list) else [d])
for it in items:
    it = {k: v for k, v in it.items() if k != "links" and not isinstance(v, (dict, list))}
    print(json.dumps(it, ensure_ascii=False))
print(f"count={len(items)} hasMore={d.get('hasMore')}")
