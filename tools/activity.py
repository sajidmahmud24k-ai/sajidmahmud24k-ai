#!/usr/bin/env python3
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import THEMES, bg, head, rise, esc, MONO, SANS, OUT

data=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "activity-data.json")))
cells=data["cells"]  # [x,y,lvl]
xs=sorted(set(c[0] for c in cells)); ys=sorted(set(c[1] for c in cells))
grid={}
for x,y,l in cells: grid[(xs.index(x), ys.index(y))]=l
# daily series in chronological order: week columns, day rows 0..6 (Sun..Sat)
days=[]
for wi in range(len(xs)):
    for di in range(7):
        days.append(grid.get((wi,di),0))
# last 28 days ending today (grid ends current week; trim trailing future days: keep all, last week partial)
_nums=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "numbers.json")))
series=_nums["series28"]  # last 28 days ending today
IS_COUNTS=bool(_nums.get("series_is_counts"))
print("series", series, "counts" if IS_COUNTS else "levels")

def build(t, name):
    W,H=1200,340
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">', bg(t,W,H)]
    s.append(head(t,36,46,"contribution activity  ·  last 28 days",num="09"))
    x0,yb=70,268; cw=38; maxh=170
    maxv=max(series) if series and max(series)>0 else 4
    # grid lines at quarters of the real maximum (counts when GraphQL data is in, levels until then)
    for q in range(1,5):
        gy=yb-q*(maxh/4)
        lab=round(maxv*q/4) if IS_COUNTS else q
        s.append(f'<line x1="{x0-14}" y1="{gy:.0f}" x2="{x0+28*cw}" y2="{gy:.0f}" stroke="{t["stroke"]}" stroke-width="1" opacity="0.55"/>')
        s.append(f'<text x="{x0-22}" y="{gy+4:.0f}" text-anchor="end" font-family="{MONO}" font-size="11" fill="{t["muted"]}">{lab}</text>')
    pts=[]
    for i,lv in enumerate(series):
        x=x0+i*cw; h=max(6, lv/maxv*maxh); y=yb-h
        pts.append(f"{x+12},{y:.0f}")
    area=" ".join(pts)+f" {x0+27*cw+12},{yb} {x0+12},{yb}"
    s.append(f'<defs><linearGradient id="areafill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t["gold"]}" stop-opacity="0.42"/><stop offset="1" stop-color="{t["gold"]}" stop-opacity="0.07"/></linearGradient></defs><polygon points="{area}" fill="url(#areafill)" opacity="0">{rise(1.2,0,1.0)}</polygon>')
    for i,lv in enumerate(series):
        x=x0+i*cw; h=max(6, lv/maxv*maxh); y=yb-h
        col=t["shades"][2+min(4,int(lv/maxv*5))] if lv>0 else t["bar_track"]
        b=0.35+i*0.05
        s.append(f'<rect x="{x}" y="{yb}" width="24" height="0" rx="4" fill="{col}"><animate attributeName="height" values="0;{h:.0f}" dur="0.55s" begin="{b:.2f}s" fill="freeze"/><animate attributeName="y" values="{yb};{y:.0f}" dur="0.55s" begin="{b:.2f}s" fill="freeze"/></rect>')
    s.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{t["orange"]}" stroke-width="2.5" stroke-linejoin="round" stroke-dasharray="7 5" opacity="0">{rise(1.6,0,0.8)}<animate attributeName="stroke-dashoffset" values="0;-48" dur="3.6s" begin="2.4s" repeatCount="indefinite"/></polyline>')
    for i,lv in enumerate(series):
        if lv>0:
            x=x0+i*cw; y=yb-max(6, lv/maxv*maxh)
            s.append(f'<circle cx="{x+12}" cy="{y:.0f}" r="3.5" fill="{t["orange"]}" opacity="0">{rise(1.7+i*0.04,0,0.4)}<animate attributeName="r" values="3.5;4.8;3.5" dur="3.4s" begin="{2.2+i*0.09:.2f}s" repeatCount="indefinite"/></circle>')
    s.append(f'<line x1="{x0-14}" y1="{yb+2}" x2="{x0+28*cw}" y2="{yb+2}" stroke="{t["stroke"]}" stroke-width="2"/>')
    # date labels: series ends Dec 18, 2026 (Fri). start = Nov 21
    labels=[(0, 'Nov 21'), (8, 'Nov 29'), (15, 'Dec 6'), (22, 'Dec 13'), (27, 'Dec 18')]
    for i,lab in labels:
        s.append(f'<text x="{x0+i*cw+12}" y="{yb+26}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{t["muted"]}">{lab}</text>')
    _note="contributions per day · account since Nov 29, 2026" if IS_COUNTS else "daily activity level from contribution squares · account since Nov 29, 2026"
    s.append(f'<g opacity="0">{rise(2.4,8,0.5)}<text x="52" y="{H-16}" font-family="{MONO}" font-size="13" fill="{t["faint"]}">{_note}</text></g>')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

for theme,t in THEMES.items():
    suf="" if theme=="dark" else "-light"
    build(t, f"activity{suf}.svg")
print("activity done")
