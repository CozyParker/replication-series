"""Rebuilds every number: python run_all.py (set R10_RAW to the folder with Replication_ISQ_2025.dta)."""
import subprocess, sys, pathlib
for s in ('01_match.py', '02_checks.py', '03_theory.py', '04_site_tables.py', '05_added_later.py'):
    print('==', s, flush=True); subprocess.run([sys.executable, pathlib.Path(__file__).parent / s], check=True)
