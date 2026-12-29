"""Build the website from the paper folders.

python site/build.py            published papers only; stops if a [[gap]] is unfilled
python site/build.py --draft    every paper, with a draft notice and gaps marked
Charts and drawings are in visuals.py and art/.
Output: _site/ (one folder per page). A draft also writes _preview/index.html, all pages in one file.
Macro posts come from macro/posts/, filled by import_macro.py.

A paper appears once its folder has a site.json. Only that file, 05_comparison.csv,
06_writeup.md and the chart's source file are read; nothing in 02_data/ is touched.
A dataset guide is a folder in guides/ with guide.json and guide.md.
"""
import base64, csv, html, json, re, shutil, sys
from datetime import date
from pathlib import Path
import markdown
import visuals as v

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DRAFT = "--draft" in sys.argv
SITE = json.loads((HERE / "site.json").read_text("utf-8"))
JS = (HERE / "site.js").read_text("utf-8")
CSS = (HERE / "style.css").read_text("utf-8")
GRADES = [
    ("Exact", "Same sign and significance level. Estimate within 5% of the paper."),
    ("Close", "Same sign and significance level. Estimate within 25%."),
    ("Qualitative", "Same sign, and the same side of the 5% significance level. Estimate differs by more than 25%."),
    ("Fail", "The sign or the significance differs."),
]
e = html.escape
MONTHS = "January February March April May June July August September October November December".split()


def day(s, short=False):
    d = date.fromisoformat(s)
    m = MONTHS[d.month - 1]
    return f"{d.day} {m[:3] if short else m} {d.year}"


def month(s):
    d = date.fromisoformat(s)
    return f"{MONTHS[d.month - 1][:3]} {d.year}"


def md(text, prefix):
    out = markdown.markdown(text, extensions=["tables", "sane_lists", "fenced_code"])
    out = re.sub(r'(?<!["=>/\w])(https?://[^\s<]+?)(?=[.,;]?(?:\s|<|$))', r'<a href="\1">\1</a>', out)
    out = re.sub(r"<h([23])>(.*?)</h\1>", lambda m: f'<h{m[1]} id="{prefix}-{slug(m[2])}">{m[2]}</h{m[1]}>', out)
    return out.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"<.*?>", "", s).lower()).strip("-")


def rows_of(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


VIDEOS = [q for q in json.loads((HERE / "videos.json").read_text("utf-8")) if q["youtube"] or DRAFT]      # newest first


KEEP_OPEN = {"paper": ("Result against the paper", "Limits"), "method": ("The steps", "The grades"), "about": ("Who we are", "Contact"), "guide": ("What is in the file",)}


def fold(body, keep):
    """Put each ## section in a block that opens on a click. The sections in keep come first and start open."""
    first, *parts = re.split(r"(?=<h2 )", body)
    opened, closed = "", ""
    for part in parts:
        head, rest = re.match(r"(<h2 .*?</h2>)(.*)", part, re.S).groups()
        is_open = re.sub(r"<.*?>", "", head) in keep
        block = f'<details class="fold"{" open" if is_open else ""}><summary>{head}</summary>{rest}</details>'
        if is_open:
            opened += block
        else:
            closed += block
    return first + opened + closed


def facts(k, limit=""):
    """The two estimates, how well they match, and on a paper's page the main limit."""
    limit = f'<div class="wide"><dt>Main limit</dt><dd>{e(limit)}</dd></div>' if limit else ""
    return (f'<dl class="facts"><div><dt>Paper\'s estimate</dt><dd>{float(k["paper_coef"]):.3f}</dd></div><div><dt>Our estimate</dt><dd>{float(k["my_coef"]):.3f}</dd></div>'
            f'<div><dt>Match</dt><dd><strong class="grade {k["grade"].lower()}">{e(k["grade"])}</strong></dd></div>{limit}</dl>')


def load_papers():
    papers = []
    for f in sorted((ROOT / "papers").glob("*/site.json"), reverse=True):
        p = json.loads(f.read_text("utf-8"))
        if not (p["published"] or DRAFT):
            continue
        p["dir"] = f.parent
        p["cmp"] = rows_of(f.parent / "05_comparison.csv")[0]
        if p["cmp"]["grade"] not in dict(GRADES):
            sys.exit(f"{f.parent.name}: unknown grade {p['cmp']['grade']!r}")
        c = p["chart"]
        res = {r["check"]: r for r in rows_of(f.parent / c["source_file"]) if r["variable"] == c["variable"]}
        def ours(check, label):
            r = res[check]
            return label, int(float(r["N"])), float(r["coef"]), float(r[c["se_column"]]), "ours"
        k = p["cmp"]
        p["points"] = [("Published in the paper", int(k["paper_n"]), float(k["paper_coef"]), float(k["paper_se"]), "theirs"),
                       ours(c["headline_check"], c.get("headline_label", "Our rebuild"))] + [ours(r["check"], r["label"]) for r in c["rows"]]
        papers.append(p)
    return papers


def load_posts():
    known = {i["id"]: i for i in json.loads((ROOT / "macro" / "indicators.json").read_text("utf-8"))}
    posts = []
    for f in (ROOT / "macro" / "posts").glob("*.md"):
        _, head, body = f.read_text("utf-8").split("---\n", 2)
        m = dict(line.split(": ", 1) for line in head.strip().splitlines())
        paras = body.strip().split("\n\n")
        lead = re.match(r"(.+?): (?:(USD) \(.*?\) )?(\S+)( billion| crore)? (.+)\.$", paras[0])
        if not lead or not paras[-1].startswith("Source: "):
            sys.exit(f"{f.name}: the text must open with 'Name: value period.' and end with a Source line")
        m["value"] = (lead[2] + " " if lead[2] else "") + lead[3] + (lead[4] or "")
        m["when"] = lead[5]
        # Lines between the source and the disclaimer point LinkedIn readers to this site; not shown here.
        m["paras"], (m["source"], *_, m["disclaimer"]) = paras[:-1], paras[-1].split("\n")
        m["info"], m["rows"], m["key"] = known[m["indicator_id"]], rows_of(f.with_suffix(".csv")), f.stem.replace("_", "-")
        posts.append(m)
    return sorted(posts, key=lambda m: (m["release_date"], m["key"]), reverse=True), list(known.values())


def macro_chart(m, spark=False):
    i = m["info"]
    if i["chart"] == "pair":
        a = re.search(r"₹([\d,]+) crore in (\w+ \d{4})", m["paras"][0])
        b = re.search(r"vs (\w+ \d{4}) \(same report, year-ago value ₹([\d,]+) crore\)", m["paras"][1])
        if not a or not b:
            sys.exit(f"{m['key']}: both values must be in the text")
        pts = [(b[1], b[2]), (a[2], a[1])]
        top = max(int(v.replace(",", "")) for _, v in pts)
        bars = "".join(f'<li><span>{l}</span><div><i style="width:{int(v.replace(",", "")) / top * 100:.1f}%"></i></div><b>{v}</b></li>' for l, v in pts)
        if spark:
            return '<div class="twin" aria-hidden="true">' + "".join(f'<i style="width:{int(x.replace(",", "")) / top * 100:.1f}%"></i>' for _, x in pts) + "</div>"
        return f'<figure class="mini"><figcaption>{e(i["chart_title"])}</figcaption><ul class="pair">{bars}</ul></figure>'
    lo, hi = i["axis"]
    show = month if i["dates"] == "month" else lambda s: day(s, True)
    num = lambda v: f'{v:.{i["decimals"]}f}{i["unit"]}'
    data = [(date.fromisoformat(r["date"]), float(r["value"]), show(r["date"])) for r in m["rows"]]
    t0, t1 = data[0][0].toordinal(), data[-1][0].toordinal()
    pts = [((d.toordinal() - t0) / (t1 - t0) * 100, (hi - v) / (hi - lo) * 100, l, v) for d, v, l in data]
    if any(not 0 <= y <= 100 for _, y, _, _ in pts):
        sys.exit(f"{m['key']}: a value leaves the chart axis; widen it in macro/indicators.json")
    path, last = "", None
    for x, y, *_ in pts:
        path += f"M{x:.2f} {y:.2f}" if last is None else (f"H{x:.2f}V{y:.2f}" if i["chart"] == "step" else f"L{x:.2f} {y:.2f}")
        last = x, y
    area = f'<path class="area" d="{path}V100H0Z"/>' if lo == 0 else ""
    if spark:
        return f'<svg class="spark" viewBox="0 -4 100 108" preserveAspectRatio="none" aria-hidden="true">{area}<path d="{path}"/></svg>'
    grid = "".join(f'<i style="top:{(hi - t) / (hi - lo) * 100:.2f}%"><span>{t:g}</span></i>' for t in i["ticks"])
    hover = e(json.dumps([[round(x, 2), round(y, 2), f"{l}: {num(v)}"] for x, y, l, v in pts], ensure_ascii=False))
    table = "".join(f"<tr><td>{l}</td><td>{num(v)}</td></tr>" for _, _, l, v in reversed(pts))
    return (f'<figure class="mini"><figcaption>{e(i["chart_title"])}</figcaption><div class="line" role="img" aria-label="{e(m["alt_text"])}" data-points="{hover}">{grid}'
            f'<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">{area}<path d="{path}"/></svg><u style="left:{last[0]}%;top:{last[1]:.2f}%"></u>'
            f'<b class="{"low" if last[1] < 18 else ""}" style="top:{last[1]:.2f}%">{num(pts[-1][3])}</b></div><div class="ends"><span>{pts[0][2]}</span><span>{pts[-1][2]}</span></div>'
            f'<details><summary>Show the data as a table</summary><div class="scroll tall"><table><thead><tr><th>Date</th><th>Value</th></tr></thead><tbody>{table}</tbody></table></div></details></figure>')


def post_body(m, skip=0):
    text = "".join(f"<p>{e(t)}</p>" for t in m["paras"][skip:])
    return f'{text}<p class="note">{e(m["source"])} Published {day(m["published_date"])}. <a href="{e(m["linkedin_url"])}">See the LinkedIn post</a></p>'


def tiles(latest, base):
    """Newest reading of each indicator with its drawing and a small chart. The first one is large."""
    return '<div class="tiles">' + "".join(
        f'<a href="{base("macro")}{"" if base("macro") == "#" else "#"}macro-{m["info"]["slug"]}"><div>{v.art(m["info"]["slug"])}<span>{e(m["info"]["name"])}</span></div><b>{e(m["value"])}</b><small>{e(m["when"])}</small>{macro_chart(m, True)}</a>'
        for m in latest) + "</div>"


def macro(posts, order):
    latest = [next(m for m in posts if m["info"] is i) for i in order if any(m["info"] is i for m in posts)]
    body = "".join(f'<section class="reading panel" id="macro-{m["info"]["slug"]}"><div><h2>{e(m["info"]["name"])}</h2><p class="big">{e(m["value"])}</p><p class="when">{e(m["when"])}</p>{post_body(m, 1)}</div>{macro_chart(m)}</section>' for m in latest)
    old = "".join(f'<details class="old" id="macro-{m["key"]}"><summary><span>{day(m["published_date"])}</span><span>{e(m["info"]["name"])}</span><b>{e(m["value"])}</b><span>{e(m["when"])}</span></summary><div class="reading"><div>{post_body(m)}</div>{macro_chart(m)}</div></details>'
                  for m in posts if m not in latest)
    past = f'<section class="band last"><details class="fold"><summary><h2>Earlier posts ({len(posts) - len(latest)})</h2></summary><p class="note">Kept as published. Later releases have replaced these figures.</p>{old}</details></section>' if old else ""
    return f'<header class="top plain"><h1>Indian macro tracker</h1><p class="lead">The latest release of five indicators, each with its source. {e(posts[0]["disclaimer"])}</p></header><section class="band tabs"><nav aria-label="Indicators">{tiles(latest, lambda s: "#")}</nav>{body}</section>{past}'


def chart(p, short=False):
    c = p["chart"]
    lo, hi = c["axis"]
    x = lambda v: f"{(v - lo) / (hi - lo) * 100:.2f}%"
    pts = p["points"][:3] if short else p["points"]
    grid = "".join(f'<i class="{"zero" if t == 0 else ""}" style="left:{x(t)}"></i>' for t in c["ticks"])
    out = []
    for label, n, b, se, who in pts:
        a, z = b - 1.96 * se, b + 1.96 * se
        if a < lo or z > hi:
            sys.exit(f"{p['slug']}: the interval of {label!r} leaves the chart axis")
        out.append(f'<li class="{who}"><div class="lab">{e(label)}<small>{n:,} records</small></div>'
                   f'<div class="track">{grid}<span class="ci" style="left:{x(a)};width:{(z - a) / (hi - lo) * 100:.2f}%"></span>'
                   f'<span class="dot" style="left:{x(b)}"></span><b style="left:{x(b)}">{b:.3f}</b></div></li>')
    ticks = "".join(f'<span style="left:{x(t)}">{t:.1f}</span>' for t in c["ticks"])
    return f'<ul class="plot">{"".join(out)}</ul><div class="axis" aria-hidden="true"><div>{ticks}</div></div>'


def key(url):
    return f'<p class="note">Match says how close our number is to the paper&rsquo;s, not whether the finding holds elsewhere. <a href="{url("method")}">What the grades mean</a></p>'


def listing(papers, url):
    rows = "".join(
        f'<tr data-theme-name="{e(q["theme"])}"><td class="name"><a href="{url(q["slug"])}">{e(q["question"])}</a><small>{e(q["short_cite"])}, {e(q["journal"])}</small></td>'
        f'<td data-l="Theme">{e(q["theme"])}</td><td data-l="Date" class="num">{day(q["published_date"], True)}</td>'
        f'<td data-l="Paper&rsquo;s estimate" class="num">{float(q["cmp"]["paper_coef"]):.3f}</td><td data-l="Our estimate" class="num">{float(q["cmp"]["my_coef"]):.3f}</td>'
        f'<td data-l="Match"><strong class="grade {q["cmp"]["grade"].lower()}">{e(q["cmp"]["grade"])}</strong></td><td data-l="Main limit">{e(q["main_limit"])}</td></tr>' for q in papers)
    return f'''<table class="all"><thead><tr><th>Question and paper</th><th>Theme</th><th>Date</th><th>Paper's estimate</th><th>Our estimate</th><th>Match</th><th>Main limit</th></tr></thead><tbody>{rows}</tbody></table>
{key(url)}'''


def cards(papers, url):
    out = ""
    for q in papers:
        k = q["cmp"]
        pic = v.art(q["visuals"]["art"]) if "visuals" in q else chart(q, True)
        out += f'''<article class="card"><div class="pic">{pic}</div><div class="txt"><p class="note">{e(q["theme"])}. {day(q["published_date"])}</p><h3><a href="{url(q["slug"])}">{e(q["question"])}</a></h3><p>{e(q["short_cite"])}, {e(q["journal"])}</p>
{facts(k)}<p><strong>Main limit.</strong> {e(q["main_limit"])}</p><p class="film-link">{film(q, url)}</p></div></article>'''
    return out


def replications(papers, url):
    themes = sorted({p["theme"] for p in papers})
    pick = ('<div class="pick" role="group" aria-label="Filter by theme">' + "".join(
        f'<button type="button" aria-pressed="{"true" if not t else "false"}" data-pick="{e(t)}">{e(t) or "All themes"}</button>' for t in [""] + themes) + "</div>") if len(papers) >= 5 else ""
    return f'''<header class="top plain"><h1>Replications</h1><p class="lead">Published studies in monetary policy, gender and development economics, rebuilt from public data. Newest first.</p></header>
<section class="band{"" if pick else " sky"}">{pick + listing(papers, url) if pick else cards(papers, url) + key(url)}</section>'''


def people():
    return '<div class="people">' + "".join(f'<div><h3>{e(q["name"])}</h3><p>{e(q["role"])}</p><p>{e(q["text"])}</p><p><a href="{e(q["linkedin"])}">{e(q["name"].split()[0])} on LinkedIn</a></p></div>'
        for q in json.loads((HERE / "people.json").read_text("utf-8"))) + "</div>"


CHECKS = [
    ("code", "Run the code", "Each replication has its own public code, which rebuilds the result from the source files."),
    ("limits", "Read the limits first", "The main limit stands beside every result, on this page and at the top of each paper's page."),
    ("trace", "Trace each figure", "Every number names its source, its licence or its release date, and links to the original paper or post."),
    ("people", "Know what AI did", "Claude, an AI (artificial intelligence) model, writes the code and the drafts. We ratify the methods and approve what is published."),
]


def length(v):
    return f'{v["seconds"] // 60} min {v["seconds"] % 60} s'


def film(p, url, kind="paper"):
    """Link from a paper or guide to its video, if it has one."""
    return "".join(f'<a href="{url("videos")}{"" if url("videos")[0] == "#" else "#video-" + q["slug"]}">Watch the video ({length(q)})</a>' for q in VIDEOS if q.get(kind) == p["slug"])


def player(q, up, more=""):
    """Nothing is loaded from YouTube until the visitor presses play."""
    watch = f'https://www.youtube.com/watch?v={q["youtube"]}'
    img = HERE / "assets" / q["image"]
    src = up + "assets/" + q["image"] if up else "data:image/webp;base64," + base64.b64encode(img.read_bytes()).decode()
    return f'''<article class="film" id="video-{q["slug"]}"><a class="play" href="{watch}" data-video="{q["youtube"]}" data-title="{e(q["title"])}" aria-label="Play: {e(q["title"])}"><img src="{src}" width="720" height="1280" alt=""><i aria-hidden="true"></i></a>
<div><h2>{e(q["title"])}</h2><p class="note">{day(q["published_date"])}. {length(q)}.</p><p>{e(q["text"])}</p><p class="acts">{more}<a href="{watch}">Watch on YouTube</a></p>
<details class="fold"><summary><h3>Transcript</h3></summary><p>{e(q["transcript"])}</p></details></div></article>'''


COOKIES = "Pressing play loads the video from YouTube, which may set cookies."


def videos(papers, guides, url, up):
    known = {p["slug"] for p in papers}, {g["slug"] for g in guides}
    stories = {p["story"]["slug"] for p in papers if "story" in p}
    out = ""
    for q in VIDEOS:
        more = f'<a href="{url(q["paper"])}">Full write-up</a>' if q.get("paper") in known[0] else f'<a href="{url(q["guide"])}">Full guide</a>' if q.get("guide") in known[1] else f'<a href="{url(q["story"])}">Full story</a>' if q.get("story") in stories else ""
        out += player(q, up, more)
    return f'''<header class="top plain"><h1>Videos</h1><p class="lead">Our results{" and guides" if guides else ""} in under two minutes.</p></header>
<section class="band films">{out}<p class="note">{COOKIES} <a href="{e(SITE["youtube_url"])}">Our YouTube channel</a></p></section>'''


def load_guides():
    out = []
    for f in (ROOT / "guides").glob("*/guide.json"):
        g = json.loads(f.read_text("utf-8"))
        if g["published"] or DRAFT:
            out.append(g | {"dir": f.parent})
    return sorted(out, key=lambda g: g["published_date"], reverse=True)


def guide_list(guides, url):
    return '<div class="guides">' + "".join(f'''<article><p class="note">{e(g["facts"])}</p><h3><a href="{url(g["slug"])}">{e(g["title"])}</a></h3><p><strong>Main trap.</strong> {e(g["main_trap"])}</p><p class="film-link">{film(g, url, "guide")}</p></article>''' for g in guides) + "</div>"


def guides_page(guides, url):
    return f'''<header class="top plain"><h1>Guides</h1><p class="lead">How to use a public dataset, and how to replicate a published paper. Each number is checked in the files themselves.</p></header>
<section class="band sky">{guide_list(guides, url)}</section>'''


def rows_chart(g):
    """Rows against projects for the five countries with the most rows."""
    data = rows_of(g["dir"] / "ppi_rows_and_projects_by_country.csv")[:5]
    top = int(data[0]["rows"])
    bars = "".join(f'<li><span>{e({"Russian Federation": "Russia"}.get(r["country"], r["country"]))}</span><div>' + "".join(f'<p><i class="{k}" style="width:{int(r[k]) / top * 84:.1f}%"></i><b>{int(r[k]):,}</b></p>' for k in ("rows", "projects")) + "</div></li>" for r in data)
    return f'<figure class="counts"><figcaption><h3>Count rows and Brazil leads. Count projects and China does.</h3><p class="note"><i class="rows"></i>Rows <i class="projects"></i>Projects, each counted once. The five countries with the most rows.</p></figcaption><ul>{bars}</ul></figure>'


def guide(g, url, up):
    text = (g["dir"] / "guide.md").read_text("utf-8")
    text = re.sub(r"\{\{url:([\w-]+)\}\}", lambda m: url(m[1]), text)
    steps, rest = re.match(r"## Steps\n(.*?)\n(## .*)", text, re.S).groups()
    steps = [s.split("\n", 1) for s in re.split(r"^### ", steps, flags=re.M)[1:]]
    tabs = "".join(f'<a href="#{g["slug"]}-step-{i}">{i}. {e(t)}</a>' for i, (t, _) in enumerate(steps, 1))
    panels = "".join(f'<div class="panel view step prose wide" id="{g["slug"]}-step-{i}"><h2>Step {i}. {e(t)}</h2>{md(s, g["slug"]).replace("<p>{{chart}}</p>", rows_chart(g) if "{{chart}}" in s else "")}</div>' for i, (t, s) in enumerate(steps, 1))
    rest, byline = rest.rstrip().rsplit("\n\n", 1)
    live = SITE["base_url"] + g["slug"] + "/"
    cite = f'India Evidence Desk ({g["published_date"][:4]}). "{g["title"]}". Published {day(g["published_date"])}. {live}'
    fixes = "".join(f'<li>{day(c["date"])}: {e(c["text"])}</li>' for c in g["corrections"])
    body = md(rest, g["slug"]) + (f'<h2 id="{g["slug"]}-cite">Cite this guide</h2><p class="cite">{e(cite)}</p><button class="copy" type="button" data-copy="{e(cite)}">Copy citation</button><p>Please also cite the {"paper and the data" if "kind" in g else "dataset"}.</p>'
             f'<h2 id="{g["slug"]}-corrections">Corrections</h2>' + (f"<ul>{fixes}</ul>" if fixes else "<p>No corrections so far.</p>"))
    clip = "".join(player(q, up) for q in VIDEOS if q.get("guide") == g["slug"])
    clip = f'<section class="band films">{clip}<p class="note">{COOKIES}</p></section>' if clip else ""
    post = f'<a href="{e(g["linkedin_url"])}">LinkedIn post</a>' if g["linkedin_url"] else ""
    return f'''<header class="top"><h1>{e(g["title"])}</h1><p class="note">{e(g.get("kind", "Dataset guide"))}. Published {day(g["published_date"])}. Last changed {day(g["updated_date"])}.</p><p class="lead">{e(g["summary"])}</p>
<p class="acts"><a class="btn" href="{e(g["data_url"])}">Get the data</a><a href="{SITE["repo_url"]}/tree/main/guides/{g["dir"].name}">Code</a>{post}{film(g, url, "guide")}</p></header>
<section class="band sky tabs"><nav class="pills" aria-label="Steps">{tabs}</nav>{panels}</section>{clip}
<section class="band last"><article class="prose wide">{fold(body, KEEP_OPEN["guide"])}<p class="note">{e(byline)}</p></article></section>'''


def home(papers, guides, posts, order, url):
    if not papers:
        sys.exit("No published paper. Set published to true in a paper's site.json, or build with --draft.")
    p = papers[0]
    latest = [m for i in order for m in [next((m for m in posts if m["info"] is i), None)] if m]
    base = lambda s: "#" if url(s)[0] == "#" else url(s)
    checks = "".join(f"<div>{v.art(a)}<h3>{e(t)}</h3><p>{e(d)}</p></div>" for a, t, d in CHECKS)
    more = f'<section class="band last"><div class="head"><h2>Guides</h2><a href="{url("guides")}">All guides</a></div>{guide_list(guides[:3], url)}</section>' if guides else ""
    who = " and ".join(f'<a href="{e(q["linkedin"])}">{e(q["name"])}</a>' for q in json.loads((HERE / "people.json").read_text("utf-8")))
    feature = v.dots(p) if "dots" in p.get("visuals", {}) else f'''<figure class="show"><figcaption><h2>{e(p["chart"]["title"])}</h2><p>{e(p["short_cite"])}. {e(p["chart"]["subtitle"])}</p></figcaption>{chart(p, True)}
<p class="note">Lines are 95% confidence intervals, clustered by country. One that crosses zero is not significant at the 5% level.</p></figure>'''
    return f'''<section class="hero"><div class="say"><h1>{e(SITE["headline"])}</h1><p>{e(SITE["intro"])}</p>
<p class="acts"><a class="btn" href="{url(p["slug"])}">Read the latest replication</a><a href="{url("macro")}">See the macro tracker</a></p></div>
{feature}</section>
<section class="band"><div class="head"><h2>Latest Indian data</h2><a href="{url("macro")}">Charts, sources and earlier posts</a></div>{tiles(latest, base)}</section>
<section class="band last"><div class="head"><h2>Latest replications</h2><a href="{url("replications")}">All replications</a></div>{cards(papers[:3], url)}{key(url)}</section>{more}
<section class="band mint"><div class="head"><h2>How to check our work</h2><a href="{url("method")}">Our method</a></div><div class="checks">{checks}</div>
<p class="by">Run by {who}, third-year economics students at PES University (PESU). <a href="{url("about")}">About and contact</a></p></section>'''


def links(p, url):
    """The LinkedIn post, the guide and the story behind a paper, each only if it is there."""
    out = f'<a href="{e(p["linkedin_url"])}">LinkedIn post</a>' if p["linkedin_url"] else ""
    if p.get("guide") in {g["slug"] for g in load_guides()}:
        out += f'<a href="{url(p["guide"])}">Replicate it yourself</a>'
    return out + (f'<a href="{url(p["story"]["slug"])}">How we chose it</a>' if "story" in p else "")


def story(p, url, up):
    text = re.sub(r"\{\{url:([\w-]+)\}\}", lambda m: url(m[1]), (p["dir"] / "story.md").read_text("utf-8"))
    title, byline, body = re.match(r"# (.*?)\n+(Drafted by [^\n]*)\n(.*)", text, re.S).groups()
    clip = "".join(player(q, up) for q in VIDEOS if q.get("story") == p["story"]["slug"])
    clip = f'<section class="band films">{clip}<p class="note">{COOKIES}</p></section>' if clip else ""
    return f'''<header class="top plain"><h1>{e(title)}</h1><p class="lead">{e(p["story"]["desc"])}</p><p class="note">Published {day(p["published_date"])}.</p></header>{clip}
<section class="band last"><article class="prose wide">{md(body, p["story"]["slug"])}<p class="note">{e(byline)}</p></article></section>'''


def paper(p, url):
    text = (p["dir"] / "06_writeup.md").read_text("utf-8")
    m = re.match(r"# .*?\n+(Drafted by [^\n]*)\n+## ([^\n]*)\n(.*)", text, re.S)
    if not m:
        sys.exit(f"{p['slug']}: 06_writeup.md must open with a title, a 'Drafted by' line and a ## heading")
    byline, title, body = m.groups()
    body = re.sub(r"^### ", "## ", body, flags=re.M)
    body = md(body, p["slug"])
    k, c = p["cmp"], p["chart"]
    live = SITE["base_url"] + p["slug"] + "/"
    cite = f'India Evidence Desk ({p["published_date"][:4]}). "{title}". Published {day(p["published_date"])}. {live}'
    fixes = "".join(f'<li>{day(c["date"])}: {e(c["text"])}</li>' for c in p["corrections"])
    fixes = f"<ul>{fixes}</ul>" if fixes else "<p>No corrections so far.</p>"
    code = f'{SITE["repo_url"]}/tree/main/papers/{p["dir"].name}'
    has = "visuals" in p
    views = [("estimate", "Main estimate", f'<figure class="full"><figcaption><h2>{e(c["title"])}</h2><p>{e(c["subtitle"])}</p></figcaption>{chart(p)}<p class="note">{e(c["note"])}</p><p class="note">{e(c["source"])}</p></figure>')]
    views += [(i, t, draw(p)) for k, i, t, draw in (("sizes", "sizes", "Typical and average size", v.sizes), ("leaveout", "countries", "Leave one country out", v.leaveout), ("map", "map", "Where and when", v.world), ("ladder", "types", "Contract types", v.ladder)) if k in p.get("visuals", {})]
    tabs = "".join(f'<a href="#{p["slug"]}-{i}">{t}</a>' for i, t, _ in views)
    panels = "".join(f'<div class="panel view" id="{p["slug"]}-{i}">{h}</div>' for i, _, h in views)
    body += (f'<h2 id="{p["slug"]}-cite">Cite this replication</h2><p class="cite">{e(cite)}</p><button class="copy" type="button" data-copy="{e(cite)}">Copy citation</button><p>Please also cite the original paper.</p>'
             f'<h2 id="{p["slug"]}-corrections">Corrections</h2>{fixes}')
    return f'''<header class="top{" pictured" if has else ""}"><div><h1>{e(title)}</h1><p class="note">{e(p["theme"])}. Published {day(p["published_date"])}. Last changed {day(p["updated_date"])}.</p>
<p class="lead">{e(" ".join(p["summary"]))}</p>
<p class="acts"><a class="btn" href="{e(p["paper_url"])}">Original paper</a><a href="{e(code)}">Code and result tables</a>{links(p, url)}{film(p, url)}</p></div>{f'<div class="pic">{v.art(p["visuals"]["art"])}</div>' if has else ""}
{facts(k, p["main_limit"])}</header>
<section class="band sky tabs"><nav class="pills" aria-label="Charts">{tabs}</nav>{panels}</section>
<section class="band last"><article class="prose wide">{fold(body, KEEP_OPEN["paper"])}<p class="note">{e(byline)}</p></article></section>'''


def simple(name, url):
    text = (HERE / "pages" / f"{name}.md").read_text("utf-8")
    text = re.sub(r"\{\{url:(\w+)\}\}", lambda m: url(m[1]), text)
    title, body = re.match(r"# (.*?)\n(.*)", text, re.S).groups()
    body = md(body, name)
    ruler = ('<figure class="ruler" role="img" aria-label="Scale of the gap between our estimate and the paper: Exact up to 5%, Close up to 25%, Qualitative beyond 25%."><div><i>Exact</i><i>Close</i><i>Qualitative</i></div>'
             '<p><span>0%</span><span>5%</span><span>25%</span><span>and more</span></p><figcaption>Gap between our estimate and the paper\'s, when the sign and significance match</figcaption></figure>')
    grades = ruler + '<dl class="grades">' + "".join(f"<div><dt>{g}</dt><dd>{d}</dd></div>" for g, d in GRADES) + "</dl>"
    body = body.replace("<p>{{grades}}</p>", grades).replace("<p>{{people}}</p>", people())
    return f'<header class="top plain"><h1>{e(title)}</h1></header><section class="band last page-{name}"><article class="prose wide">{fold(body, KEEP_OPEN[name])}</article></section>'


def gaps(body):
    if not DRAFT and re.search(r"\[\[[A-Za-z]", body):
        sys.exit("Unfilled gap: " + re.search(r"\[\[[A-Za-z].*?\]\]", body)[0])
    return re.sub(r"\[\[([A-Za-z].*?)\]\]", r"<mark>To fill: \1</mark>", body)


NAV = (("", "Home"), ("replications", "Replications"), ("guides", "Guides"), ("macro", "Macro tracker"), ("videos", "Videos"), ("method", "Method"), ("about", "About"))


def shell(body, url, here, logo):
    guides = {g["slug"] for g in load_guides()}
    on = here if here in dict(NAV) else "guides" if here in guides else "replications"
    nav = "".join(f'<a href="{url(s)}"{" aria-current=page" if s == on else ""}>{t.replace(' tracker', '<span> tracker</span>')}</a>' for s, t in NAV if s != "guides" or guides)
    draft = '<p class="draft">Private draft. Not published.</p>' if DRAFT else ""
    return f'''<a class="skip" href="#main">Skip to content</a>{draft}<header class="bar"><a class="brand" href="{url("")}"><img src="{logo}" width="56" height="56" alt=""><span>{e(SITE["name"])}<small>{e(SITE["tagline"])}</small></span></a><nav aria-label="Site">{nav}</nav></header>
<main id="main" tabindex="-1">{body}</main><footer><div><p>{e(SITE["name"])}</p><p>{e(SITE["description"])}</p><p>Informational only. Not investment advice.</p></div><nav aria-label="Links"><a href="mailto:{SITE["email"]}">{SITE["email"]}</a><a href="{e(SITE["repo_url"])}">Code on GitHub</a><a href="{e(SITE["linkedin_url"])}">LinkedIn</a><a href="{e(SITE["youtube_url"])}">YouTube</a></nav></footer>'''


def doc(title, inner, font, extra="", desc="", script=""):
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{e(title)}</title>{extra}
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{e(desc or SITE["description"])}">
{'<meta name="robots" content="noindex">' if DRAFT else ""}<style>{CSS.replace("FONT_URL", font)}</style></head><body>{inner}<script>{JS}{script}</script></body></html>'''


def main():
    papers = sorted(load_papers(), key=lambda p: p["published_date"], reverse=True)
    posts, order = load_posts()
    guides = load_guides()

    def pages(url, up=""):
        yield "", SITE["name"], SITE["description"], home(papers, guides, posts, order, url)
        yield "replications", "Replications", "All replications, with grades and main limits.", replications(papers, url)
        for p in papers:
            yield p["slug"], p["question"], " ".join(p["summary"]), paper(p, url)
            if "story" in p:
                yield p["story"]["slug"], p["story"]["title"], p["story"]["desc"], story(p, url, up)
        if guides:
            yield "guides", "Guides", "How to use public datasets and how to replicate a published paper, step by step.", guides_page(guides, url)
        for g in guides:
            yield g["slug"], g["title"], g["summary"], guide(g, url, up)
        yield "macro", "Indian macro tracker", "The latest release of five Indian economic indicators, with charts and sources.", macro(posts, order)
        yield "videos", "Videos", "Short videos on our results.", videos(papers, guides, url, up)
        yield "method", "Method", "How papers are chosen, rebuilt and graded, and how macro posts are checked.", simple("method", url)
        yield "about", "About", "Who runs India Evidence Desk, and how to reach us.", simple("about", url)

    out = ROOT / "_site"
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(HERE / "assets", out / "assets")
    base = SITE["base_url"]

    def write(f, here, up, title, desc, body):
        url = lambda s: up + (s + "/" if s else "")
        body = body.replace("p = 0.", "p\u00a0=\u00a00.")     # keeps a p-value on one line
        card = f"card-{here or 'home'}.png"
        card = card if (HERE / "assets" / card).exists() else "card-home.png"
        name = title if title == SITE["name"] else f'{title} | {SITE["name"]}'
        tags = f'''
<link rel="canonical" href="{base}{here + "/" if here else ""}"><link rel="icon" href="{up}assets/favicon-32.png" sizes="32x32"><link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website"><meta property="og:site_name" content="{e(SITE["name"])}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{base}{here + "/" if here else ""}"><meta property="og:image" content="{base}assets/{card}"><meta name="twitter:card" content="summary_large_image">'''
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(doc(name, shell(gaps(body), url, here, up + "assets/logo.png"), up + "assets/font.woff2", tags, desc), "utf-8")

    for up in ("./", "../"):
        for here, title, desc, body in pages(lambda s: up + (s + "/" if s else ""), up):
            if bool(here) == (up == "../"):
                write(out / here / "index.html", here, up, title, desc, body)
    write(out / "404.html", "404", base, "Page not found", "", f'<header class="top"><h1>Page not found</h1><p class="lead"><a href="{base}">Go to the home page</a></p></header>')
    if DRAFT:
        url = lambda s: "#" + (s or "home")
        logo = "data:image/png;base64," + base64.b64encode((HERE / "assets" / "logo.png").read_bytes()).decode()
        body = "".join(f'<div class="page" id="{h or "home"}"{' data-nav="guides"' if h in {g["slug"] for g in guides} else ""}{" hidden" if h else ""}>{gaps(b)}</div>' for h, _, _, b in pages(url))
        f = ROOT / "_preview" / "index.html"
        f.parent.mkdir(exist_ok=True)
        search = '<meta name="claude:search" content="Private draft of a website with replications of published economic research and a tracker of Indian economic data. It has a home page with a field of dots, one per project record, a list of replications, one page per paper with an estimate chart and a world map of its records, a macro tracker with line charts, a videos page, a method page and an about page.">'
        f.write_text(doc("Replication series website", shell(body, url, "", logo), "data:font/woff2;base64," + base64.b64encode((HERE / "assets" / "font.woff2").read_bytes()).decode(), search, script=(HERE / "preview.js").read_text("utf-8")), "utf-8")
    print(f"{len(papers)} paper(s), {len(posts)} macro post(s) and {len(guides)} guide(s) built")


main()
