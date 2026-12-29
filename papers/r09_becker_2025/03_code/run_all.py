"""Rebuilds every number: python run_all.py (set R09_RAW to the folder with WVS.dta and EA.dta)."""
import subprocess, sys, pathlib
for s in ('01_match.py', '02_checks.py', '03_theory.py', '04_after_the_lock.py', '05_site_tables.py'):
    print('==', s, flush=True); subprocess.run([sys.executable, pathlib.Path(__file__).parent / s], check=True)
