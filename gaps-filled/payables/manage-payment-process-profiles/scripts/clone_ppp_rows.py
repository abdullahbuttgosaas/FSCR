"""Build rows.json for a NEW payment process profile by cloning one existing profile from a read-only export.

Copies every row of the source profile (all 9 CSVs), drops who/date columns, renames the profile code, the
profile name and the account-level payment profile name, and replaces the usage rules
(IBY_PAYMENT_PROCESS_PROFILE.csv) with: PAYMENT_METHOD = --payment-method, and "all" for INTERNAL_BANK_ACCOUNT,
CURRENCY_CODE and PAYER_ORG. Seeded flags are set to N. Nothing is sent to Oracle.

Usage:
  python3 clone_ppp_rows.py --export before.zip --source-code <SRC_CODE> --code <NEW_CODE> --name "<NEW NAME>" \
      --payment-method <PM_CODE> --start-date YYYY/MM/DD --out rows.json
Standard library only. Prints only file names and row counts.
"""
import argparse, csv, io, json, re, sys, zipfile

WHO = re.compile(r"(CreatedBy|CreationDate|LastUpdatedBy|LastUpdateDate|LastUpdateLogin)$")
TOP = "ORA_IBY_PAYMENT_PROCESS_PROFILE.csv"
USAGE = "IBY_PAYMENT_PROCESS_PROFILE.csv"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--export", required=True)
    ap.add_argument("--source-code", required=True)
    ap.add_argument("--code", required=True)
    ap.add_argument("--name", required=True)
    ap.add_argument("--payment-method", required=True)
    ap.add_argument("--start-date", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    z = zipfile.ZipFile(a.export)
    src = a.source_code
    top_rows = list(csv.DictReader(io.StringIO(z.read(TOP).decode("utf-8-sig"))))
    srow = [r for r in top_rows if r["SystemProfileCode"] == src]
    if not srow:
        sys.exit("source profile not found in the export")
    if any(r["SystemProfileCode"] == a.code for r in top_rows):
        sys.exit("the new code already exists in the export: choose another one")
    old_name = srow[0]["SystemProfileName"]
    out = {}
    for n in z.namelist():
        if not n.endswith(".csv"):
            continue
        rows = list(csv.DictReader(io.StringIO(z.read(n).decode("utf-8-sig"))))
        mine = [r for r in rows if r.get("SystemProfileCode") == src
                or r.get("ORA_IBY_PAYMENT_PROCESS_PROFILE.SystemProfileCode") == src]
        if not mine:
            continue
        new = []
        for r in mine:
            d = {}
            for k, v in r.items():
                if WHO.search(k) or v == "":
                    continue
                if k.endswith("SystemProfileCode"):
                    v = a.code
                elif k.endswith("SystemProfileName") or k.endswith("PaymentProfileName"):
                    v = a.name
                elif k.endswith("SystemProfileDescription"):
                    v = a.name
                elif k == "SeededFlag":
                    v = "N"
                elif k.endswith("StartDate") and v:
                    v = a.start_date
                d[k] = v
            if n == TOP:
                d.pop("Suffix", None)  # a payment system suffix belongs to the source profile
            new.append(d)
        if n == USAGE:
            base = {"ORA_IBY_PAYMENT_PROCESS_PROFILE.SystemProfileCode": a.code, "SystemProfileCode": a.code,
                    "SeededFlag": "N"}
            new = [dict(base, ApplicableTypeCode="PAYMENT_METHOD", ApplicableValueTo=a.payment_method),
                   dict(base, ApplicableTypeCode="INTERNAL_BANK_ACCOUNT"),
                   dict(base, ApplicableTypeCode="CURRENCY_CODE"),
                   dict(base, ApplicableTypeCode="PAYER_ORG")]
        out[n] = new
    if old_name and old_name == a.name:
        sys.exit("new name equals the source name")
    json.dump(out, open(a.out, "w", encoding="utf-8"), indent=1)
    print("rows:", ", ".join("%s %d" % (k, len(v)) for k, v in sorted(out.items())))


if __name__ == "__main__":
    main()
