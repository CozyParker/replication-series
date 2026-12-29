"""Rebuild one number of Bracha and Tang (2025), then test if the link between two slow series holds.
Put one file from the folder "data_clean" of the authors' package (Zenodo, doi 10.5281/zenodo.10652207) in this folder.
Written by Claude (AI). Needs numpy and pandas."""
import numpy as np, pandas as pd

# 1. Read the file: one row for each month
d = pd.read_stata("us_reg_data_baseline.dta").sort_values("date").reset_index(drop=True)
d = d.rename(columns={"sharedk": "cannot_say", "inflation_yearly": "inflation",
                      "inflation_yearly_sd": "swings", "us_ur": "unemployment"})
d = d[["date", "cannot_say", "inflation", "swings", "unemployment"]].astype({"cannot_say": float})
print(len(d), d["date"].min().date(), d["date"].max().date())      # 477 1982-03-01 2021-11-01

# 2. Match the number
def link(x, extra=()):
    x = x.dropna(); y = x["cannot_say"].to_numpy(float); n = len(x)
    X = np.column_stack([x[["inflation", "swings", "unemployment", *extra]], np.ones(n)]).astype(float)
    inv = np.linalg.inv(X.T @ X); b = inv @ X.T @ y; s = X * (y - X @ b)[:, None]
    mid = s.T @ s                                                  # months close in time are alike: 12 lags
    for j in range(1, 13):
        g = s[j:].T @ s[:-j]; mid += (1 - j / 13) * (g + g.T)
    return b[0], np.sqrt((inv @ mid @ inv)[0, 0] * n / (n - X.shape[1]))
def show(name, r): print(f"{name}: {r[0]:.2f} ({r[1]:.2f}), 95% interval {r[0] - 1.96 * r[1]:.2f} to {r[0] + 1.96 * r[1]:.2f}")
show("as in the paper", link(d))                                   # -0.96 (0.27)

# 3. Look at both series over time
decade = d["date"].dt.year // 10 * 10
print(d.groupby(decade)[["inflation", "cannot_say"]].mean().round(1))

# 4. Take out the slow change, in two ways
d["time"] = np.arange(len(d)) / 120
d["time2"] = d["time"] ** 2
show("with a straight trend", link(d, ["time"]))                   # -0.44 (0.29)
show("with a curved trend", link(d, ["time", "time2"]))            # 0.01 (0.30)
c = ["cannot_say", "inflation", "swings", "unemployment"]
show("changes over 12 months", link(d[c].diff(12)))                # 0.17 (0.22)

# 5. Move one series along the other
v, n = d[c].to_numpy(float), len(d)
real = abs(np.divide(*link(d)))
fake = [abs(np.divide(*link(pd.DataFrame(np.column_stack([v[:, 0], np.roll(v[:, 1:], k, axis=0)]), columns=c))))
        for k in range(12, n - 11)]
print(f"{np.mean(np.array(fake) >= real):.0%} of {len(fake)} shifts look as strong")      # 12% of 454
