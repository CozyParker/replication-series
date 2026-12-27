"""Verify the raw files. Missing files are listed with their download page."""
import hashlib, sys
import config as c
bad = 0
for name, (sha, url) in c.RAW_FILES.items():
    p = c.RAW / name
    if not p.exists():
        print(f"MISSING  {name}: download from {url}"); bad = 1; continue
    ok = hashlib.sha256(p.read_bytes()).hexdigest() == sha
    print("OK      " if ok else "CHANGED ", name)
    bad |= (not ok and name != "wb_renewable_share_1995_2020.json")  # the World Bank revises this series
sys.exit(bad)
