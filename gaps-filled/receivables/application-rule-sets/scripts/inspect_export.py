"""Show the CSV files, columns and row counts of an FSM export ZIP. Never prints audit (user name) columns.
Usage: python inspect_export.py <export.zip> [--rows N]"""
import argparse, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fsmzip import read_zip, AUDIT
ap = argparse.ArgumentParser(); ap.add_argument("zip"); ap.add_argument("--rows", type=int, default=2)
a = ap.parse_args()
_, csvs = read_zip(a.zip)
for name, (header, rows, _) in csvs.items():
    print(f"== {name}: {len(rows)} rows, {len(header)} columns")
    print("   columns:", ", ".join(h for h in header))
    for r in rows[: a.rows]:
        print("   row:", {k: v for k, v in r.items() if v and k not in AUDIT})
