"""Added by GoSaaS, not part of official FSCR. Gap fill, Inventory Management sitting 8 (AB), 2026-12-07. Offline.

Prints the Oracle messages (FND-nnnn, JBO-nnnnn, ORA-nnnnn with their text) found in an FSCR import process log.
check_import_log.py shows the status lines; for flexfield (SDF) loads the real reason is inside one long line
("ATGT2P: SDF Upload Failure ..."), which this script extracts. User names are never printed.

Usage: python3 log_messages.py <process_log.txt>
"""
import re, sys


def main():
    if len(sys.argv) != 2:
        print(__doc__); return 2
    t = open(sys.argv[1], encoding="utf-8", errors="ignore").read()
    t = t.replace("\\r\\n", "\n").replace("\\n", "\n").replace("\\/", "/")
    t = re.sub(r"Submitted By: [^\n]*", "Submitted By: <hidden>", t)
    t = re.sub(r"https?://\S+", "<url>", t)
    seen = []
    for m in re.finditer(r"<NUMBER>([A-Z]+-\d+)</NUMBER><TEXT>(.*?)</TEXT>.*?<DETAILS>(.*?)</DETAILS>", t, re.S):
        s = f"{m.group(1)}: {m.group(2).strip()} | {m.group(3).strip()}"
        if s not in seen: seen.append(s)
    for m in re.finditer(r"((?:JBO|ORA|FND)-\d+[^\n<]{0,300})", t):
        s = m.group(1).strip()
        if "Failed to validate" in s or any(s[:9] in x for x in seen): continue
        if s not in seen: seen.append(s)
    for s in seen[:15]:
        print(s)
    print(f"messages: {len(seen)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
