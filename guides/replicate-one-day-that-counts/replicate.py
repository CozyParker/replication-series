"""Does one day carry the result? Leave out one day at a time.
Data: Bauer, Lakdawala and Mueller (2022), https://zenodo.org/records/5566246. Put tab4data.csv (folder "data" of the package) next to this file."""

# 1. Read the file
import numpy as np, pandas as pd
d = pd.read_csv("tab4data.csv", parse_dates=["Time"]).set_index("Time")
d = d.rename(columns={"mps": "surprise", "mpu": "uncertainty", "sp_daily": "shares", "dSVENY10": "yield10"})
d["shares"] = d.shares * 100   # percent
print(len(d), "meetings;", (d.uncertainty < 0).sum(), "times uncertainty fell")

# 2. Match the paper's number
def effect(data, outcome):
    X = np.column_stack([np.ones(len(data)), data.surprise, data.uncertainty])
    y = data[outcome].to_numpy()
    A = np.linalg.inv(X.T @ X)
    b = A @ X.T @ y
    e = y - X @ b
    V = A @ (X.T * e**2) @ X @ A
    return b[2], V[2, 2] ** 0.5
def show(label, r):
    print(f"{label}: {r[0]:.2f} (t = {r[0] / r[1]:.2f}), "
          f"from {r[0] - 1.972 * r[1]:.2f} to {r[0] + 1.972 * r[1]:.2f}")
show("Shares, all meetings", effect(d, "shares"))

# 3. Leave out one day at a time
without = pd.Series({day: effect(d.drop(day), "shares")[0] for day in d.index})
change = (without - effect(d, "shares")[0]).abs().sort_values(ascending=False)
print(without[change.index].round(2).head(4))

# 4. Look at that day
day = change.index[0]
print(d.loc[day, ["uncertainty", "shares"]].round(3))
print("Rank among all meetings:", int(d.uncertainty.rank()[day]), "for the fall in uncertainty,",
      int(d.shares.rank(ascending=False)[day]), "for the rise of shares")

# 5. Report both, and check the other result
show("Shares, without that day", effect(d.drop(day), "shares"))
show("10-year yield, all meetings", effect(d, "yield10"))
show("10-year yield, without that day", effect(d.drop(day), "yield10"))
