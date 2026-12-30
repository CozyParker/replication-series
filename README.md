# Replication series

Website: https://cozyparker.github.io/replication-series/

Published economic studies, re-estimated on public data. One folder per paper, with our own code, result tables and a write-up. No raw data is stored here.

| Paper | Main result: paper | Ours | Grade | Write-up |
|---|---|---|---|---|
| Fleta-Asín and Muñoz (2024), [Risk allocation schemes between public and private sectors in green energy projects](https://doi.org/10.1016/j.jenvman.2024.120650) | 0.359 (t = 2.36) | 0.359 (t = 2.36) | Exact; the result depends on Brazil | [Read](papers/r07_fleta_asin_2024/06_writeup.md) |
| Asher and Novosad (2020), [Rural Roads and Local Economic Development](https://doi.org/10.1257/aer.20180268) | -0.092 (standard error 0.043) | -0.092 (0.043) | Exact; the 2011 Census does not confirm it | [Read](papers/r06_asher_2020/06_writeup.md) |
| Taguchi and Yasumura (2021), [Financial Additionality of Multilateral Development Banks in Private Participation in Infrastructure Projects](https://doi.org/10.3390/su13158412) | 0.157 (t = 9.7) | 0.212 (t = 2.7) | Qualitative; the published table appears to use the log of size | [Read](papers/r08_taguchi_2021/06_writeup.md) |
| Becker (2025), [On the Economic Origins of Concerns over Women's Chastity](https://restud.com/wp-content/uploads/2024/08/Main.pdf) | 0.049 (0.011) | 0.049 (0.011) | Exact; two countries supply 77% of the comparison | [Read](papers/r09_becker_2025/06_writeup.md) |
| Garriga (2025), [Revisiting Central Bank Independence in the World: An Extended Dataset](https://academic.oup.com/isq/article/69/2/sqaf024/8108275) | -0.127 (0.021) | -0.127 (0.021) | Exact; one odd value carries about a quarter | [Read](papers/r10_garriga_2025/06_writeup.md) |
| Dincecco et al. (2022), [Pre-Colonial Warfare and Long-Run Development in India](https://doi.org/10.1093/ej/ueab089) | 1.465 (0.37) | 1.465 (0.37) | Exact; it leans on Uttar Pradesh and misses the strictest test by state | [Read](papers/r11_dincecco_2022/06_writeup.md) |
| Heinze et al. (2025), [Who Actually Governs? Gender Inequality and Political Representation in Rural India](https://doi.org/10.1086/730746) | -0.105 | -0.105 (0.032) | Exact | [Read](papers/r12_heinze_2025/06_writeup.md) |
| Somville and Vandewalle (2023), [Access to banking, savings and consumption smoothing in rural India](https://doi.org/10.1016/j.jpubeco.2023.104900) | -0.05 (0.02) | -0.05 (0.02) | Exact | [Read](papers/r14_somville_2023/06_writeup.md) |
| Ho, Jalota and Karandikar (2026), [Bringing Work Home: Flexible Work Arrangements as Gateway Jobs for Women in West Bengal](https://doi.org/10.1093/qje/qjag045) | 0.09 (0.04) | 0.09 (0.04) | Exact | [Read](papers/r15_ho_2026/06_writeup.md) |
| Bracha and Tang (2025), [Inflation Levels and (In)Attention](https://doi.org/10.1093/restud/rdae063) | -0.958 (0.265) | -0.958 (0.265) | Exact | [Read](papers/r16_bracha_2025/06_writeup.md) |
| Banerjee and others (2026), [The Efficient Deployment of Police Resources: Theory and New Evidence from a Randomized Drunk Driving Crackdown in India](https://www.nber.org/papers/w26224) | -0.0116 (0.0038) | -0.0116 (0.0038) | Exact | [Read](papers/r17_banerjee_2026/06_writeup.md) |
| Grewenig and others (forthcoming), [Gender Norms and Labor-Supply Expectations: Experimental Evidence from Adolescents](https://epub.ub.uni-muenchen.de/74220/1/259.pdf) | -2.61 (0.6) | -2.61 (0.6) | Exact | [Read](papers/r18_grewenig_2025/06_writeup.md) |
| Singh (2024), [Improving Administrative Data at Scale: Experimental Evidence on Digital Testing in Indian Schools](https://riseprogramme.org/sites/default/files/2020-11/RISE_WP-042-Singh.pdf) | 19.73 (4.412) | 19.73 (4.412) | Exact | [Read](papers/r20_singh_2024/06_writeup.md) |
| Mehrotra (2026), [Stereotypes or prejudice: Behavioral evidence of gender discrimination from rural India](https://doi.org/10.1016/j.socec.2026.102556) | -1.9 (0.83) | -1.9 (0.83) | Exact | [Read](papers/r21_mehrotra_2026/06_writeup.md) |
| Bauer, Lakdawala and Mueller (2022), [Market-Based Monetary Policy Uncertainty](https://doi.org/10.1093/ej/ueab086) | 0.68 (0.241) | 0.68 (0.242) | Exact | [Read](papers/r22_bauer_2022/06_writeup.md) |
| Derksen, Kerwin, Ordaz Reynoso and Sterck (2025), [Healthcare Appointments as Commitment Devices](https://doi.org/10.1093/ej/ueae077) | 0.159 (0.03) | 0.159 (0.03) | Exact | [Read](papers/r23_derksen_2025/06_writeup.md) |
| Fiala, Garcia-Hernandez, Narula and Prakash (Economic Journal), [Wheels of Change: Transforming Girls' Lives with Bicycles](https://docs.iza.org/dp15076.pdf) | -0.29 (0.09) | -0.29 (0.09) | Exact | [Read](papers/r24_fiala_2025/06_writeup.md) |

Numbers in brackets are standard errors, unless a t-value is named. An exact match means that our number equals the paper's, not that the finding holds elsewhere. The write-ups give the limits.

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

For the papers from r09 on, each folder has its own `03_code/run_all.py` and `requirements.txt`. `00_paper_card.md` names the data and where to get them.

## Who did what
Claude, an AI (artificial intelligence) model, wrote the code and drafted the analysis files. For the first three papers (folders r06, r07 and r08), Varun Singoor chose the paper, ratified the identification and theory files, and confirmed the grade. For the papers from r09 on, Claude also chose the theory and the paper, and a separate AI audit checked the numbers. No person has checked them.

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
