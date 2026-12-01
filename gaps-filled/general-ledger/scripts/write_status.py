"""Write STATUS.md (keys in the required order) for one task folder.
python3 write_status.py <task-folder> key=value ... (missing keys are left empty)"""
import os, sys
KEYS = ["task_code", "task_name", "module", "status", "filled_by", "date", "minutes_to_write", "minutes_to_test",
        "waiting_minutes", "fresh_claude_pass", "route", "depends_on", "test_records", "notes"]
d = dict(a.split("=", 1) for a in sys.argv[2:])
bad = set(d) - set(KEYS)
if bad:
    sys.exit(f"unknown keys {bad}")
path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), sys.argv[1], "STATUS.md")
open(path, "w", encoding="utf-8").write("".join(f"{k}: {d.get(k, '')}\n" for k in KEYS))
print("wrote", path)
