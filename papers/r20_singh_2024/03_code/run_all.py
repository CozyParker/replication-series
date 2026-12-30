"""Rebuilds every number. Set R20_SOURCE to the unzipped folder 3-replication. Then: python run_all.py. About one minute."""
import subprocess, sys, pathlib
H=pathlib.Path(__file__).resolve().parent
for s in ('01_match.py','02_checks.py','03_flag.py','04_theory.py','05_added.py','06_added2.py','08_after_audit.py','07_tables.py'): print('==',s,flush=True); subprocess.run([sys.executable,'-W','ignore',s],check=True,cwd=H)
