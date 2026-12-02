"""Added by GoSaaS, not part of official FSCR. Gap fill, Maintenance, 2026-12-02.
Create NEW item-less maintenance assets from a small CSV through REST installedBaseAssets (FSCR's own client via
rest_call.py). For each row: GET by AssetNumber first; skip (never update) if it exists; else POST once; then GET
again to prove it. Never prints tokens, server addresses or user names.

CSV columns (header required): AssetNumber,Description,OperatingOrganizationCode,UOMCode
Every AssetNumber must start with --prefix. Rows are created with ItemRequiredFlag false, ItemId 0, Quantity 1,
CurrentLocationContextCode ORA_UNKNOWN, MaintainableFlag false and NewWoAllowedFlag false (VERIFIED: the minimum
Oracle accepts for an item-less asset; no work order can be created for it).

Usage: python3 asset_upload.py <FSCR_ROOT> <assets.csv> --prefix PREFIX --run <RUN_DIR> [--dry-run]
Exit 0 when every row exists at the end (created now or skipped), else 1.
"""
import argparse, csv, json, os, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = "/fscmRestApi/resources/11.13.18.05/installedBaseAssets"


def call(fscr, run, args, out):
    p = run / out
    if p.exists():
        p.unlink()
    r = subprocess.run([sys.executable, "-B", str(HERE / "rest_call.py"), str(fscr), EP, "--output", str(p),
                        "--token-cache", "auto", "--no-open-browser", "--timeout", "180"] + args,
                       capture_output=True, text=True, cwd=str(fscr))
    if p.exists() and p.stat().st_size:
        return json.load(open(p, encoding="utf-8")), None
    lines = (r.stdout + r.stderr).strip().splitlines()
    return None, (lines[-1][:400] if lines else "no answer")


def get(fscr, run, num, tag):
    d, err = call(fscr, run, ["--query", f"q=AssetNumber='{num}'", "--query", "onlyData=true"], f"get_{tag}.json")
    if err:
        return None, err
    return d.get("items", []), None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("fscr"); ap.add_argument("csv"); ap.add_argument("--prefix", required=True)
    ap.add_argument("--run", required=True); ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    fscr, run = Path(a.fscr).resolve(), Path(a.run).resolve()
    run.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader(open(a.csv, encoding="utf-8-sig")))
    need = {"AssetNumber", "Description", "OperatingOrganizationCode", "UOMCode"}
    if not rows or not need <= set(rows[0]):
        sys.exit(f"CSV needs columns {sorted(need)}")
    bad = 0
    for i, r in enumerate(rows, 1):
        num = r["AssetNumber"].strip()
        if not num.startswith(a.prefix):
            print(f"row {i}: {num}: STOP, does not start with {a.prefix}"); bad += 1; continue
        items, err = get(fscr, run, num, f"{i}_before")
        if err:
            print(f"row {i}: {num}: GET failed: {err}"); bad += 1; continue
        if items:
            print(f"row {i}: {num}: exists already, SKIPPED (never updated)"); continue
        body = {"AssetNumber": num, "Description": r["Description"], "ItemRequiredFlag": False, "ItemId": 0,
                "OperatingOrganizationCode": r["OperatingOrganizationCode"], "MaintainableFlag": False,
                "NewWoAllowedFlag": False, "CurrentLocationContextCode": "ORA_UNKNOWN", "Quantity": 1,
                "UOMCode": r["UOMCode"]}
        bf = run / f"body_{i}.json"; json.dump(body, open(bf, "w", encoding="utf-8"))
        if a.dry_run:
            print(f"row {i}: {num}: would POST (dry run)"); continue
        d, err = call(fscr, run, ["--method", "POST", "--body-file", str(bf)], f"post_{i}.json")
        if err:
            print(f"row {i}: {num}: POST refused: {err}"); bad += 1; continue
        items, err = get(fscr, run, num, f"{i}_after")
        ok = bool(items) and not err
        print(f"row {i}: {num}: CREATED, read back {'count 1' if ok else 'NOT FOUND'}")
        bad += 0 if ok else 1
    print("RESULT:", "PASS" if bad == 0 else f"FAIL ({bad} row(s))")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
