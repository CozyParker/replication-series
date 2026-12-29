"""Runs every step. Usage: python run_all.py <pmgsy_working_aer_mainsample.dta> <folder with the unzipped SHRUG csv files>"""
import subprocess, sys, pathlib
h = pathlib.Path(__file__).parent; o = str(h.parent / '04_outputs'); dta, shrug = sys.argv[1:3]
for f, a in (('01_headline.py', [dta, o]), ('02_census_check.py', [shrug, o]), ('03_census_followup.py', [shrug, o]), ('04_stress_theory.py', [dta, shrug, o]), ('05_site_tables.py', [o])):
    subprocess.run([sys.executable, '-W', 'ignore', str(h / f), *a], check=True)
