"""Rebuilds every number: python run_all.py (set R12_RAW to the package's data folder)."""
import subprocess, sys, pathlib
for s in ('01_match.py', '02_checks.py', '03_theory.py', '05_added_later.py', '04_site_tables.py'):
    print('==', s, flush=True); subprocess.run([sys.executable, pathlib.Path(__file__).parent / s], check=True)
