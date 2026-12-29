"""Rebuilds every number: python run_all.py (set R11_RAW to the folder with conflictexposure.dta)."""
import subprocess, sys, pathlib
for s in ('01_match.py', '02_checks.py', '03_theory.py', '05_added_later.py', '04_site_tables.py'):
    p = pathlib.Path(__file__).parent / s
    if p.exists(): print('==', s, flush=True); subprocess.run([sys.executable, p], check=True)
