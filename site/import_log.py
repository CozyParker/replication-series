"""Copy the reliability log from the project folder into log/, for the website.

python site/import_log.py <reliability-log folder>
Leaves out the `record` column, which points to private files. Commit the result.
"""
import csv, json, sys
from pathlib import Path

src, out = Path(sys.argv[1]), Path(__file__).resolve().parent.parent / "log"
out.mkdir(exist_ok=True)
rows = list(csv.DictReader(open(src / "errors.csv", encoding="utf-8")))
if any(None in r for r in rows):
    sys.exit("errors.csv: a row has too many fields; put quotes around text with commas")
old = out / "errors.csv"
if old.exists():
    lost = {r["id"] for r in csv.DictReader(open(old, encoding="utf-8"))} - {r["id"] for r in rows}
    if lost:
        sys.exit(f"public entries must not disappear: {sorted(lost)}")
with open(old, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, [k for k in rows[0] if k != "record"], extrasaction="ignore", lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print(f"{len(rows)} entries copied. log/pieces.json is written by hand.")
