"""How to check a lottery: what did people do before the draw?
Data: Mehrotra (2026), https://zenodo.org/records/17109143, CC BY 4.0. Put lab_data_senders-final.dta next to this file."""

# 1. Read the file
import numpy as np, pandas as pd
d = pd.read_stata("lab_data_senders-final.dta", convert_categoricals=False)
d = d.rename(columns={"r1_g1_sent": "before", "r2_g1_sent": "after",
                      "r2_gender2": "woman", "r2_player2_ID": "name"}).copy()
print(len(d), "senders;", d.name.nunique(), "receivers")

# 2. Compare the two groups
print(d.groupby("woman").after.agg(["size", "mean"]).round(2))

places = pd.get_dummies(d[["village_ID", "enumerator_ID"]].astype(str), drop_first=True)
def effect(outcome, *equal):
    X = np.column_stack([d.woman, np.ones(len(d)), places, *[d[c] for c in equal]]).astype(float)
    y = d[outcome].to_numpy(float)
    b, _, rank, _ = np.linalg.lstsq(X, y, rcond=None)
    e, A = y - X @ b, np.linalg.pinv(X.T @ X)
    V = A @ (X.T * e**2) @ X @ A * len(d) / (len(d) - rank)
    return b[0], V[0, 0] ** 0.5
def show(label, r):
    print(f"{label}: {r[0]:.2f} (standard error {r[1]:.2f}), "
          f"from {r[0] - 1.965 * r[1]:.1f} to {r[0] + 1.965 * r[1]:.1f}")
show("After the name", effect("after"))

# 3. Draw the lot again
rng = np.random.default_rng(1)
sex = d.groupby("name").woman.first()
real, draws = effect("after")[0], []
for i in range(9999):
    d["woman"] = d.name.map(pd.Series(rng.permutation(sex.to_numpy()), index=sex.index))
    draws.append(effect("after")[0])
print("New draws with a gap as large:", round(100 * np.mean(np.abs(draws) >= abs(real)), 1), "%")
d["woman"] = d.name.map(sex)

# 4. Look at the time before
show("Before the name", effect("before"))

# 5. Hold the time before equal
show("After, with before held equal", effect("after", "before"))
