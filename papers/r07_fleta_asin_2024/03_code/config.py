"""Settings for r07_fleta_asin_2024, fixed on 2026-12-27 before any regression was run.
Implements 01_identification.md (ratified by Varun, 2026-12-27) and the replication design in the PRD."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW, CLEAN, OUT = ROOT / "02_data/raw", ROOT / "02_data/clean", ROOT / "04_outputs"

RAW_FILES = {  # name: (SHA-256, download page)
    "ppi_improved_v2.dta": ("96dd1276fce532c79cad8f821604bad86dcd7708b92a5029934c5860f90518e1", "https://zenodo.org/records/14786273"),
    "dpi2020.dta": ("ac1dbfbf07cb7e82bc59dbe3195a6489d0a14d1b07752aa12b9b95151f45ede3", "https://data.iadb.org/dataset/the-database-of-political-institutions-dpi-2020"),
    "wb_renewable_share_1995_2020.json": ("fc97f48f4ecf7fa84048205b1a0d5bf9ac9377a86d69c0bd00716fd83dab652a", "https://api.worldbank.org/v2/country/all/indicator/EG.FEC.RNEW.ZS?format=json&per_page=20000&date=1995:2020"),
}
YEARS = (1997, 2019)
TYPE10 = {"Management contract": 1, "Lease contract": 2, "Rehabilitate, operate, and transfer": 3,
          "Rehabilitate, lease or rent, and transfer": 4, "Build, rehabilitate, operate, and transfer": 5,
          "Build, lease, and transfer": 6, "Build, operate, and transfer": 7, "Build, own, and operate": 8,
          "Merchant": 9, "Rental": 10}
# Technology pattern: variable name. DHydroL and DHydroS follow the source labels (the labels in the paper's Tables 2 and 3 differ from the source data; Table 4 agrees with it).
TECH = {"Solar": "DSolar", "Wind": "DWind", "Hydro, Large": "DHydroL", "Hydro, Small": "DHydroS",
        "Waste": "DWaste", "Biogas": "DBiogas", "Biomass": "DBiomass", "Geothermal": "DGeothermal"}
EUROPE = {"Albania", "Belarus", "Bulgaria", "North Macedonia", "Russian Federation", "Ukraine"}
NORTH_AFRICA = {"Algeria", "Egypt, Arab Rep.", "Morocco", "Tunisia"}
OCEANIA = {"Solomon Islands", "Vanuatu", "Tonga"}
DPI_CODES = {"ROU": "ROM", "COD": "ZAR", "TLS": "TMP"}  # ISO3 to DPI where they differ

CONTROLS = ["D97_02", "D03_08", "D09_13", "DEurope", "DAsia", "DAmerica", "DWind", "DHydroL", "DHydroS",
            "DWaste", "DBiogas", "DBiomass", "DGeothermal", "LogCap"]
FACTORS = ["DirectNeg", "Local", "DirectGovSupport", "IndirectGovSupport", "MDB", "WB", "Unsolicited",
           "GDPpercap", "Checks", "RenewEneComp"]
MODELS = {1: CONTROLS, 2: ["TypePPP3"] + CONTROLS, 3: ["TypePPP10"] + CONTROLS,
          4: ["TypePPP10D"] + CONTROLS, 5: ["TypePPP10I"] + CONTROLS}
for m, k in {6: 1, 7: 2, 8: 4, 9: 6, 10: 7, 11: 8, 12: 9, 13: 10}.items():
    MODELS[m] = ["TypePPP10"] + FACTORS[:k] + CONTROLS
INTERACT = dict(zip(range(14, 24), FACTORS))
CONTINUOUS = {"GDPpercap", "Checks", "RenewEneComp"}

HEADLINE = 3
# All PAPER values below are from Fleta-Asín and Muñoz (2024), https://doi.org/10.1016/j.jenvman.2024.120650
# Reported values: model -> (variable, coefficient, t, likelihood-ratio test, Wald chi-squared, table)
PAPER = {2: ("TypePPP3", 1.751, 3.07, 133.44, 2867.23, "Table 4"), 3: ("TypePPP10", 0.359, 2.36, 146.96, 2819.21, "Table 4"),
         4: ("TypePPP10D", 1.944, 2.08, 147.16, 2401.11, "Table 4"), 5: ("TypePPP10I", 2.133, 2.36, 148.46, 3125.0, "Table 4"),
         6: ("TypePPP10", 0.359, 2.36, 152.28, 3275.29, "Table 5"), 7: ("TypePPP10", 0.359, 2.36, 149.12, 3610.22, "Table 5"),
         8: ("TypePPP10", 0.356, 2.38, 139.38, 4353.07, "Table 5"), 9: ("TypePPP10", 0.338, 2.42, 168.95, 7030.92, "Table 5"),
         10: ("TypePPP10", 0.312, 2.57, 179.43, 6520.01, "Table 5"), 11: ("TypePPP10", 0.313, 2.58, 167.52, 6809.74, "Table 5"),
         12: ("TypePPP10", 0.313, 2.58, 176.81, 7673.72, "Table 5"), 13: ("TypePPP10", 0.309, 2.57, 189.94, 10130.53, "Table 5"),
         14: ("Interaction", -0.229, -1.83, 176.03, 10580.58, "Table 6"), 15: ("Interaction", -0.238, -2.78, 200.48, 10683.82, "Table 6"),
         16: ("Interaction", -0.395, -3.58, 185.28, 15691.43, "Table 6"), 17: ("Interaction", -0.203, -1.32, 177.98, 11298.07, "Table 6"),
         18: ("Interaction", -0.061, -1.33, 188.85, 10564.45, "Table 6"), 19: ("Interaction", -0.112, -2.41, 185.09, 9756.44, "Table 6"),
         20: ("Interaction", -0.380, -2.96, 176.42, 8740.83, "Table 6"), 21: ("Interaction", 0.094, 1.49, 169.04, 13064.23, "Table 6"),
         22: ("Interaction", 0.073, 1.45, 159.17, 12808.29, "Table 6"), 23: ("Interaction", 0.007, 1.92, 205.46, 9438.73, "Table 6")}
# Table 4, Model 3, all other coefficients. Hydro labels in Table 4 agree with the source data.
PAPER_M3 = {"D97_02": -0.769, "D03_08": -0.491, "D09_13": 0.106, "DEurope": -0.360, "DAsia": -0.075, "DAmerica": -0.130,
            "DWind": 0.125, "DHydroL": -0.187, "DHydroS": 0.159, "DWaste": 0.073, "DBiogas": -0.127, "DBiomass": -0.230,
            "DGeothermal": 0.821, "LogCap": 0.680, "const": 3.599}
# Table 2: variable -> (mean, standard deviation)
PAPER_T2 = {"LogPI": (8.633042, 1.303372), "TypePPP3": (2.916479, .2879298), "TypePPP10": (7.431603, .9807054),
            "TypePPP10D": (1.994206, .1650407), "TypePPP10I": (1.780975, .156644), "DirectNeg": (.1142212, .3181516),
            "Local": (.6230248, .484738), "DirectGovSupport": (.1160271, .3203297), "IndirectGovSupport": (.2428894, .4289256),
            "MDB": (.1801354, .384387), "WB": (.5223476, .4996131), "Unsolicited": (.3814898, .485862),
            "GDPpercap": (8.318032, .9188815), "Checks": (3.45553, 2.557149), "RenewEneComp": (32.26163, 20.20863),
            "D97_02": (.0564334, .2308089), "D03_08": (.1534989, .3605491), "D09_13": (.4, .4900086),
            "DEurope": (.0433409, .2036692), "DAsia": (.5088036, .5000354), "DAmerica": (.3629797, .4809676),
            "DWind": (.276298, .4472669), "DHydroL": (.16614, .3722903), "DHydroS": (.1625282, .369018),
            "DWaste": (.0442438, .2056827), "DBiogas": (.0036117, .0600027), "DBiomass": (.0659142, .2481881),
            "DGeothermal": (.0153499, .1229679), "LogCap": (3.874614, 1.489541)}
PAPER_N, PAPER_COUNTRIES = 2215, 73
SEED = 20261227
