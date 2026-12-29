"""Rebuilds every number. First: the authors' R steps (NOTES.md) and 01_authors.R. Then: python run_all.py, with R15_SOURCE and R15_WORK set. About 30 seconds."""
import subprocess, sys, pathlib
for s in ('02_match.py', '03_checks.py', '03b_checks_with_controls.py', '04_theory.py', '05_added_later.py', '06_site_tables.py'):
    print('==', s, flush=True); subprocess.run([sys.executable, pathlib.Path(__file__).parent / s], check=True)
