"""Check a children's edition page.  python3 -I site/check_children.py <folder with index.html and facts.csv>
Fails if a level reads too hard, a section is too long, or a number is not in facts.csv."""
import csv, re, sys
from html.parser import HTMLParser
from pathlib import Path
LIMIT = {"y": (4.0, 500), "o": (7.0, 750)}   # Flesch-Kincaid grade, words (buttons, headings and every reply included)
STEP = {"y": 90, "o": 125}                     # words in one step, or in one card that is shown alone
NAME = {"y": "Age 8 to 11", "o": "Age 12 to 15"}
HARD = "significant statistically regression coefficient estimate variable hypothesis percentage correlation proves proved".split()
VOID = {"br","img","meta","link","input","hr"}

class Text(HTMLParser):
    def __init__(s): super().__init__(); s.stack=[]; s.out={"y":[],"o":[]}; s.steps=[]
    def handle_starttag(s,t,a):
        if t in ("br","b","button","span","strong","div"): [v.append("\n" if t!="strong" else " ") for v in s.out.values()]
        if t in VOID: return
        a=dict(a); c=(a.get("class") or "").split()
        if {"data-step","data-card"} & set(a): s.steps.append({"y":[],"o":[]})
        s.stack.append((t,"data-read" in a,"y" if "y" in c else "o" if "o" in c else None,s.steps[-1] if {"data-step","data-card"} & set(a) else None))
    def handle_endtag(s,t):
        if t in ("p","li","dd","dt","button","h1","h2","div"): [v.append("\n") for v in s.out.values()]
        while s.stack and s.stack.pop()[0]!=t: pass
    def handle_data(s,d):
        if any(x[1] for x in s.stack):
            lv={x[2] for x in s.stack}-{None}
            for k in lv or {"y","o"}:
                s.out[k].append(d)
                at=[x[3] for x in s.stack if x[3]]
                if at: at[-1][k].append(d)

def syll(w):
    w=re.sub(r"[^a-z]","",w.lower())
    if not w: return 1
    n=len(re.findall(r"[aeiouy]+",w))
    if re.search(r"[^aeiouyl]e$",w) or re.search(r"[^aeiouytd]ed$",w): n-=1
    return max(n,1)

def main(folder):
    f=Path(folder); p=Text(); p.feed((f/"index.html").read_text(encoding="utf-8"))
    ok={r["number"] for r in csv.DictReader(open(f/"facts.csv",encoding="utf-8"))}; bad=0
    for k,(gmax,wmax) in LIMIT.items():
        t="".join(p.out[k])
        sents=[x for x in re.split(r"[.!?]+[\"”]?\s|\n|: ",t) if re.search("[A-Za-z]",x)]
        words=re.findall(r"[A-Za-z][A-Za-z'’-]*",t)
        g=.39*len(words)/len(sents)+11.8*sum(map(syll,words))/len(words)-15.59
        nums={n.replace(",","") for n in re.findall(r"\d[\d,]*\d|\d",t)}
        miss=sorted(nums-ok-{"2011","2012"}); hard=[h for h in HARD if re.search(rf"\b{h}\b",t,re.I)]
        long=[" ".join(x.split()) for x in sents if len(x.split())>(16 if k=="y" else 22)]
        print(f"{NAME[k]}: grade {g:.1f} (limit {gmax}), {len(words)} words (limit {wmax}), longest sentence {max(len(x.split()) for x in sents)}")
        size=[len(re.findall(r"[A-Za-z][A-Za-z'’-]*"," ".join(x[k]))) for x in p.steps]
        if size: print("  words in each step:",size)
        for label,v in (("step too long",[n for n in size if n>STEP[k]]),("numbers not in facts.csv",miss),("words to avoid",hard),("sentences too long",long)):
            if v: print("  FAIL",label+":",v); bad=1
        if g>gmax or len(words)>wmax: print("  FAIL level or length"); bad=1
    print("FAIL" if bad else "PASS"); return bad
sys.exit(main(sys.argv[1]))
