"""Shared helpers for FSM setup CSV ZIP packages (standard library only)."""
import csv, io, re, zipfile

AUDIT = {"CreatedBy", "CreationDate", "LastUpdatedBy", "LastUpdateDate", "LastUpdateLogin", "ProgramUpdateDate"}


def read_zip(path):
    """Return (members, csvs) where csvs = {name: (header, rows as dicts, bom)}."""
    out, members = {}, {}
    with zipfile.ZipFile(path) as z:
        for info in z.infolist():
            data = z.read(info.filename)
            members[info.filename] = (info, data)
            if info.filename.lower().endswith(".csv"):
                text = data.decode("utf-8-sig")
                rows = list(csv.reader(io.StringIO(text)))
                header = rows[0] if rows else []
                body = [dict(zip(header, r)) for r in rows[1:] if r]
                out[info.filename] = (header, body, data.startswith(b"\xef\xbb\xbf"))
    return members, out


def metadata_value(path, tag):
    """Read one simple value (for example SubmittedBy) from ASM_SETUP_CSV_METADATA.xml; never printed."""
    with zipfile.ZipFile(path) as z:
        for n in z.namelist():
            if n.endswith(".xml"):
                t = z.read(n).decode("utf-8", "replace")
                m = re.search(rf"<{tag}>([^<]*)</{tag}>", t)
                if m:
                    return m.group(1)
    return None


def csv_bytes(header, rows, bom):
    buf = io.StringIO()
    w = csv.writer(buf, quoting=csv.QUOTE_ALL, lineterminator="\n")
    w.writerow(header)
    for r in rows:
        w.writerow([r.get(c, "") for c in header])
    data = buf.getvalue().encode("utf-8")
    return (b"\xef\xbb\xbf" + data) if bom else data
