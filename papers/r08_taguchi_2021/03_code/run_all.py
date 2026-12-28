"""Runs every step. The theory plan (07_theory_plan.md) was fixed before the first run."""
import shutil, subprocess, sys, pathlib
h = pathlib.Path(__file__).parent
run = lambda *s: [subprocess.run([sys.executable, h / f], cwd=h, check=True) for f in s]
run("01_build.py", "02_match.py", "04_robustness.py")
if shutil.which("Rscript"): subprocess.run(["Rscript", h / "03_crosscheck.R"], cwd=h, check=True)
run("05_theory.py", "06_wild_bootstrap.py", "07_site_tables.py", "08_post_chart.py", "09_log_check.py")
