#!/usr/bin/env python3
"""Repositories card: Sajid's three featured public repos with real API data
(tools/repos.json, refreshed daily by fetch_numbers.py)."""
import json, os, sys
from datetime import date
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import THEMES, bg, head, rise, esc, MONO, SANS, OUT

LANG_COL={"HTML":"#E34F26","CSS":"#1572B6","JavaScript":"#E8C51C","Python":"#3572A5"}

def rel(iso):
    try:
        d=date.fromisoformat(iso); n=(date.today()-d).days
        if n<=0: return "updated today"
        if n==1: return "updated yesterday"
        if n<30: return f"updated {n} days ago"
        return "updated "+d.strftime("%b %d, %Y")
    except Exception:
        return ""

def wrap(text, n=44):
    words=text.split(); lines=[]; cur=""
    for w in words:
        if len(cur)+len(w)+1>n and cur: lines.append(cur); cur=w
        else: cur=(cur+" "+w).strip()
    if cur: lines.append(cur)
    return lines[:3]

def build_repos(t, name):
    W,H=1200,330
    repos=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "repos.json")))
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">', bg(t,W,H)]
    s.append(head(t,36,46,"repositories — code you can read",num="13"))
    tw,th,gap=368,196,16; x0,y0=36,72
    for k,rp in enumerate(repos[:3]):
        x=x0+k*(tw+gap); y=y0; b=0.35+k*0.18
        col=LANG_COL.get(rp["language"],"#F5C542")
        desc="".join(f'<text x="{x+22}" y="{y+92+i*21}" font-family="{SANS}" font-size="13.5" fill="{t["muted"]}">{esc(ln)}</text>' for i,ln in enumerate(wrap(rp["description"])))
        meta=[]
        if rp.get("stars"): meta.append(f'★ {rp["stars"]}')
        if rp.get("forks"): meta.append(f'⑂ {rp["forks"]}')
        meta_txt="   ".join(meta)
        s.append(f'''<g opacity="0">{rise(b,14,0.55)}
<rect x="{x+3}" y="{y+6}" width="{tw}" height="{th}" rx="14" fill="#000000" opacity="0.18"/>
<rect x="{x}" y="{y}" width="{tw}" height="{th}" rx="14" fill="{t['panel']}" stroke="{t['stroke']}"/>
<rect x="{x+1.5}" y="{y+1.5}" width="{tw-3}" height="{th-3}" rx="13" fill="none" stroke="{t['gold']}" stroke-width="1.8" stroke-dasharray="110 940" opacity="0.55"><animate attributeName="stroke-dashoffset" values="0;-1050" dur="7s" begin="{b+1:.1f}s" repeatCount="indefinite"/></rect>
<path d="M{x+22} {y+30} v-6 a3 3 0 0 1 3-3 h8 l4 5 h16 a3 3 0 0 1 3 3 v2 a3 3 0 0 1-3 3 h-28 a3 3 0 0 1-3-3 z" fill="none" stroke="{t['gold']}" stroke-width="2"/>
<text x="{x+66}" y="{y+36}" font-family="{MONO}" font-size="16.5" font-weight="700" fill="{t['gold']}">{esc(rp["name"])}</text>
<rect x="{x+tw-86}" y="{y+18}" width="64" height="22" rx="11" fill="none" stroke="{t['stroke']}"/>
<text x="{x+tw-54}" y="{y+33}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{t['muted']}">Public</text>
<line x1="{x+22}" y1="{y+54}" x2="{x+tw-22}" y2="{y+54}" stroke="{t['stroke']}"/>
{desc}
<circle cx="{x+29}" cy="{y+th-26}" r="6" fill="{col}"><animate attributeName="opacity" values="1;0.5;1" dur="2.8s" begin="{b+0.8:.1f}s" repeatCount="indefinite"/></circle>
<text x="{x+42}" y="{y+th-21}" font-family="{MONO}" font-size="13" fill="{t['text']}">{esc(rp["language"])}</text>
<text x="{x+tw-22}" y="{y+th-21}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{t['faint']}">{esc(rel(rp.get("pushed","")))}</text>
{f'<text x="{x+150}" y="{y+th-21}" font-family="{MONO}" font-size="12.5" fill="{t["muted"]}">{esc(meta_txt)}</text>' if meta_txt else ''}
</g>''')
    s.append(f'<g opacity="0">{rise(1.4,8,0.5)}<text x="52" y="{H-18}" font-family="{MONO}" font-size="12.5" fill="{t["faint"]}">every repository is public — open the code, check the commits, run the demos</text></g>')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

for theme,t in THEMES.items():
    suf="" if theme=="dark" else "-light"
    build_repos(t, f"repos{suf}.svg")
print("repos done")
