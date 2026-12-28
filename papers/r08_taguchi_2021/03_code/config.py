"""Settings for r08_taguchi_2021. Implements 01_identification.md (approved by Varun, 2026-12-28)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
RAW, CLEAN, OUT = ROOT / "02_data/raw", ROOT / "02_data/clean", ROOT / "04_outputs"
RAW_FILES = {  # name: (SHA-256, download page)
    "ppi_improved_v2.dta": ("96dd1276fce532c79cad8f821604bad86dcd7708b92a5029934c5860f90518e1", "https://zenodo.org/records/14786273"),
    "weoapr2021all.xls": ("ccdb23dae89173771f606af5845bbddd8a78e77163e9e0255179168432e7083c", "https://www.imf.org/en/Publications/WEO/weo-database/2021/April/download-entire-database"),
    "wb_private_credit_1995_2020.json": ("ed8020fbdb3cbf2a4857d3474dfd047a8fe51d255255ae8124618fdadd7ba680", "https://api.worldbank.org/v2/country/all/indicator/FS.AST.PRVT.GD.ZS?date=1995:2020&format=json&per_page=20000"),
}
YEARS = (1996, 2020)
MIN_INVESTMENT = 1.0  # US$ million; the paper's Table 4 has a minimum of 1 and 53 fewer values than projects
CONTROLS = ["ln_gdp", "ln_ypc", "inf", "ln_exr", "gbl"]
# Values from Taguchi and Yasumura (2021), https://doi.org/10.3390/su13158412 : (coefficient, t)
PAPER_PPML = {"ln_gdp": (.002, .619), "ln_ypc": (.115, 18.995), "inf": (.000, 1.071), "ln_exr": (.027, 9.983), "gbl": (-.015, -8.217), "mdb": (.157, 9.745)}
PAPER_OLS = {"ln_gdp": (.001, .161), "ln_ypc": (.377, 20.504), "inf": (.003, 1.315), "ln_exr": (.088, 10.079), "gbl": (-.055, -9.125), "mdb": (.671, 12.557)}
PAPER_N = 7357
PAPER_COUNTS = {"rows": 8161, "countries": 121, "supported": 1167, "mean_investment": 227.7, "mean_investment_supported": 268.4,
                "obs_ppi": 8108, "obs_gdp": 7894, "obs_ypc": 7891, "obs_inf": 7850, "obs_exr": 7888, "obs_gbl": 7790, "obs_regression": 7357}
