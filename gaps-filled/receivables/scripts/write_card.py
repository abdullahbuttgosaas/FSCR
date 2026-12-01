"""Write STATUS.md, CHANGELOG.md and evidence text files for one task from a JSON spec.
Usage: python write_card.py <spec.json>
spec keys: gf, folder, batch, status fields (task_code ... notes in order), changelog (text), evidence {01_missing: text, ...}"""
import json, os, re, sys
s = json.load(open(sys.argv[1], encoding="utf-8"))
keys = ["task_code", "task_name", "module", "status", "filled_by", "date", "minutes_to_write", "minutes_to_test",
        "waiting_minutes", "fresh_claude_pass", "route", "depends_on", "test_records", "notes"]
d = os.path.join(s["gf"], s["folder"])
open(os.path.join(d, "STATUS.md"), "w", encoding="utf-8").write("".join(f"{k}: {s['status_fields'][k]}\n" for k in keys))
open(os.path.join(d, "CHANGELOG.md"), "w", encoding="utf-8").write(s["changelog"])
ev = os.path.join(s["gf"], "evidence", f"batch-{s['batch']}", s["status_fields"]["task_code"].replace(":", "_"))
os.makedirs(ev, exist_ok=True)
bad = re.compile(r"https?://|oraclecloud|etia|Configuration\.TEST|SubmittedBy|Submitted By|@", re.I)
for name, text in s["evidence"].items():
    if bad.search(text):
        sys.exit(f"evidence {name} holds a forbidden string")
    open(os.path.join(ev, name + ".txt"), "w", encoding="utf-8").write(text)
print("card written:", s["folder"], "evidence:", len(s["evidence"]))
