# Replication series

Website: https://cozyparker.github.io/replication-series/

Published economic studies, re-estimated on public data. One folder per paper, with our own code, result tables and a write-up. No raw data is stored here.

| Paper | Main result: paper | Ours | Grade | Write-up |
|---|---|---|---|---|
| Fleta-Asín and Muñoz (2024), [Risk allocation schemes between public and private sectors in green energy projects](https://doi.org/10.1016/j.jenvman.2024.120650) | 0.359 (t = 2.36) | 0.359 (t = 2.36) | Exact; the result depends on Brazil | [Read](papers/r07_fleta_asin_2024/06_writeup.md) |
| Asher and Novosad (2020), [Rural Roads and Local Economic Development](https://doi.org/10.1257/aer.20180268) | -0.092 (standard error 0.043) | -0.092 (0.043) | Exact; the 2011 Census does not confirm it | [Read](papers/r06_asher_2020/06_writeup.md) |
| Taguchi and Yasumura (2021), [Financial Additionality of Multilateral Development Banks in Private Participation in Infrastructure Projects](https://doi.org/10.3390/su13158412) | 0.157 (t = 9.7) | 0.212 (t = 2.7) | Qualitative; the published table appears to use the log of size | [Read](papers/r08_taguchi_2021/06_writeup.md) |

## Run it
1. Download the raw files into `papers/r07_fleta_asin_2024/02_data/raw/`:
   - `Public-Private Partnership Database v2.dta` from https://zenodo.org/records/14786273. Save it as `ppi_improved_v2.dta`
   - `dpi2020.dta` from https://data.iadb.org/dataset/the-database-of-political-institutions-dpi-2020
   - The World Bank renewable energy share, saved as `wb_renewable_share_1995_2020.json`, from https://api.worldbank.org/v2/country/all/indicator/EG.FEC.RNEW.ZS?format=json&per_page=20000&date=1995:2020
2. `pip install -r papers/r07_fleta_asin_2024/03_code/requirements.txt`
3. `python papers/r07_fleta_asin_2024/03_code/run_all.py`

The R cross-check runs if R is installed with `lme4` and `clubSandwich`. The World Bank revises its series, so models that use the renewable share can move slightly.

For the second paper, put these in `papers/r08_taguchi_2021/02_data/raw/`, then run `python papers/r08_taguchi_2021/03_code/run_all.py` (about 40 seconds):
- `ppi_improved_v2.dta`, the same Zenodo file as above
- `weoapr2021all.xls` from the International Monetary Fund's [World Economic Outlook, April 2021](https://www.imf.org/en/Publications/WEO/weo-database/2021/April/download-entire-database), "By countries"
- `wb_private_credit_1995_2020.json` from https://api.worldbank.org/v2/country/all/indicator/FS.AST.PRVT.GD.ZS?date=1995:2020&format=json&per_page=20000

For the rural roads paper, run `python papers/r06_asher_2020/03_code/run_all.py <data file> <SHRUG folder>` (about two minutes):
- the data file is `pmgsy_working_aer_mainsample.dta` from https://doi.org/10.3886/E109703V2 (free account)
- the SHRUG folder holds five unzipped version 2.2 CSV downloads from https://www.devdatalab.org/shrug: Population Census abstracts 2001 and 2011, village directory 2001, rural roads (PMGSY) and shrid keys

## Who did what
Claude, an AI (artificial intelligence) model, wrote the code and drafted the analysis files. Varun Singoor chose the paper, ratified the identification and theory files, and confirmed the grade.

## Data sources and licences
- Fernández-Olmos, M., J. Fleta-Asín, T. Gómez-Aguas, F. Muñoz and C. Sáenz-Royo (2025), "Improved database of public-private partnerships from World Bank with imputed economic, institutional and conflict data", Zenodo. https://doi.org/10.5281/zenodo.14786273. Licence: CC BY 4.0 (Creative Commons Attribution).
- Cruz, C., P. Keefer and C. Scartascini (2021), "Database of Political Institutions 2020", Washington, DC: Inter-American Development Bank Research Department. http://dx.doi.org/10.18235/0003049. Licence: CC BY-NC-ND 3.0 IGO (Creative Commons Attribution-NonCommercial-NoDerivatives, Intergovernmental Organisation).
- World Bank, World Development Indicators, "Renewable energy consumption (% of total final energy consumption)", series EG.FEC.RNEW.ZS, original source International Energy Agency, updated 2026-12-16. Licence: CC BY 4.0.

- Asher, S. and P. Novosad (2020), replication data and code for "Rural Roads and Local Economic Development", openICPSR 109703, version 2. https://doi.org/10.3886/E109703V2.
- SHRUG 2.2 (Socioeconomic High-resolution Rural-Urban Geographic Platform for India), Development Data Lab. https://www.devdatalab.org/shrug. Licence: CC BY-NC-SA 4.0 (Creative Commons Attribution-NonCommercial-ShareAlike). Charts made from it carry the same licence.

## The paper's own values
`table2_check.csv`, `model3_controls_check.csv`, the comparison tables and `config.py` show values from Fleta-Asín and Muñoz (2024), https://doi.org/10.1016/j.jenvman.2024.120650, beside ours, so that each match can be checked.

## Licence
Our code: MIT. The article and the data belong to their owners and keep the licences above.

## For contributors
Run `git config core.hooksPath hooks` once after cloning. The check in `hooks/pre-commit` then blocks commits that contain data files.

## Website
`site/` builds the website from the paper folders and `macro/`, which holds the published macro posts and their chart tables. See [site/README.md](site/README.md).
