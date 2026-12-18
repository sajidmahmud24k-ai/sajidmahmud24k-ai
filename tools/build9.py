#!/usr/bin/env python3
"""Live-coding card: code types itself in an editor while a live preview builds beside it.
26s loop: HTML typed -> preview hero appears -> CSS typed -> button styles -> responsive
media query -> preview shrinks to phone width -> done -> reset."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import THEMES, bg, head, rise, esc, MONO, SANS, OUT

DUR=26.0
# (segments [(text,color_key)], indent)  color keys resolved per theme below
LINES=[
 ([("<!DOCTYPE html>","tag")],0),
 ([("<section ","tag"),("class","attr"),("=","txt"),('"hero"',"str"),(">","tag")],0),
 ([("<h1>","tag"),("Your business, online.","txt"),("</h1>","tag")],1),
 ([("<p>","tag"),("Fast, responsive landing page.","txt"),("</p>","tag")],1),
 ([("<a ","tag"),("class","attr"),("=","txt"),('"btn"',"str"),(" href=","attr"),('"#order"',"str"),(">","tag"),("Order now","txt"),("</a>","tag")],1),
 ([("</section>","tag")],0),
 ([("<style>","tag")],0),
 ([(".hero ","sel"),("{ padding: 80px 20px; }","css")],0),
 ([(".btn ","sel"),("{ background: #F5C542; }","css")],0),
 ([("@media ","kw"),("(max-width: 600px) {","css")],0),
 ([(".hero ","sel"),("{ padding: 40px 16px; }","css")],1),
 ([("}","css"),("  /* works on every phone ✓ */","com")],0),
]

def build_livecode(t, name):
    W,H=1200,560
    dark = t["text"]=="#E9EFF8"
    C={"tag":"#FF8A3D" if dark else "#B44E08","attr":"#22D3EE" if dark else "#0E7490",
       "str":"#F5D67B" if dark else "#8F6508","txt":t["text"],"sel":"#3FB950" if dark else "#137333",
       "css":t["text"],"kw":"#C792EA" if dark else "#7C3AED","com":t["faint"]}
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">', bg(t,W,H)]
    s.append(head(t,36,46,"live coding — watch it build itself",num="04"))
    ex,ey,ew,eh=36,72,724,392
    s.append(f'''<g opacity="0">{rise(0.3,12,0.55)}
<rect x="{ex+3}" y="{ey+7}" width="{ew}" height="{eh}" rx="14" fill="#000000" opacity="0.18"/>
<rect x="{ex}" y="{ey}" width="{ew}" height="{eh}" rx="14" fill="{t['panel']}" stroke="{t['stroke']}"/>
<rect x="{ex}" y="{ey}" width="{ew}" height="38" rx="14" fill="{t['panel2']}"/>
<circle cx="{ex+22}" cy="{ey+19}" r="5.5" fill="#FF5F57"/><circle cx="{ex+42}" cy="{ey+19}" r="5.5" fill="#FEBC2E"/><circle cx="{ex+62}" cy="{ey+19}" r="5.5" fill="#28C840"/>
<text x="{ex+82}" y="{ey+24}" font-family="{MONO}" font-size="13" fill="{t['muted']}">index.html — Sajid is coding</text>
<circle cx="{ex+ew-118}" cy="{ey+19}" r="4.5" fill="{t['green']}"><animate attributeName="opacity" values="1;0.3;1" dur="1.6s" repeatCount="indefinite"/></circle>
<text x="{ex+ew-106}" y="{ey+24}" font-family="{MONO}" font-size="12.5" font-weight="700" fill="{t['green']}">LIVE</text>''')
    # code lines with typing clips
    lx=ex+58; ly0=ey+72; lh=26
    n=len(LINES)
    for k,(segs,ind) in enumerate(LINES):
        y=ly0+k*lh
        plain="".join(x for x,_ in segs)
        wdt=(len(plain)+ind*2)*9.0+8
        a=(0.6+k*1.35)/DUR; b=(0.6+k*1.35+1.05)/DUR
        tspans="".join(f'<tspan fill="{C[c]}">{esc(x)}</tspan>' for x,c in segs)
        s.append(f'''<text x="{ex+18}" y="{y}" font-family="{MONO}" font-size="12" fill="{t['faint']}">{k+1}</text>
<defs><clipPath id="lc{k}"><rect x="{lx}" y="{y-16}" width="0" height="21"><animate attributeName="width" values="0;0;{wdt:.0f};{wdt:.0f};0;0" keyTimes="0;{a:.3f};{b:.3f};0.93;0.965;1" dur="{DUR:.0f}s" repeatCount="indefinite"/></rect></clipPath></defs>
<g clip-path="url(#lc{k})"><text x="{lx+ind*18}" y="{y}" font-family="{MONO}" font-size="15" xml:space="preserve">{tspans}</text></g>''')
    # cursor stepping down the lines
    ys=";".join(str(ly0+k*lh-14) for k in range(n))+f";{ly0+(n-1)*lh-14};{ly0-14};{ly0-14}"
    kts=";".join(f"{(0.6+k*1.35)/DUR:.3f}" for k in range(n))+f";0.93;0.965;1"
    xs=";".join(str(lx+ (len("".join(x for x,_ in LINES[k][0]))+LINES[k][1]*2)*9+4) for k in range(n))
    s.append(f'<rect x="{lx+4}" y="{ly0-14}" width="8" height="17" fill="{t["gold"]}"><animate attributeName="y" values="{ys}" keyTimes="{kts}" dur="{DUR:.0f}s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0;1" dur="0.85s" repeatCount="indefinite"/></rect>')
    s.append('</g>')
    # live preview panel
    px,py,pw,ph=784,72,380,392
    s.append(f'''<g opacity="0">{rise(0.5,12,0.55)}
<rect x="{px+3}" y="{py+7}" width="{pw}" height="{ph}" rx="14" fill="#000000" opacity="0.18"/>
<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="14" fill="{t['panel']}" stroke="{t['stroke']}"/>
<rect x="{px}" y="{py}" width="{pw}" height="38" rx="14" fill="{t['panel2']}"/>
<text x="{px+18}" y="{py+24}" font-family="{MONO}" font-size="12.5" letter-spacing="1.5" fill="{t['gold']}">LIVE PREVIEW</text>
<text x="{px+pw-18}" y="{py+24}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{t['muted']}">your-site.com</text>''')
    # preview viewport: desktop wide, shrinks to phone at media-query moment (t≈13.5s)
    vx,vy=px+24,py+58
    s.append(f'''<rect x="{vx}" y="{vy}" width="332" height="238" rx="10" fill="{t['panel2']}" stroke="{t['stroke']}">
<animate attributeName="width" values="332;332;196;196;332;332" keyTimes="0;0.52;0.60;0.93;0.965;1" dur="{DUR:.0f}s" repeatCount="indefinite"/>
<animate attributeName="x" values="{vx};{vx};{vx+68};{vx+68};{vx};{vx}" keyTimes="0;0.52;0.60;0.93;0.965;1" dur="{DUR:.0f}s" repeatCount="indefinite"/></rect>
<g><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.16;0.22;0.93;0.965;1" dur="{DUR:.0f}s" repeatCount="indefinite"/>
<text x="{px+pw/2}" y="{vy+64}" text-anchor="middle" font-family="{SANS}" font-size="21" font-weight="800" fill="{t['text']}">Your business,</text>
<text x="{px+pw/2}" y="{vy+92}" text-anchor="middle" font-family="{SANS}" font-size="21" font-weight="800" fill="url(#goldg)">online.</text></g>
<g><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.26;0.32;0.93;0.965;1" dur="{DUR:.0f}s" repeatCount="indefinite"/>
<text x="{px+pw/2}" y="{vy+122}" text-anchor="middle" font-family="{SANS}" font-size="12" fill="{t['muted']}">Fast &amp; responsive.</text></g>
<g><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.36;0.42;0.93;0.965;1" dur="{DUR:.0f}s" repeatCount="indefinite"/>
<rect x="{px+pw/2-62}" y="{vy+140}" width="124" height="36" rx="18" fill="{t['bar_track']}"/>
<text x="{px+pw/2}" y="{vy+163}" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="700" fill="{t['muted']}">Order now</text></g>
<g><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.47;0.53;0.93;0.965;1" dur="{DUR:.0f}s" repeatCount="indefinite"/>
<rect x="{px+pw/2-62}" y="{vy+140}" width="124" height="36" rx="18" fill="url(#goldg)"/>
<text x="{px+pw/2}" y="{vy+163}" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="700" fill="#1A1405">Order now</text></g>
<g><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.60;0.66;0.93;0.965;1" dur="{DUR:.0f}s" repeatCount="indefinite"/>
<rect x="{px+pw/2-86}" y="{vy+196}" width="172" height="26" rx="13" fill="{t['green']}" opacity="0.16"/>
<text x="{px+pw/2}" y="{vy+214}" text-anchor="middle" font-family="{MONO}" font-size="12.5" font-weight="700" fill="{t['green']}">✓ fits every phone</text></g>''')
    # progress + status
    s.append(f'''<rect x="{px+24}" y="{py+316}" width="332" height="10" rx="5" fill="{t['bar_track']}"/>
<rect x="{px+24}" y="{py+316}" width="0" height="10" rx="5" fill="url(#goldg)"><animate attributeName="width" values="0;120;210;300;332;332;0;0" keyTimes="0;0.30;0.47;0.60;0.70;0.93;0.965;1" dur="{DUR:.0f}s" repeatCount="indefinite"/></rect>''')
    statuses=[("typing HTML…",0.02,0.30),("styling with CSS…",0.32,0.47),("making it responsive…",0.49,0.60),("done — live on your phone ✓",0.62,0.93)]
    for txt,a,b in statuses:
        s.append(f'<text x="{px+24}" y="{py+356}" font-family="{MONO}" font-size="14" fill="{t["muted"]}" opacity="0"><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;{a:.2f};{a+0.015:.3f};{b:.2f};{min(b+0.015,0.99):.3f};1" dur="{DUR:.0f}s" repeatCount="indefinite"/>{esc(txt)}</text>')
    s.append(f'<text x="{px+24}" y="{py+380}" font-family="{MONO}" font-size="12.5" fill="{t["faint"]}">HTML · CSS · JavaScript — coded by hand</text></g>')
    s.append(f'<g opacity="0">{rise(1.2,8,0.5)}<text x="52" y="{H-20}" font-family="{MONO}" font-size="13" fill="{t["faint"]}">this is how I build your page — clean code, checked on every phone size</text></g>')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

for theme,t in THEMES.items():
    suf="" if theme=="dark" else "-light"
    build_livecode(t, f"livecode{suf}.svg")
print("livecode done")
