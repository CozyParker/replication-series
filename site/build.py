"""Build the website from the paper folders.

python site/build.py            published papers only; stops if a [[gap]] is unfilled
python site/build.py --draft    every paper, with a draft notice and gaps marked
Charts and drawings are in visuals.py and art/.
Output: _site/ (one folder per page). A draft also writes _preview/index.html, all pages in one file.
Macro posts come from macro/posts/, filled by import_macro.py.

A paper appears once its folder has a site.json. Only that file, 05_comparison.csv,
06_writeup.md and the chart's source file are read; nothing in 02_data/ is touched.
A dataset guide is a folder in guides/ with guide.json and guide.md.
The reliability log is log/errors.csv, filled by import_log.py, and log/pieces.json.
"""
import base64, csv, gzip, hashlib, html, json, re, shutil, sys
from datetime import date
from pathlib import Path
import markdown
import visuals as v

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DRAFT = "--draft" in sys.argv
SITE = json.loads((HERE / "site.json").read_text("utf-8"))
JS = (HERE / "site.js").read_text("utf-8") + (HERE / "app.js").read_text("utf-8")
CSS = (HERE / "style.css").read_text("utf-8") + (HERE / "app.css").read_text("utf-8")
NEXT = json.loads((ROOT / "macro" / "releases.json").read_text("utf-8"))      # expected dates of the next official releases
LIMIT = 100_000                                                             # bytes, compressed, for the first view of a page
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
        # A paper that prints a 95% interval in place of a standard error gives it as `paper_interval` in site.json.
        se = float(k["paper_se"]) if k["paper_se"] else (c["paper_interval"][1] - c["paper_interval"][0]) / 2 / 1.96
        p["points"] = [("Published in the paper", int(k["paper_n"]), float(k["paper_coef"]), se, "theirs"),
                       ours(c["headline_check"], c.get("headline_label", "Our rebuild"))] + [ours(r["check"], r["label"]) for r in c["rows"]]
        papers.append(p)
    papers.sort(key=lambda p: p["published_date"], reverse=True)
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


def follow(m):
    i, nxt = m["info"], NEXT.get(m["info"]["id"])
    when = f'<p class="next" data-until="{nxt}"><strong>Next release</strong> Expected {day(nxt)}. <a href="release-{i["slug"]}.ics" download>Add to calendar</a></p>' if nxt else ""
    return f'<div class="do"><button type="button" data-follow="{i["slug"]}" aria-pressed="false">Follow</button>{share("macro", i["name"], "#macro-" + i["slug"])}</div>{when}'


def calendar(i):
    d = NEXT[i["id"]].replace("-", "")
    return "\r\n".join(["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//India Evidence Desk//Releases//EN", "BEGIN:VEVENT", f'UID:{i["slug"]}-{d}@indiaevidencedesk', f"DTSTAMP:{d}T000000Z", f"DTSTART;VALUE=DATE:{d}",
                        f'SUMMARY:{i["name"]}: expected release', f'DESCRIPTION:Expected date. The official source may change it. {SITE["base_url"]}macro/', "END:VEVENT", "END:VCALENDAR", ""])


def share(slug, title, tail=""):
    return f'<button type="button" data-share="{SITE["base_url"]}{slug + "/" if slug else ""}{tail}" data-title="{e(title)}">Share</button>'


def save(item):
    return f'<button type="button" data-save="{item}" aria-pressed="false">Save</button>'


def tiles(latest, base):
    """Newest reading of each indicator with its drawing and a small chart. The first one is large."""
    return '<div class="tiles">' + "".join(
        f'<a href="{base("macro")}{"" if base("macro") == "#" else "#"}macro-{m["info"]["slug"]}"><div>{v.art(m["info"]["slug"])}<span class="long">{e(m["info"]["name"])}</span><span class="short">{e(m["info"]["short"])}</span></div><b>{e(m["value"])}</b><small>{e(m["when"])}</small>{macro_chart(m, True)}</a>'
        for m in latest) + "</div>"


def macro(posts, order):
    latest = [next(m for m in posts if m["info"] is i) for i in order if any(m["info"] is i for m in posts)]
    body = "".join(f'<section class="reading panel" id="macro-{m["info"]["slug"]}"><div><h2>{e(m["info"]["name"])}</h2><p class="big">{e(m["value"])}</p><p class="when">{e(m["when"])}</p>{post_body(m, 1)}{follow(m)}</div>{macro_chart(m)}</section>' for m in latest)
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
        out.append(f'<li class="{who}"><div class="lab">{e(label)}<small>{n:,} {c.get("unit") or p.get("unit", "records")}</small></div>'
                   f'<div class="track">{grid}<span class="ci" style="left:{x(a)};width:{(z - a) / (hi - lo) * 100:.2f}%"></span>'
                   f'<span class="dot" style="left:{x(b)}"></span><b style="left:{x(b)}">{b:.{c.get("digits", 3)}f}</b></div></li>')
    ticks = "".join(f'<span style="left:{x(t)}">{t:.{c.get("tick_digits", 1)}f}</span>' for t in c["ticks"])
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
<p class="one">{e(q["one"])}</p><p class="one"><strong class="grade {k["grade"].lower()}">{e(k["grade"])} match</strong></p>{facts(k)}<p class="limit"><strong>Main limit.</strong> {e(q["main_limit"])}</p><p class="film-link">{film(q, url)}</p></div></article>'''
    return out


def switch(url, on):
    """Replications and guides share one tab on a phone."""
    return '<nav class="switch" aria-label="Research">' + "".join(f'<a href="{url(s)}"{" aria-current=page" if s == on else ""}>{t}</a>' for s, t in (("replications", "Replications"), ("guides", "Guides"))) + "</nav>"


def replications(papers, url):
    themes = sorted({p["theme"] for p in papers})
    pick = ('<div class="pick" role="group" aria-label="Filter by theme">' + "".join(
        f'<button type="button" aria-pressed="{"true" if not t else "false"}" data-pick="{e(t)}">{e(t) or "All themes"}</button>' for t in [""] + themes) + "</div>") if len(papers) >= 5 else ""
    return f'''<header class="top plain"><h1>Replications</h1><p class="lead">Published studies in monetary policy, gender and development economics, rebuilt from public data. Newest first.</p>{switch(url, "replications")}</header>
<section class="band{"" if pick else " sky"}">{pick + listing(papers, url) if pick else cards(papers, url) + key(url)}<p class="note"><a href="{url("reliability-log")}">Reliability log</a>: every error we have recorded in these studies.</p></section>'''


def people():
    return '<div class="people">' + "".join(f'<div><h3>{e(q["name"])}</h3><p>{e(q["role"])}</p><p>{e(q["text"])}</p><p><a href="{e(q["linkedin"])}">{e(q["name"].split()[0])} on LinkedIn</a></p></div>'
        for q in json.loads((HERE / "people.json").read_text("utf-8"))) + "</div>"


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
<div><h2>{e(q["title"])}</h2><p class="note">{day(q["published_date"])}. {length(q)}.</p><p class="say-more">{e(q["text"])}</p><div class="do">{save("video-" + q["slug"])}<button type="button" data-share="{watch}" data-title="{e(q["title"])}">Share</button></div><p class="acts">{more}<a href="{watch}">Watch on YouTube</a></p>
<details class="fold"><summary><h3>Transcript</h3></summary><p>{e(q["transcript"])}</p></details></div></article>'''


COOKIES = "Pressing play loads the video from YouTube, which may set cookies."


def videos(papers, guides, url, up):
    known = {p["slug"] for p in papers}, {g["slug"] for g in guides}
    stories = {p["story"]["slug"] for p in papers if "story" in p}
    out = ""
    for q in VIDEOS:
        more = f'<a href="{url(q["paper"])}">Full write-up</a>' if q.get("paper") in known[0] else f'<a href="{url(q["guide"])}">Full guide</a>' if q.get("guide") in known[1] else f'<a href="{url(q["story"])}">Full story</a>' if q.get("story") in stories else f'<a href="{url("reliability-log")}">Full log</a>' if q.get("log") else ""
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
    return f'''<header class="top plain"><h1>Guides</h1><p class="lead">How to use a public dataset, and how to replicate a published paper. Each number is checked in the files themselves.</p>{switch(url, "guides")}</header>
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
<p class="acts"><a class="btn" href="{e(g["data_url"])}">Get the data</a><a href="{SITE["repo_url"]}/tree/main/guides/{g["dir"].name}">Code</a>{post}{film(g, url, "guide")}</p><div class="do">{save(g["slug"])}{share(g["slug"], g["title"])}</div></header>
<section class="band sky tabs"><nav class="pills" aria-label="Steps">{tabs}</nav>{panels}</section>{clip}
<section class="band last"><article class="prose wide">{fold(body, KEEP_OPEN["guide"])}<p class="note">{e(byline)}</p></article></section>'''


def row(href, title, small, right="", attrs=""):
    return f'<a class="row" href="{href}"{attrs}><span><b>{e(title)}</b><small>{e(small)}</small></span>{right}</a>'


def newest(papers, guides, posts, url):
    """Everything with a date, newest first. app.js marks what came after the reader's last visit."""
    hop = lambda page, spot: (url(page) if url(page)[0] != "#" else "") + "#" + spot
    known = {m["info"]["id"]: m for m in reversed(posts)}
    items = [(p["published_date"], url(p["slug"]), p["question"], "Replication") for p in papers]
    items += [(g["published_date"], url(g["slug"]), g["title"], g.get("kind", "Dataset guide")) for g in guides]
    items += [(q["published_date"], hop("videos", "video-" + q["slug"]), q["short"], "Video") for q in VIDEOS]
    items += [(m["published_date"], hop("macro", "macro-" + m["info"]["slug"]), f'{m["info"]["short"]}: {m["value"]}', "Data, " + m["when"]) for m in known.values()]
    items.sort(key=lambda i: i[0], reverse=True)
    return "".join(row(h, t, f"{k}. {day(d)}", "<em hidden>New</em>", f' data-date="{d}"') for d, h, t, k in items[:5])


def guess(posts, url):
    m = next(m for m in posts if m["info"]["id"] == "cpi_yoy")
    (d0, v0), (d1, v1) = [(date.fromisoformat(r["date"]), float(r["value"])) for r in m["rows"][-2:]]
    lo, hi = max(0, int(v0) - 2), int(v0) + 2
    name = lambda d: f"{MONTHS[d.month - 1]} {d.year}"
    to = url("macro") if url("macro")[0] != "#" else ""
    return f'''<section class="ask" data-actual="{v1}"><div><h2>Guess first</h2><p>Consumer price inflation was {v0:.2f}% in {name(d0)}. What was it in {name(d1)}?</p></div>
<div><output for="guess">{(lo + hi) / 2:.2f}%</output><input type="range" id="guess" aria-label="Your guess, in per cent" min="{lo}" max="{hi}" step="0.01" value="{(lo + hi) / 2}"><button type="button" class="btn">Show the figure</button><p aria-live="polite" hidden><b>{v1:.2f}%.</b> <span></span> <a href="{to}#macro-inflation">See the chart</a></p></div></section>'''


def releases(order, url):
    to = url("macro") if url("macro")[0] != "#" else ""
    todo = sorted((NEXT[i["id"]], n, i) for n, i in enumerate(order) if i["id"] in NEXT)
    return "".join(row(f'{to}#macro-{i["slug"]}', i["name"], f"Expected {day(d)}", "<small data-away></small>", f' data-until="{d}"') for d, _, i in todo)


def today(papers, guides, posts, order, url):
    p = next((p for p in papers if "headline" in p.get("visuals", {}).get("dots", {})), None)
    if not p:
        sys.exit("Today needs one published paper with a dots picture. Build with --draft to see the rest.")
    latest = [m for i in order for m in [next((m for m in posts if m["info"] is i), None)] if m]
    base = lambda s: "#" if url(s)[0] == "#" else url(s)
    return f'''<section class="opening">{v.dots(p, True)}<p class="go"><a href="{url(p["slug"])}">Read it in 60 seconds</a></p></section>
<div class="duo-list band"><section><h2 id="latest">Latest</h2>{newest(papers, guides, posts, url)}</section>
<section><h2>Next releases</h2>{releases(order, url)}</section></div>
{guess(posts, url)}
<section class="band"><div class="head"><h2>India in five numbers</h2><a href="{url("macro")}">Charts and sources</a></div>{tiles(latest, base)}</section>'''


def saved(papers, guides, posts, order, url):
    """Every item is in the page, hidden. app.js shows the ones this reader saved or follows."""
    hop = lambda page, spot: (url(page) if url(page)[0] != "#" else "") + "#" + spot
    items = [(p["slug"], url(p["slug"]), p["question"], "Replication") for p in papers] + [(g["slug"], url(g["slug"]), g["title"], "Guide") for g in guides]
    items += [("video-" + q["slug"], hop("videos", "video-" + q["slug"]), q["short"], "Video, " + length(q)) for q in VIDEOS]
    now = {m["info"]["id"]: m["value"] for m in reversed(posts)}
    kept = "".join(row(h, t, k, "", f' data-kept="{i}" hidden') for i, h, t, k in items)
    figs = "".join(row(hop("macro", "macro-" + i["slug"]), i["name"], f'Next expected {day(NEXT[i["id"]])}' if i["id"] in NEXT else "", f'<strong>{e(now[i["id"]])}</strong>', f' data-followed="{i["slug"]}" hidden') for i in order if i["id"] in now)
    return f'''<header class="top plain"><h1>Saved</h1><p class="lead">Kept in this browser. No account needed.</p></header>
<div class="duo-list band"><section><h2>Studies, guides and videos</h2><p class="tip" data-inapp hidden>You are inside another app. Its browser may not keep your list. Open this page in Chrome or Safari.</p>{kept}<p class="empty">Nothing saved yet. Tap Save on a study, a guide or a video. <a href="{url("replications")}">Find a study</a></p></section>
<section><h2>Figures you follow</h2>{figs}<p class="empty">None yet. Tap Follow on a figure. <a href="{url("macro")}">See the five figures</a></p></section>
<section><h2>Keep it on your phone</h2><p>It opens like an app, and pages you have opened work without a signal.</p><button type="button" class="btn" id="install" hidden>Add to Home screen</button><p><b>Android, in Chrome.</b> Open the menu, then tap Add to Home screen.</p><p><b>iPhone, in Safari.</b> Tap Share, then Add to Home Screen.</p></section>
<section><h2>About us</h2>{row(url("about"), "Who runs this", "Two economics students, and how to reach us")}{row(url("method"), "Method", "How each result is checked and graded")}{row(url("reliability-log"), "Reliability log", "Every error we have recorded in our studies")}</section></div>'''


def landing(papers, guides, posts, order, url):
    """The main address. Its own page, styles and script in landing.html; numbers come from the result tables."""
    page = (HERE / "landing.html").read_text("utf-8")
    p = next(p for p in papers if p["slug"] == "contract-risk-private-investment")
    est = {r["country_left_out"]: float(r["coef"]) for r in v.table(p, "leave_one_country_out.csv")}
    n = dict(v.counts(p, "country"))
    named = "China,India,Turkey,Brazil,South Africa,Mexico,Vietnam,Sri Lanka,Thailand,Peru".split(",")
    rest = [est[c] for c in est if c not in named]
    show = lambda x: f"{x:.3f}"
    sheet = [[c, n[c], show(est[c])] for c in named] + [["", sum(n.values()) - sum(n[c] for c in named), "0.36"]]
    if any(round(x, 2) not in (0.35, 0.36, 0.37) for x in rest):
        sys.exit("landing: the smaller countries no longer give about 0.36")
    to = url("macro") if url("macro")[0] != "#" else ""
    now = {m["info"]["id"]: m for m in reversed(posts)}
    figs = "".join(f'<li><a href="{to}#macro-{i["slug"]}"><div><b>{e(i["name"])}</b><small>{e(now[i["id"]]["when"])}</small></div><strong{" class=long" if len(now[i["id"]]["value"]) > 8 else ""}>{e(now[i["id"]]["value"])}</strong></a></li>' for i in order if i["id"] in now)
    soon = "".join(f'<li class="next" data-until="{d}" hidden><b>Next, on {day(d)}</b><small>{e(" and ".join(i["name"] for i in order if NEXT.get(i["id"]) == d))}. Expected date.</small></li>' for d in sorted(set(NEXT.values())))
    for q in papers[:3]:
        if set(q.get("landing", {})) != {"big", "text"}:
            sys.exit(f"{q['slug']}: site.json needs landing.big and landing.text, for its card on the landing page")
    studies = "".join(f'<a href="{url(q["slug"])}"><span class="art">{v.art(q["visuals"]["art"])}</span><div><strong>{e(q["landing"]["big"])}</strong><h3>{e(q["question"])}</h3><p>{e(q["landing"]["text"])}</p><u>Read the study</u></div></a>' for q in papers[:3])
    lessons = "".join(f'<li><a href="{url(g["slug"])}"><b>{e(g["title"])}</b><small>{e(g["facts"])}</small></a></li>' for g in guides[:4])
    fixed, slug_ = max((c["date"], x["slug"]) for x in papers + guides for c in x["corrections"])
    fix = f'<a href="{url(slug_) if to else ""}#{slug_}-corrections">See the latest, from {day(fixed)}</a>'
    films = "".join(f'<a href="{(url("videos") if to else "") + "#video-" + q["slug"]}"><img src="{{{{assets}}}}{q["image"]}" alt="" loading="lazy"><b>{e(q["short"])}</b><small>{length(q)}</small></a>' for q in VIDEOS)
    fill = {"sheet": json.dumps(sheet, ensure_ascii=False), "others": str(len(rest)), "low": show(min(rest)), "high": show(max(rest)), "paper": show(float(p["cmp"]["paper_coef"])), "total": f"{sum(n.values()):,}", "figs": figs + soon, "studies": studies, "lessons": lessons, "fix": fix, "vids": films,
            "draft": "Private draft, not published. " if DRAFT else "", "repo": SITE["repo_url"], "linkedin": SITE["linkedin_url"], "youtube": SITE["youtube_url"]}
    page = re.sub(r"\{\{(?!url:|assets|root)([\w-]+)\}\}", lambda m: fill[m[1]], page)
    return re.sub(r"\{\{url:([\w-]*)\}\}", lambda m: url(m[1]), page)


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
    cards = "".join(f'<li class="{c[4]}"><small>{n} of {len(p["cards"])}</small><h3>{e(c[0])}</h3>{f"<b>{e(c[1])}</b>" if c[1] else ""}<p{"" if c[1] else " class=big-text"}>{e(c[2])}</p>{f"<p><small>{e(c[3])}</small></p>" if c[3] else ""}</li>' for n, c in enumerate(p["cards"], 1))
    pips = "".join(f'<button type="button" aria-label="Card {n}: {e(c[0])}"><i></i></button>' for n, c in enumerate(p["cards"], 1))
    return f'''<header class="top{" pictured" if has else ""}"><div><h1>{e(title)}</h1><p class="note">{e(p["short_cite"])}. Published {day(p["published_date"])}. Last changed {day(p["updated_date"])}.</p>
<p class="lead">{e(" ".join(p["summary"]))}</p></div>{f'<div class="pic">{v.art(p["visuals"]["art"])}</div>' if has else ""}</header>
<section class="brief"><ol class="story" tabindex="0" aria-label="The study in {len(p["cards"])} cards">{cards}</ol><div class="pips">{pips}</div></section>
<section class="band sum"><div class="do">{save(p["slug"])}{share(p["slug"], p["question"])}</div>{facts(k, p["main_limit"])}
<p class="acts"><a class="btn" href="{e(p["paper_url"])}">Original paper</a><a href="{e(code)}">Code and result tables</a>{links(p, url)}{film(p, url)}{log_link(p, url)}</p></section>
<section class="band sky tabs"><nav class="pills" aria-label="Charts">{tabs}</nav>{panels}</section>
<section class="band last"><article class="prose wide">{fold(body, KEEP_OPEN["paper"])}<p class="note">{e(byline)}</p></article></section>'''


def simple(name, url):
    text = (HERE / "pages" / f"{name}.md").read_text("utf-8")
    text = re.sub(r"\{\{url:([\w-]+)\}\}", lambda m: url(m[1]), text)
    title, body = re.match(r"# (.*?)\n(.*)", text, re.S).groups()
    body = md(body, name)
    ruler = ('<figure class="ruler" role="img" aria-label="Scale of the gap between our estimate and the paper: Exact up to 5%, Close up to 25%, Qualitative beyond 25%."><div><i>Exact</i><i>Close</i><i>Qualitative</i></div>'
             '<p><span>0%</span><span>5%</span><span>25%</span><span>and more</span></p><figcaption>Gap between our estimate and the paper\'s, when the sign and significance match</figcaption></figure>')
    grades = ruler + '<dl class="grades">' + "".join(f"<div><dt>{g}</dt><dd>{d}</dd></div>" for g, d in GRADES) + "</dl>"
    body = body.replace("<p>{{grades}}</p>", grades).replace("<p>{{people}}</p>", people())
    return f'<header class="top plain"><h1>{e(title)}</h1></header><section class="band last page-{name}"><article class="prose wide">{fold(body, KEEP_OPEN[name])}</article></section>'


WHO = {"audit": "Same AI, separate audit", "self": "Same AI, while working", "person": "A person", "other_ai": "A different AI", "author": "The paper's authors"}
ERRORS = rows_of(ROOT / "log" / "errors.csv")
if any(r["found_by"] not in WHO or r["stage"] not in ("before", "after") for r in ERRORS):
    sys.exit("log/errors.csv: unknown found_by or stage")


def logged(p, stage=None):
    return [r for r in ERRORS if r["piece"] == p["dir"].name.split("_")[0] and stage in (None, r["stage"])]


def log_link(p, url):
    """From a paper's page to its part of the log."""
    to = f'{url("reliability-log") if url("reliability-log")[0] != "#" else ""}#log-{p["slug"]}'
    return f'<a href="{to}">Reliability log ({len(logged(p))} errors)</a>' if logged(p) else ""


def reliability(papers, url):
    """Every recorded error in the published replications. Counts come from log/errors.csv."""
    about = {q["slug"]: q for q in json.loads((ROOT / "log" / "pieces.json").read_text("utf-8"))}
    shown = [p for p in papers if logged(p)]
    if any(p["slug"] not in about for p in shown):
        sys.exit("log/pieces.json: a paper with errors has no entry")
    rows = [r for p in shown for r in logged(p)]
    n = lambda **k: sum(all(r[a] == b for a, b in k.items()) for r in rows)
    same = n(found_by="audit") + n(found_by="self")
    dots = lambda rs: "".join(f'<i class="{r["found_by"]}"></i>' for r in sorted(rs, key=lambda r: list(WHO).index(r["found_by"])))
    pic = "".join(f'<li><a href="#log-{p["slug"]}">{e(p["short_cite"])}</a>' + "".join(
        f'<div class="{s}"><small>{len(logged(p, s))} {t}</small><p aria-hidden="true">{dots(logged(p, s))}</p></div>' for s, t in (("before", "caught before publication"), ("after", "reached readers"))) + "</li>" for p in shown)
    legend = "".join(f'<li><i class="{k}" aria-hidden="true"></i>{e(t)}: {n(found_by=k)}</li>' for k, t in WHO.items())
    items = lambda rs: '<ol class="errs">' + "".join(f'<li><p><b>{e(r["type"])}.</b> {e(r["what"])}</p><p class="note">Found by: {e(WHO[r["found_by"]].lower().replace("ai", "AI"))}. {e(r["outcome"])}</p></li>' for r in rs) + "</ol>"
    ul = lambda x: "<ul>" + "".join(f"<li>{e(i)}</li>" for i in x) + "</ul>"
    out = ""
    for p in shown:
        a, was, now = about[p["slug"]], logged(p, "before"), logged(p, "after")
        clip = "".join(f'<a href="{url("videos")}{"" if url("videos")[0] == "#" else "#video-" + q["slug"]}">Watch the log in {length(q)}</a>' for q in VIDEOS if q.get("log") == a["id"])
        fold_ = lambda t, body: f'<details class="fold"><summary><h3>{t}</h3></summary>{body}</details>'
        checks = '<dl class="grades">' + "".join(f"<div><dt>{e(w)}</dt><dd>{e(c)}.{"" if r == "None" else f" <b>{e(r.rstrip('.'))}.</b>"}</dd></div>" for w, c, r in a["checks"]) + "</dl>"
        out += (f'<section class="band" id="log-{p["slug"]}"><h2>{e(p["question"])}</h2><p class="note">{e(p["short_cite"])}. Published {day(p["published_date"])}.</p><p class="acts"><a href="{url(p["slug"])}">Read the study</a>{clip}</p>'
                f'<h3 class="sub">Reached readers: {len(now)}</h3>{items(now) if now else "<p>None recorded.</p>"}'
                + fold_(f"Caught before publication: {len(was)}", items(was)) + fold_("What AI did, and what a person did", "<h4>AI</h4>" + ul(a["ai"]) + "<h4>Person</h4>" + ul(a["human"]))
                + fold_("Who checked it", checks) + fold_("What the records cannot show", ul(a["gaps"])) + "</section>")
    return f'''<header class="top plain"><h1>Reliability log</h1><p class="lead">AI (artificial intelligence) does most of the work on our studies. This page lists every error we have recorded in it: {len(rows)} in {len(shown)} studies, {n(stage="before")} caught before publication and {n(stage="after")} that reached readers.</p></header>
<section class="band sky"><h2>Who found them</h2><p>The same AI found {same} of the {len(rows)}. So this mostly shows AI checking itself, which is weak evidence.</p><ul class="errkey">{legend}</ul><ul class="errpic">{pic}</ul></section>
{out}<section class="band sky"><h2>How to read this log</h2><ul class="how">
<li><b>What counts.</b> A file, text, check or statement about the results that was wrong, misleading, incomplete or against our own rules. Matters of taste do not count.</li>
<li><b>Errors are not equal.</b> A missing chart description and a wrong quote each count once.</li>
<li><b>Few errors does not mean correct.</b> The list holds only what someone found.</li>
<li><b>Approval is not a check.</b> It counts as a check of the numbers only when a record shows what was checked.</li>
<li><b>Nothing is deleted.</b> When an error is fixed, the fix is added to its entry.</li>
<li><b>What is covered.</b> The research, texts and charts, not how the videos were made. Entries come from audit reports, working notes and the public code history. The reports and notes are not public.</li>
</ul><p>Found another one? <a href="mailto:{SITE["email"]}">Write to us</a>. <a href="{SITE["repo_url"]}/blob/main/log/errors.csv">The log as a data file</a></p></section>'''


def gaps(body):
    if not DRAFT and re.search(r"\[\[[A-Za-z]", body):
        sys.exit("Unfilled gap: " + re.search(r"\[\[[A-Za-z].*?\]\]", body)[0])
    return re.sub(r"\[\[([A-Za-z].*?)\]\]", r"<mark>To fill: \1</mark>", body)


NAV = (("today", "Today"), ("replications", "Research"), ("guides", "Guides"), ("macro", "Data"), ("videos", "Videos"), ("saved", "Saved"), ("method", "Method"), ("about", "About"))
DOCK = (("today", "Today", "M4 11 12 4l8 7v9H4z"), ("replications", "Research", "M6 3h9l4 4v14H6zM9 12h7M9 16h7"), ("macro", "Data", "M4 20V4m0 16h16M8 15l4-5 3 3 5-7"),
        ("videos", "Watch", "M6 5a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2zM10.500 9l4 3-4 3z"), ("saved", "Saved", "M6 4h12v17l-6-4-6 4z"))
OPENS = {"guides": "replications", "reliability-log": "replications", "method": "saved", "about": "saved"}         # which bottom tab lights up for a page without one


def section(here):
    guides = {g["slug"] for g in load_guides()}
    return here if here in dict(NAV) else "guides" if here in guides else "" if here in ("", "404", "reliability-log") else "replications"


def icon(d):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'


def shell(body, url, here, logo):
    on = section(here)
    nav = "".join(f'<a href="{url(s)}"{" aria-current=page" if s == on else ""}>{t}</a>' for s, t in NAV)
    dock = "".join(f'<a href="{url(s)}"{" aria-current=page" if s == OPENS.get(on, on) else ""}>{icon(d)}{t}</a>' for s, t, d in DOCK)
    draft = '<p class="draft">Private draft. Not published.</p>' if DRAFT else ""
    here_url = SITE["base_url"] + (here + "/" if here not in ("", "404") else "")
    return f'''<a class="skip" href="#main">Skip to content</a>{draft}<header class="bar"><a class="brand" href="{url("today")}"><img src="{logo}" width="56" height="56" alt=""><span>{e(SITE["name"])}<small>{e(SITE["tagline"])}</small></span></a><nav aria-label="Site">{nav}</nav><button type="button" class="send" data-share="{here_url}" data-title="{e(SITE["name"])}" aria-label="Share this page">{icon("M12 15V3m-4 4 4-4 4 4M5 12v8h14v-8")}</button></header>
<main id="main" tabindex="-1">{body}</main><footer><div><p>{e(SITE["name"])}</p><p>{e(SITE["description"])}</p><p>Informational only. Not investment advice.</p></div><nav aria-label="Links"><a href="{url("method")}">Method</a><a href="{url("reliability-log")}">Reliability log</a><a href="{url("about")}">About</a><a href="mailto:{SITE["email"]}">{SITE["email"]}</a><a href="{e(SITE["repo_url"])}">Code on GitHub</a><a href="{e(SITE["linkedin_url"])}">LinkedIn</a><a href="{e(SITE["youtube_url"])}">YouTube</a></nav></footer>
<nav class="dock" aria-label="Main sections">{dock}</nav><p class="toast" role="status" hidden></p>'''


COUNT = f'''<script data-goatcounter="https://{SITE["goatcounter"]}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>''' if SITE["goatcounter"] and not DRAFT else ""


def doc(title, inner, font, extra="", desc="", script="", here=""):
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{e(title)}</title>{extra}
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#123f7d"><meta name="description" content="{e(desc or SITE["description"])}">
{'<meta name="robots" content="noindex">' if DRAFT else ""}<style>{CSS.replace("FONT_URL", font)}</style></head><body class="p-{section(here) or here or "home"}">{inner}<script>{JS}{script}</script>{COUNT}</body></html>'''


def front(name, body, up, tags, desc):
    face = f'@font-face{{font-family:"Schibsted Grotesk";src:url({up}assets/font.woff2) format("woff2");font-weight:400 900;font-display:swap}}'
    body = body.replace("{{assets}}", up + "assets/").replace("{{root}}", "document").replace("<style>", "<style>" + face, 1)
    style, rest = body.split("</style>", 1)
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{e(name)}</title>{tags}
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#123f7d"><meta name="description" content="{e(desc)}">
{'<meta name="robots" content="noindex">' if DRAFT else ""}{style}</style></head><body>{rest}{COUNT}</body></html>'''


def main():
    papers = sorted(load_papers(), key=lambda p: p["published_date"], reverse=True)
    posts, order = load_posts()
    guides = load_guides()

    def pages(url, up=""):
        yield "", SITE["name"], SITE["description"], landing(papers, guides, posts, order, url)
        yield "today", "Today", "The newest result, the latest Indian figures and what is out next.", today(papers, guides, posts, order, url)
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
        yield "saved", "Saved", "Studies, videos and figures kept in this browser.", saved(papers, guides, posts, order, url)
        yield "method", "Method", "How papers are chosen, rebuilt and graded, and how macro posts are checked.", simple("method", url)
        yield "reliability-log", "Reliability log", "Every error we have recorded in our published studies, whether it reached readers and who found it.", reliability(papers, url)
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
        tags += f'<link rel="manifest" href="{up}site.webmanifest"><link rel="apple-touch-icon" href="{up}assets/icon-192.png">'
        if here:
            page = doc(name, shell(gaps(body), url, here, up + "assets/logo.png"), up + "assets/font.woff2", tags, desc, here=here)
        else:
            page = front(name, body, up, tags, desc)
        weight = len(gzip.compress(page.encode())) + sum((HERE / "assets" / a).stat().st_size for a in ("font.woff2", "logo.png"))
        if weight > LIMIT:
            sys.exit(f"{here or 'home'}: {weight:,} bytes for the first view, above the limit of {LIMIT:,}")
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(page, "utf-8")

    for up in ("./", "../"):
        for here, title, desc, body in pages(lambda s: up + (s + "/" if s else ""), up):
            if bool(here) == (up == "../"):
                write(out / here / "index.html", here, up, title, desc, body)
    write(out / "404.html", "404", base, "Page not found", "", f'<header class="top"><h1>Page not found</h1><p class="lead"><a href="{base}">Go to the home page</a></p></header>')
    for i in order:
        if i["id"] in NEXT:
            (out / "macro" / f'release-{i["slug"]}.ics').write_text(calendar(i), "utf-8", newline="")
    icons = [{"src": f"assets/icon-{n}.png", "sizes": f"{n}x{n}", "type": "image/png", "purpose": "any maskable"} for n in (192, 512)]
    (out / "site.webmanifest").write_text(json.dumps({"name": SITE["name"], "short_name": "Evidence Desk", "description": SITE["description"], "id": "./", "start_url": "./today/", "scope": "./", "display": "standalone", "background_color": "#ffffff", "theme_color": "#123f7d", "icons": icons}), "utf-8")
    stamp = hashlib.sha256(b"".join(f.read_bytes() for f in sorted(out.rglob("*.html")))).hexdigest()[:12]
    (out / "sw.js").write_text((HERE / "sw.js").read_text("utf-8").replace("STAMP", stamp), "utf-8")
    if DRAFT:
        url = lambda s: "#" + (s or "home")
        logo = "data:image/png;base64," + base64.b64encode((HERE / "assets" / "logo.png").read_bytes()).decode()
        inline = lambda t: re.sub(r"\{\{assets\}\}([\w.-]+)", lambda m: "data:image/" + m[1].rsplit(".")[-1] + ";base64," + base64.b64encode((HERE / "assets" / m[1]).read_bytes()).decode(), t)
        def tuck(h, b):                                     # the landing page has its own styles, so the preview keeps it in a shadow root
            if h:
                return gaps(b)
            b, script = inline(b).split("<script>")
            return f'<div class="front"><template shadowrootmode="open">{b}</template></div><script>' + script.replace("{{root}}", "document.querySelector('.front').shadowRoot")
        body = "".join(f'<div class="page" id="{h or "home"}" data-nav="{section(h) or "home"}" data-dock="{OPENS.get(section(h), section(h))}"{" hidden" if h else ""}>{tuck(h, b)}</div>' for h, _, _, b in pages(url))
        body = body.replace(" data-video=", " data-youtube=")                # the preview's viewer blocks players and downloads
        body = re.sub(r' <a href="release-[\w-]+\.ics" download>Add to calendar</a>', "", body)
        f = ROOT / "_preview" / "index.html"
        f.parent.mkdir(exist_ok=True)
        search = '<meta name="claude:search" content="Private draft of a phone-first website with replications of published economic research, Indian economic data, dataset guides and short videos. It opens on a landing page where a lamp moves over project records. Inside are five tabs: Today, Research, Data, Watch and Saved.">'
        f.write_text(doc("India Evidence Desk, full draft site", shell(body, url, "", logo), "data:font/woff2;base64," + base64.b64encode((HERE / "assets" / "font.woff2").read_bytes()).decode(), search, script=(HERE / "preview.js").read_text("utf-8")), "utf-8")
    print(f"{len(papers)} paper(s), {len(posts)} macro post(s) and {len(guides)} guide(s) built")


main()
