"""Print only the safe lines of an FSM import process log: per-object row counts, totals and row error messages.
Lines with "Submitted By" (a user name) are never printed.
Usage: python log_summary.py <..._process_log.txt>"""
import re, sys
t = open(sys.argv[1], encoding="utf-8", errors="replace").read().replace("\\r\\n", "\n").replace("\\/", "/")
for line in t.splitlines():
    s = line.strip()
    if not s or "Submitted By" in s or "Environment:" in s or "environment" in s.lower():
        continue
    if re.search(r"rows were processed|Total Objects|Detail Object|Business object|error|failed|JBO-|exceeds|required|invalid|not valid", s, re.I):
        print(s[:400])
