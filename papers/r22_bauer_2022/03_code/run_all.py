"""Rebuilds every number. Set R22_SOURCE to the package's data folder. Then: python run_all.py. About 30 seconds."""
import subprocess, sys, pathlib
H=pathlib.Path(__file__).resolve().parent
for s in ('01_match.py','02_checks.py','03_theory.py','04_added.py','05_tables.py'): print('==',s,flush=True); subprocess.run([sys.executable,'-W','ignore',s],check=True,cwd=H)
