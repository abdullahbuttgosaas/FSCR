"""Added by GoSaaS, not part of official FSCR. Gap fill, Inventory Management, sitting 7 (AB), 2026-12-07. Offline: no Oracle call.
Builds rows.json with ONE new document output preference line for an own test inventory organization, under an
existing header (job) of a read-only export of ORA_MANAGE_INVENTORY_DOCUMENT_OUTPUT_PREFERENCES or
ORA_MANAGE_SHIPPING_DOCUMENT_OUTPUT_PREFERENCES (both use ORA_SHIPPING_DOCUMENT_OUTPUT_PREFERENCE_HEADER/LINE.csv).
The six header key columns are copied from the header row of <JOB_NAME>; the line prints one portrait,
single-sided copy on <PRINTER>. The job must have exactly ONE header row in the export (the builder's
--keep-parent copies every header row of that job name), with no end date.
Usage: python doc_pref_rows.py <export zip> <JOB_NAME> <ORG> <PRINTER> <out rows.json> [--subinventory <CODE>]
Without arguments after the zip (python doc_pref_rows.py <zip>) it lists the jobs, their header count and end date.
Prints only job names, organization codes and counts (no user names, no addresses).
"""
import csv, io, json, sys, zipfile

H, L = "ORA_SHIPPING_DOCUMENT_OUTPUT_PREFERENCE_HEADER.csv", "ORA_SHIPPING_DOCUMENT_OUTPUT_PREFERENCE_LINE.csv"
K = ["JobLayout", "JobName", "JobPackageName", "JobSetName", "JobSetPackageName", "StartDateActive"]
P = "ORA_SHIPPING_DOCUMENT_OUTPUT_PREFERENCE_HEADER."


def main():
    a = sys.argv[1:]
    sub = None
    if "--subinventory" in a:
        i = a.index("--subinventory"); sub = a[i + 1]; del a[i:i + 2]
    if not a:
        print(__doc__); return 2
    z = zipfile.ZipFile(a[0])
    hdr = list(csv.DictReader(io.StringIO(z.read(H).decode("utf-8-sig"))))
    lines = list(csv.DictReader(io.StringIO(z.read(L).decode("utf-8-sig"))))
    if len(a) == 1:
        jobs = {}
        for h in hdr:
            jobs.setdefault(h["JobName"], []).append(h)
        for j, hs in jobs.items():
            print(f"job {j}: headers {len(hs)}, end dates {[h['EndDateActive'] or 'none' for h in hs]}")
        return 0
    if len(a) != 5:
        print(__doc__); return 2
    _, job, org, printer, out = a
    hs = [h for h in hdr if h["JobName"] == job]
    if len(hs) != 1 or hs[0]["EndDateActive"]:
        print(f"STOP: job {job} has {len(hs)} header rows (want exactly 1 with no end date); choose another job"); return 1
    if any(l.get("OrganizationCode") == org and l[P + "JobName"] == job for l in lines):
        print(f"STOP: {org} already has a line for job {job}; a load would update it"); return 1
    row = {P + k: hs[0][k] for k in K}
    row.update({"PrinterName": printer, "OrganizationCode": org, "PrintNumberOfCopies": "1",
                "PrintOrientation": "ORA_WSH_DOC_ORIENT_PORTRAIT", "PrintSide": "ORA_WSH_DOC_PRINT_SINGLE_SIDE"})
    if sub:
        row["SubinventoryCode"] = sub
    json.dump({L: [row]}, open(out, "w", encoding="utf-8"), indent=1)
    print(f"wrote {out}: 1 line for {org} under job {job}" + (f", subinventory {sub}" if sub else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
