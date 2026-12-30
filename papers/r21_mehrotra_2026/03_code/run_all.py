"""Rebuilds every number. Set R21_SOURCE to the folder with the three data files. Then: python run_all.py. About 20 seconds."""
import subprocess, sys, pathlib
H=pathlib.Path(__file__).resolve().parent
for s in ('01_match.py','02_checks.py','03_theory.py','04_added.py','05_tables.py','06_random_p.py'): print('==',s,flush=True); subprocess.run([sys.executable,'-W','ignore',s],check=True,cwd=H)
