"""Copy published macro posts into the site, without internal notes.

python site/import_macro.py <macro-tracker folder>
Reads 05_content/published/*.md and each post's chart table. Keeps the public fields and the
post text; drops audit notes, comments and file paths. A post is copied only if it is marked
published, passed its audit, has an approver and has a LinkedIn link.
"""
import re, shutil, sys
from pathlib import Path

KEEP = ("indicator_id", "period", "release_date", "published_date", "linkedin_url", "alt_text")
src = Path(sys.argv[1])
out = Path(__file__).resolve().parent.parent / "macro" / "posts"
out.mkdir(parents=True, exist_ok=True)
for f in sorted((src / "05_content" / "published").glob("20*.md")):
    _, head, body = f.read_text("utf-8").split("---\n", 2)
    meta = dict(line.split(": ", 1) for line in head.strip().splitlines() if ": " in line)
    if meta.get("status") != "published" or meta.get("audit_status") != "pass" or not meta.get("approved_by") or not meta.get("linkedin_url"):
        print("skipped, not published and approved:", f.name)
        continue
    body = re.sub(r"[ \t]*<!--.*?-->", "", body, flags=re.S).strip()
    if "<!--" in body or "-->" in body or "02_raw" in body:
        sys.exit(f"{f.name}: an internal note is left in the text")
    (out / f.name).write_text("---\n" + "".join(f"{k}: {meta[k]}\n" for k in KEEP) + "---\n" + body + "\n", "utf-8")
    shutil.copyfile(src / meta["table"], out / f"{f.stem}.csv")
    print("copied", f.name)
