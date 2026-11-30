"""Added by GoSaaS, not part of official FSCR. Gap fill, Expenses, 2026-11-30. Offline: no Oracle call.

Counts the rows of ONE export CSV that match every Column=value given (for example BuName + SettingCode),
so you can prove a business unit has no row for a code yet (a row for an existing unit + code would UPDATE it).
Prints only the count; never prints the rows (CreatedBy / LastUpdatedBy hold user names).

Usage: python -I bu_rows.py <CSV file> Column=value [Column=value ...] [--must-be-zero]
--must-be-zero: exit code 1 and the word STOP when the count is not 0.
"""
import csv
import sys

args = [a for a in sys.argv[1:] if a != "--must-be-zero"]
must = "--must-be-zero" in sys.argv
if len(args) < 2:
    sys.exit(__doc__)
path, conds = args[0], [a.partition("=") for a in args[1:]]
with open(path, encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))
for c, _, _ in conds:
    if rows and c not in rows[0]:
        sys.exit(f"STOP: column {c!r} is not in the file")
n = sum(1 for r in rows if all(r.get(c, "") == v for c, _, v in conds))
label = " + ".join(f"{c}={v}" for c, _, v in conds)
print(f"{n} row(s) for {label}")
if must and n:
    print("STOP: the row already exists; a new row would update it. Use another business unit or code.")
    sys.exit(1)
