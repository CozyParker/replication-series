# Replication series

Published economic studies, re-estimated on public data. One folder per paper, with our own code, result tables and a write-up. No raw data is stored here.

| Paper | Main result: paper | Ours | Grade | Write-up |
|---|---|---|---|---|
| Fleta-Asín and Muñoz (2024), [Risk allocation schemes between public and private sectors in green energy projects](https://doi.org/10.1016/j.jenvman.2024.120650) | 0.359 (t = 2.36) | 0.359 (t = 2.36) | Exact; the result depends on Brazil | [Read](papers/r07_fleta_asin_2024/06_writeup.md) |

## Run it
1. Download the raw files into `papers/r07_fleta_asin_2024/02_data/raw/`:
   - `ppi_improved_v2.dta` from https://zenodo.org/records/14786273
   - `dpi2020.dta` from https://data.iadb.org/dataset/the-database-of-political-institutions-dpi-2020
   - The World Bank renewable energy share, saved as `wb_renewable_share_1995_2020.json`, from https://api.worldbank.org/v2/country/all/indicator/EG.FEC.RNEW.ZS?format=json&per_page=20000&date=1995:2020
2. `pip install -r papers/r07_fleta_asin_2024/03_code/requirements.txt`
3. `python papers/r07_fleta_asin_2024/03_code/run_all.py`

The R cross-check runs if R is installed with `lme4` and `clubSandwich`. The World Bank revises its series, so models that use the renewable share can move slightly.

## Who did what
Claude, an AI (artificial intelligence) model, wrote the code and drafted the analysis files. Varun Singoor chose the paper, ratified the identification and theory files, and confirmed the grade.

## Licence
Code: MIT. The original article and the data belong to their owners and keep their own licences.
