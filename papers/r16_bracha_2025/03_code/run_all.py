"""Rebuilds every number. Set R16_SOURCE (the unzipped Zenodo package) and R16_CPI (consumer prices from 1913). Then: python run_all.py. About six minutes."""
import subprocess, sys, pathlib
for s in ('01_match.py', '02_checks.py', '03_theory.py', '04_added_later.py', '05_tables.py', '06_after_audit.py'):
    print('==', s, flush=True); subprocess.run([sys.executable, pathlib.Path(__file__).parent / s], check=True)
