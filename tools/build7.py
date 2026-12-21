#!/usr/bin/env python3
"""v10 new cards: ABOUT.ME paragraph, language donut + code-share bars + learning bar,
CERTIFIED (real Grameenphone Academy certificate), year heatmap from activity-data.json."""
import json, math, os, sys
from datetime import date, timedelta
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import THEMES, bg, head, rise, fade, esc, MONO, SANS, OUT

TOOLS = os.path.dirname(os.path.abspath(__file__))
NUMS = json.load(open(os.path.join(TOOLS, "numbers.json")))
# fetch_numbers.py keeps this line patched with fresh language shares
DONUT=[("HTML","#E34F26",58),("JavaScript","#E8C51C",28),("CSS","#1572B6",12),("Python","#3572A5",2)]

def build_aboutme(t, name):
    W,H=1200,332
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">', bg(t,W,H)]
    s.append(head(t,36,46,"about.me",num="02"))
    lines=[
      "I am Sajid Mahmud, a front-end web designer in Dhaka, Bangladesh.",
      "I build responsive landing pages and portfolio pages with HTML, CSS and JavaScript,",
      "and I fix broken mobile layouts and CSS bugs — checked on phone, tablet and desktop.",
      "I am learning JavaScript from a 46-chapter Bengali book, and I practise in the open:",
      "144 live practice demos, every one of them open on your phone.",
    ]
    s.append(f'<rect x="44" y="82" width="1112" height="30" rx="8" fill="{t["gold"]}" opacity="0.05"><animate attributeName="y" values="82;226;82" dur="11s" begin="2s" repeatCount="indefinite"/></rect>')
    for k,ln in enumerate(lines):
        s.append(f'<g opacity="0">{rise(0.4+k*0.22,10,0.55)}<text x="56" y="{104+k*36}" font-family="{SANS}" font-size="19" fill="{t["text"]}">{esc(ln)}</text></g>')
    s.append(f'<rect x="56" y="112" width="0" height="2.5" rx="1.25" fill="url(#goldg)"><animate attributeName="width" values="0;560" dur="1.4s" begin="1.2s" fill="freeze"/></rect>')
    facts=[("Dhaka · GMT+6",56),("HTML · CSS · JavaScript",268),("144 live demos",540),("Replies in a few hours",742)]
    for k,(txt,x) in enumerate(facts):
        w=30+len(txt)*8.8
        s.append(f'<g opacity="0">{rise(1.6+k*0.18,8,0.5)}<rect x="{x}" y="276" width="{w:.0f}" height="32" rx="16" fill="{t["chip"]}" stroke="{t["stroke"]}"/><circle cx="{x+17}" cy="292" r="4" fill="{t["gold"]}"><animate attributeName="opacity" values="1;0.35;1" dur="2.4s" begin="{k*0.3:.1f}s" repeatCount="indefinite"/></circle><text x="{x+29}" y="297" font-family="{MONO}" font-size="13.5" fill="{t["text"]}">{esc(txt)}</text></g>')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

def build_donut(t, name):
    W,H=1200,452
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">', bg(t,W,H)]
    s.append(head(t,36,46,"languages  donut + code share",num="06"))
    # donut (stroke-dasharray arcs, animated draw-in)
    cx,cy,r=240,238,118
    C=2*math.pi*r
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{t["bar_track"]}" stroke-width="34"/>')
    acc=0.0
    # arcs draw in, then the whole ring keeps a slow continuous rotation (always animated)
    s.append(f'<g><animateTransform attributeName="transform" type="rotate" values="-7 {cx} {cy};7 {cx} {cy};-7 {cx} {cy}" dur="14s" begin="2.6s" repeatCount="indefinite"/>')
    for k,(nm,col,pct) in enumerate(DONUT):
        frac=pct/100.0
        dash=frac*C
        off=-acc*C
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="34" stroke-dasharray="0 {C:.1f}" stroke-dashoffset="{off:.1f}" transform="rotate(-90 {cx} {cy})"><animate attributeName="stroke-dasharray" values="0 {C:.1f};{dash:.1f} {C-dash:.1f}" dur="1.1s" begin="{0.5+k*0.35:.2f}s" fill="freeze"/></circle>')
        acc+=frac
    s.append('</g>')
    # a gold dot travels the ring so the motion reads even at a glance
    s.append(f'<g><animateTransform attributeName="transform" type="rotate" values="0 {cx} {cy};360 {cx} {cy}" dur="12s" begin="2.6s" repeatCount="indefinite"/><circle cx="{cx}" cy="{cy-r}" r="6" fill="{t["gold2"]}" stroke="{t["bg2"]}" stroke-width="2"/></g>')
    s.append(f'''<g opacity="0">{rise(1.8,8,0.5)}
<text x="{cx}" y="{cy-6}" text-anchor="middle" font-family="{MONO}" font-size="30" font-weight="700" fill="url(#goldg)">{DONUT[0][2]}%</text>
<text x="{cx}" y="{cy+22}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{t['muted']}">{DONUT[0][0]} — most of my code</text></g>''')
    for k,(nm,col,pct) in enumerate(DONUT):
        y=140+k*32
        s.append(f'<g opacity="0">{rise(1.2+k*0.2,8,0.5)}<rect x="420" y="{y-12}" width="13" height="13" rx="3" fill="{col}"/><text x="442" y="{y}" font-family="{MONO}" font-size="15.5" fill="{t["text"]}">{nm}</text><text x="560" y="{y}" font-family="{MONO}" font-size="15.5" fill="{t["muted"]}">{pct}%</text></g>')
    # right: code-share bars (honest label: share of code, not a skill score) + learning bar
    rx=660
    s.append(f'<g opacity="0">{rise(0.6,8,0.5)}<text x="{rx}" y="104" font-family="{MONO}" font-size="15" font-weight="700" fill="{t["gold"]}">code share in my repos</text></g>')
    for k,(nm,col,pct) in enumerate(DONUT):
        y=126+k*52
        bw=420*pct/100.0
        s.append(f'''<g opacity="0">{rise(0.8+k*0.2,8,0.5)}
<text x="{rx}" y="{y+4}" font-family="{MONO}" font-size="14.5" fill="{t['text']}">{nm}</text>
<text x="{rx+420}" y="{y+4}" text-anchor="end" font-family="{MONO}" font-size="14.5" fill="{t['muted']}">{pct}%</text>
<rect x="{rx}" y="{y+12}" width="420" height="13" rx="6.5" fill="{t['bar_track']}"/>
<rect x="{rx}" y="{y+12}" width="0" height="13" rx="6.5" fill="{col}"><animate attributeName="width" values="0;{bw:.0f}" dur="1.2s" begin="{1.0+k*0.25:.2f}s" fill="freeze"/></rect></g>''')
    s.append(f'<g opacity="0">{rise(2.0,8,0.5)}<text x="{rx}" y="332" font-family="{MONO}" font-size="12.5" fill="{t["faint"]}">share of code written — not a skill score</text></g>')
    # currently learning: no invented chapter count, animated shimmer = in progress
    ly=356
    s.append(f'''<defs><clipPath id="learnclip"><rect x="{rx}" y="{ly+14}" width="420" height="15" rx="7.5"/></clipPath>
<linearGradient id="learnshine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.35"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient></defs>
<g opacity="0">{rise(2.2,8,0.5)}
<text x="{rx}" y="{ly+4}" font-family="{MONO}" font-size="14.5" fill="{t['text']}">currently learning: JavaScript</text>
<text x="{rx+420}" y="{ly+4}" text-anchor="end" font-family="{MONO}" font-size="12.5" fill="{t['gold']}">in progress</text>
<rect x="{rx}" y="{ly+14}" width="420" height="15" rx="7.5" fill="{t['bar_track']}"/>
<rect x="{rx}" y="{ly+14}" width="420" height="15" rx="7.5" fill="url(#goldg)" opacity="0.55"/>
<g clip-path="url(#learnclip)"><rect x="{rx-120}" y="{ly+14}" width="110" height="15" fill="url(#learnshine)"><animate attributeName="x" values="{rx-120};{rx+420}" dur="3.2s" repeatCount="indefinite"/></rect></g>
<text x="{rx}" y="{ly+52}" font-family="{MONO}" font-size="12.5" fill="{t['muted']}">46-chapter Bengali JavaScript book · chapter by chapter</text></g>''')
    s.append(f'<g opacity="0">{rise(2.6,8,0.5)}<text x="52" y="{H-20}" font-family="{MONO}" font-size="12.5" fill="{t["faint"]}">language shares update automatically from my public repos</text></g>')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

def build_certified(t, name):
    W,H=1200,350
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">', bg(t,W,H)]
    s.append(head(t,36,46,"certified",num="07"))
    # certificate panel
    px,py,pw,ph=120,74,760,226
    s.append(f'''<g opacity="0">{rise(0.4,14,0.6)}
<rect x="{px+4}" y="{py+8}" width="{pw}" height="{ph}" rx="14" fill="#000000" opacity="0.18"/>
<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="14" fill="{t['panel']}" stroke="url(#goldg)" stroke-width="2"/>
<rect x="{px+12}" y="{py+12}" width="{pw-24}" height="{ph-24}" rx="9" fill="none" stroke="{t['stroke']}" stroke-width="1.2"/>
<text x="{px+pw/2}" y="{py+48}" text-anchor="middle" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{t['muted']}">GRAMEENPHONE ACADEMY</text>
<text x="{px+pw/2}" y="{py+82}" text-anchor="middle" font-family="{SANS}" font-size="25" font-weight="800" fill="url(#goldg)">Certificate of Excellence</text>
<text x="{px+pw/2}" y="{py+112}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{t['muted']}">awarded to</text>
<text x="{px+pw/2}" y="{py+142}" text-anchor="middle" font-family="{SANS}" font-size="22" font-weight="700" fill="{t['text']}">Sajid Mohammed</text>
<text x="{px+pw/2}" y="{py+172}" text-anchor="middle" font-family="{SANS}" font-size="16.5" fill="{t['text']}">Digital Drawing with Photoshop</text>
<text x="{px+pw/2}" y="{py+204}" text-anchor="middle" font-family="{MONO}" font-size="12.5" fill="{t['faint']}">6 June 2026 · name as printed on the certificate</text>
<defs><clipPath id="certclip"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="14"/></clipPath></defs>
<g clip-path="url(#certclip)"><rect x="{px-160}" y="{py}" width="120" height="{ph}" fill="#FFFFFF" opacity="0.06" transform="skewX(-14)"><animate attributeName="x" values="{px-160};{px+pw+40}" dur="7s" begin="2s" repeatCount="indefinite"/></rect></g></g>''')
    # gold seal with ribbon
    sx,sy=px+pw+110,py+95
    s.append(f'''<g opacity="0">{rise(0.9,12,0.6)}
<path d="M{sx-14} {sy+34} l-10 44 l18 -12 l12 16 l6 -46 z" fill="{t['orange']}"/>
<path d="M{sx+14} {sy+34} l10 44 l-18 -12 l-12 16 l-6 -46 z" fill="{t['gold']}"/>
<circle cx="{sx}" cy="{sy}" r="46" fill="url(#goldg)"/>
<circle cx="{sx}" cy="{sy}" r="46" fill="none" stroke="{t['gold']}" stroke-width="2" stroke-dasharray="5 7"><animate attributeName="stroke-dashoffset" values="0;-96" dur="8s" repeatCount="indefinite"/></circle>
<circle cx="{sx}" cy="{sy}" r="34" fill="none" stroke="#1A1405" stroke-width="1.6" opacity="0.35"/>
<path d="M{sx} {sy-20} l6 12.4 13.6 2 -9.8 9.6 2.3 13.5 -12.1 -6.4 -12.1 6.4 2.3 -13.5 -9.8 -9.6 13.6 -2 z" fill="#1A1405"/>
<text x="{sx}" y="{sy+108}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{t['muted']}">verified certificate</text></g>''')
    s.append(f'<g opacity="0">{rise(1.6,8,0.5)}<text x="52" y="{H-20}" font-family="{MONO}" font-size="12.5" fill="{t["faint"]}">Grameenphone Academy · Photoshop design basics · June 2026</text></g>')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

def build_heatmap(t, name):
    W,H=1200,330
    data=json.load(open(os.path.join(TOOLS, "activity-data.json")))
    cells=data["cells"]
    xs=sorted(set(c[0] for c in cells)); ys=sorted(set(c[1] for c in cells))
    grid={}
    for x,y,l in cells: grid[(xs.index(x), ys.index(y))]=l
    weeks=len(xs)
    # start date: fetch_numbers.py writes "start" (first Sunday); older data anchors to numbers.updated
    if "start" in data:
        start=date.fromisoformat(data["start"])
    else:
        end=date.fromisoformat(NUMS.get("updated","2026-12-18"))
        start=end - timedelta(days=(weeks-1)*7 + (end.weekday()+1)%7)
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">', bg(t,W,H)]
    s.append(head(t,36,46,"year heatmap  ·  last 12 months",num="09"))
    gx,gy,cs=86,110,19.6
    # month labels at the week where each month starts
    seen=set()
    for wi in range(weeks):
        d=start+timedelta(days=wi*7)
        key=(d.year,d.month)
        if key not in seen:
            seen.add(key)
            s.append(f'<text x="{gx+wi*cs:.0f}" y="{gy-14}" font-family="{MONO}" font-size="12" fill="{t["muted"]}">{d.strftime("%b")}</text>')
    for wi in range(weeks):
        for di in range(7):
            lv=grid.get((wi,di),0)
            b=0.3+wi*0.02+di*0.015
            shim=f'<animate attributeName="opacity" values="1;0.5;1" dur="3.6s" begin="{b+2+(wi+di)*0.09:.2f}s" repeatCount="indefinite"/>' if lv>0 else ""
            s.append(f'<rect x="{gx+wi*cs:.1f}" y="{gy+di*cs:.1f}" width="16" height="16" rx="3.5" fill="{t["shades"][lv]}" opacity="0"><animate attributeName="opacity" values="0;1" dur="0.3s" begin="{b:.2f}s" fill="freeze"/>{shim}</rect>')
    # a soft light column sweeps the year grid so the card always moves
    gw=weeks*cs
    s.append(f'<defs><clipPath id="hmclip"><rect x="{gx}" y="{gy}" width="{gw:.0f}" height="{7*cs:.0f}"/></clipPath><linearGradient id="hmshine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t["gold"]}" stop-opacity="0"/><stop offset="0.5" stop-color="{t["gold"]}" stop-opacity="0.34"/><stop offset="1" stop-color="{t["gold"]}" stop-opacity="0"/></linearGradient></defs><g clip-path="url(#hmclip)"><rect x="{gx-140}" y="{gy}" width="130" height="{7*cs:.0f}" fill="url(#hmshine)"><animate attributeName="x" values="{gx-140};{gx+gw:.0f}" dur="9s" begin="2.4s" repeatCount="indefinite"/></rect></g>')
    for di,lab in [(0,"Sun"),(3,"Wed"),(6,"Sat")]:
        s.append(f'<text x="{gx-10}" y="{gy+di*cs+13:.0f}" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{t["muted"]}">{lab}</text>')
    ly=gy+7*cs+30
    s.append(f'<text x="{gx}" y="{ly}" font-family="{MONO}" font-size="12.5" fill="{t["muted"]}">less</text>')
    for q in range(5):
        s.append(f'<rect x="{gx+44+q*20}" y="{ly-12}" width="15" height="15" rx="3.5" fill="{t["shades"][q]}"/>')
    s.append(f'<text x="{gx+150}" y="{ly}" font-family="{MONO}" font-size="12.5" fill="{t["muted"]}">more</text>')
    s.append(f'<g opacity="0">{rise(2.0,8,0.5)}<text x="{gx+220}" y="{ly}" font-family="{MONO}" font-size="12.5" fill="{t["faint"]}">{weeks} weeks of contribution squares · {start.strftime("%b %Y")} – {(start+timedelta(days=(weeks-1)*7+6)).strftime("%b %Y")} · account since Nov 29, 2026</text></g>')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

for theme,t in THEMES.items():
    suf="" if theme=="dark" else "-light"
    build_aboutme(t, f"aboutme{suf}.svg")
    build_donut(t, f"donut{suf}.svg")
    build_certified(t, f"certified{suf}.svg")
    build_heatmap(t, f"heatmap{suf}.svg")
print("v10 cards done")
