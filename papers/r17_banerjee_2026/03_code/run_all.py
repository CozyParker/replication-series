"""Rebuilds every number. Set R17_SOURCE to the unzipped folder Replication_package. Then: python run_all.py. About four minutes."""
import subprocess, sys, pathlib
for s in ('01_match.py', '02_checks.py', '03_draws.py', '04_theory.py', '05_added_later.py', '05b_after_audit.py', '06_tables.py'): print('==', s, flush=True); subprocess.run([sys.executable, '-W', 'ignore', pathlib.Path(__file__).parent / s], check=True)
