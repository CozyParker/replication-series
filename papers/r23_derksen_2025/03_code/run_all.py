"""Rebuilds every number. Set R23_SOURCE to the folder of the authors' package. Then: python run_all.py. About two minutes."""
import subprocess, sys, pathlib
H=pathlib.Path(__file__).resolve().parent
for s in ('01_match.py','02_checks.py','03_theory.py','04_added.py','05_tables.py'): print('==',s,flush=True); subprocess.run([sys.executable,'-W','ignore',s],check=True,cwd=H)
