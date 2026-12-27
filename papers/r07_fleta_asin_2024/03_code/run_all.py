"""Rebuild everything from the raw files: python run_all.py"""
import shutil, subprocess, sys
from pathlib import Path
here = Path(__file__).resolve().parent
steps = [["01_check_raw.py"], ["02_clean_projects.py"], ["03_merge_country.py"], ["04_check_sample.py"], ["05_estimate.py", "headline"],
         ["05_estimate.py", "all"], ["07_compare.py"], ["08_robustness.py"], ["09_theory.py"], ["11_post_chart.py"]]
for s in steps:
    print("\n==", *s, flush=True); subprocess.run([sys.executable, "-W", "ignore", *s], cwd=here, check=True)
if shutil.which("Rscript"):
    for f in ("06_crosscheck.R", "10_theory_check.R"):
        print("\n==", f, flush=True); subprocess.run(["Rscript", f], cwd=here, check=True)
else:
    print("\nR not found: cross-check skipped")
