"""Charts and drawings for the pages. Every number comes from the paper's result tables."""
import csv, html, itertools, json, math, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
e = html.escape
used = itertools.count(1)


def art(name):
    n = next(used)                                # a drawing can appear twice in one file, so its ids must differ
    return re.sub(r'(id="|url\(#)(\w+)', rf"\1\2-{n}", (HERE / "art" / f"{name}.svg").read_text("utf-8"))


def table(p, name):
    with open(p["dir"] / "04_outputs" / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def counts(p, group):
    return [(r["item"], int(r["records"])) for r in table(p, "site_counts.csv") if r["group"] == group]


def dots(p, opening=False):
    """One dot per record. The button takes the marked records out and shows the estimate without them."""
    v = p["visuals"]["dots"]
    res = {r["check"]: r for r in table(p, "robustness.csv") if r["variable"] == p["chart"]["variable"]}
    a, b = res[p["chart"]["headline_check"]], res[v["check"]]
    total, marked = int(float(a["N"])), int(float(a["N"])) - int(float(b["N"]))
    cols = 83
    rows = -(-total // cols)
    pos = [(i % cols, i // cols) for i in range(total)]
    side = 16                                     # the marked records stand together in the lower left corner
    corner = {(x, y) for y in range(rows - 1 - -(-marked // side), rows - 1) for x in range(2, 2 + side)}
    green = [q for q in pos if q in corner][:marked]
    rest = set(green)
    d = lambda ps: "".join(f"M{x + .5:g} {y + .5:g}h0" for x, y in ps)
    more = lambda b: f"about {(math.exp(b) - 1) * 100:.0f}% more private investment"
    ea, eb, pb = float(a["coef"]), float(b["coef"]), float(b["p"])
    on = f"With all {total:,} records, one step up the contract-risk scale goes with {more(ea)}."
    off = f"Without the {marked}, it goes with {more(eb)}. Not significant at the 5% level (p = {pb:.2f})."
    title, text, take, put, tag = v["title"], v["text"], f"Take out the {marked} green records", f"Put the {marked} records back", "h2"
    if opening:
        title, text, tag = v["headline"], v["short"], "h1"
        on, off, take, put = v["swing"]
    return f'''<figure class="dots" data-a="{ea:.3f}" data-b="{eb:.3f}"><figcaption><{tag}>{e(title)}</{tag}><p>{e(text)}</p></figcaption>
<svg viewBox="0 0 {cols} {rows}" role="img" aria-label="{total:,} dots, one for each project record. {marked} are green."><path class="rest" d="{d(q for q in pos if q not in rest)}"/><path class="mark" d="{d(green)}"/></svg>
<div class="swing"><p aria-live="polite"><b>{ea:.3f}</b><span data-on="{on}" data-off="{off}">{on}</span></p><button type="button" aria-pressed="false" data-on="{e(put)}" data-off="{e(take)}">{e(take)}</button></div></figure>'''


def world(p):
    v = p["visuals"]["map"]
    w = json.loads((HERE / "world.json").read_text("utf-8"))
    data = counts(p, "country")
    top = data[0][1]
    ring = lambda n: 46 * (n / top) ** .5 + 1.5
    spots = "".join(f'<circle class="{"mark" if c == v["mark"] else ""}" cx="{w["at"][c][0]}" cy="{w["at"][c][1]}" r="{ring(n):.1f}"><title>{e(c)}: {n} record{"s" if n > 1 else ""}</title></circle>' for c, n in data)
    x0, wide = 150, 770                          # the empty ocean at both sides is cut off
    n_of = dict(data)
    names = "".join(f'<span class="{side}" style="left:{(w["at"][c][0] - x0) / wide * 100:.1f}%;top:{w["at"][c][1] / w["height"] * 100:.1f}%"><b>{e(c)}</b>{n_of[c]}</span>' for c, side in v["labels"].items())
    years = counts(p, "year")
    high = max(n for _, n in years)
    peak = next(i for i, (_, n) in enumerate(years) if n == high)
    bars = "".join(f'<li><i style="height:{n / high * 100:.1f}%" title="{y}: {n} records"></i></li>' for y, n in years)
    return f'''<figure class="world deep"><figcaption><h2>{e(v["title"])}</h2><p>{e(v["text"])}</p></figcaption>
<div class="globe"><svg viewBox="{x0} -6 {wide} {w["height"] + 12}" role="img" aria-label="World map with a circle for each country, sized by its number of project records. {e(data[0][0])} has the most, {data[0][1]}."><path class="land" d="{w["land"]}"/>{spots}</svg>{names}</div>
<div class="years"><h3>{e(v["years"])}</h3><ul role="img" aria-label="Records per year, from {years[0][1]} in {years[0][0]} to a high of {high} in {years[peak][0]}.">{bars}</ul><p><span>{years[0][0]}</span><span style="left:{(peak + .5) / len(years) * 100:.1f}%">{years[peak][0]}: {high}</span><span>{years[-1][0]}</span></p></div></figure>'''


def sizes(p):
    """Middle and average project, with and without support."""
    v = p["visuals"]["sizes"]
    without, backed = sorted(table(p, "site_sizes.csv"), key=lambda r: r["mdb"])
    top = max(float(r[k]) for r in (without, backed) for k in ("median", "mean"))
    bars = "".join(f'<li><span>{t}</span><div>' + "".join(f'<p><i class="{c}" style="width:{float(r[k]) / top * 84:.1f}%"></i><b>{float(r[k]):.0f}</b></p>' for c, r in (("projects", backed), ("rows", without))) + "</div></li>" for k, t in (("median", "Middle project"), ("mean", "Average")))
    return f'''<figure class="counts"><figcaption><h2>{e(v["title"])}</h2><p>{e(v["text"])}</p><p class="note"><i class="projects" style="margin-left:0"></i>With bank support ({int(float(backed["size"])):,}) <i class="rows" style="margin-left:12px"></i>Without ({int(float(without["size"])):,})</p></figcaption><ul>{bars}</ul></figure>'''


def leaveout(p):
    v = p["visuals"]["leaveout"]
    data = [(r["country_left_out"], float(r["coef"])) for r in table(p, v.get("file", "leave_one_country_out.csv"))]
    top = v["top"]
    full = next(float(r["coef"]) for r in table(p, Path(p["chart"]["source_file"]).name) if r["check"] == p["chart"]["headline_check"])
    bars = "".join(f'<li{" class=mark" if c == v["mark"] else ""} data-tip="Without {e(c)}: {b:.3f}"><i style="height:{b / top * 100:.1f}%"></i></li>' for c, b in data)
    m = next(b for c, b in data if c == v["mark"])
    return f'''<figure class="outs"><figcaption><h2>{e(v["title"])}</h2><p>{e(v["text"])}</p></figcaption>
<div class="comb"><ul role="img" aria-label="{len(data)} bars, one for each country left out. Without {e(v["mark"])} the estimate is {m:.3f}. The other bars run from {min(b for c, b in data if c != v["mark"]):.3f} to {max(b for _, b in data):.3f}.">{bars}</ul><u style="bottom:{full / top * 100:.1f}%"><span>All countries: {full:.3f}</span></u></div>
<p class="read" aria-hidden="true"><b>Without {e(v["mark"])}: {m:.3f}</b></p></figure>'''


def ladder(p):
    v = p["visuals"]["ladder"]
    data = counts(p, "step")
    top = max(n for _, n in data)
    rows = "".join(f'<li><span>{s.split(" ", 1)[0]}</span><div>{e(s.split(" ", 1)[1])}<i style="width:{n / top * 100:.1f}%"></i></div><b>{n:,}</b></li>' for s, n in reversed(data))
    return f'<figure class="steps"><figcaption><h2>{e(v["title"])}</h2><p>{e(v["text"])}</p></figcaption><p class="ends2"><span>Most risk for the company</span></p><ol>{rows}</ol><p class="ends2"><span>Least risk for the company</span></p></figure>'
