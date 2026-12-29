"""Rebuilds every number: python run_all.py (set R14_RAW to the package's folder "input"). About a minute."""
import subprocess, sys, pathlib
for s in ('01_match.py', '02_checks.py', '03_theory.py', '04_added_later.py', '05_payment.py', '07_added_after_audit.py', '06_site_tables.py'):
    print('==', s, flush=True); subprocess.run([sys.executable, pathlib.Path(__file__).parent / s], check=True)
