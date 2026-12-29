"""Table 2 of Garriga (2025), all seven columns, beside the published values."""
import pandas as pd
from data import *
from est import re
d = load(); h = head(d); rows = []
pub = [(-.127, .021, 7726, 186), (-.120, .021, 5646, 178), (-.119, .022, 5646, 178), (-.111, .021, 5154, 143), (-.109, .020, 5154, 143), (-.094, .022, 5454, 151), (-.144, .026, 5454, 151)]
sp = [("cbi", None), ("l_g16", "l_g16"), ("cbi", "l_g16"), ("l_bh", "l_bh"), ("cbi", "l_bh"), ("l_ro", "l_ro"), ("cbi", "l_ro")]
for i, ((x, s), q) in enumerate(zip(sp, pub), 1):
    z = h.dropna(subset=[s]) if s else h
    r = re(z, "inf_ln", [x, "l_ln"])
    rows.append(dict(column=i, index=x, sample=s or "all", paper=q[0], ours=r["b"][x], paper_se=q[1], our_se=r["se"][x], paper_n=q[2], our_n=r["n"], paper_countries=q[3], our_countries=r["countries"], lag=r["b"]["l_ln"], between_variance=r["s2u"]))
t = pd.DataFrame(rows); t.to_csv(OUT / "match.csv", index=False); print(t.round(4).to_string())
