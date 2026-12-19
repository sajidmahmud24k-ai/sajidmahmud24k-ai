#!/usr/bin/env python3
"""v5 work-with-me card: price tiers + 4-step process."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import THEMES, bg, head, rise, esc, MONO, SANS, OUT

def build_work(t, name):
    W,H=1200,490
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">', bg(t,W,H)]
    s.append(head(t,36,46,"work with me  honest prices",num="15"))
    tiers=[
      ("CSS / Mobile Fix","$15","1-day delivery",["Before/after screenshots","Phone + tablet + desktop check","3 revisions included"],False),
      ("Landing Page","$20","3-day delivery",["Responsive sections, fast loading","Working contact form","Revisions included"],True),
      ("Portfolio Website","$15","2-day delivery",["About + projects + contact","Mobile menu that works","Revisions included"],False),
    ]
    tw,th,gap=352,246,24; x0,y0=36,76
    for k,(nm,price,delivery,feats,pop) in enumerate(tiers):
        x=x0+k*(tw+gap); b=0.4+k*0.2
        border=t["gold"] if pop else t["stroke"]; bw=2.5 if pop else 1.5
        s.append(f'''<g opacity="0">{rise(b,16,0.55)}
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -3;0 0" dur="{5+k*0.4:.1f}s" begin="{b+0.7:.2f}s" repeatCount="indefinite"/>
<rect x="{x+3}" y="{y0+7}" width="{tw}" height="{th}" rx="16" fill="#000000" opacity="0.18"/>
<rect x="{x}" y="{y0}" width="{tw}" height="{th}" rx="16" fill="{t['panel']}" stroke="{border}" stroke-width="{bw}"/>
<rect x="{x}" y="{y0}" width="{tw}" height="6" rx="3" fill="url(#goldg)"/>
<text x="{x+24}" y="{y0+46}" font-family="{SANS}" font-size="18" font-weight="700" fill="{t['text']}">{nm}</text>
<text x="{x+24}" y="{y0+102}" font-family="{MONO}" font-size="44" font-weight="700" fill="url(#goldg)">{price}</text>
<text x="{x+24+len(price)*27}" y="{y0+102}" font-family="{MONO}" font-size="14" fill="{t['muted']}"> starting</text>
<rect x="{x+24}" y="{y0+116}" width="{26+len(delivery)*7.6:.0f}" height="24" rx="12" fill="{t['chip']}" stroke="{t['stroke']}"/>
<circle cx="{x+38}" cy="{y0+128}" r="4" fill="{t['green']}"><animate attributeName="opacity" values="1;0.4;1" dur="2.6s" repeatCount="indefinite"/></circle>
<text x="{x+48}" y="{y0+132}" font-family="{MONO}" font-size="12.5" fill="{t['text']}">{delivery}</text>''')
        for j,f in enumerate(feats):
            fy=y0+166+j*32
            s.append(f'<path d="M{x+24} {fy-5} l6 6 l11 -12" fill="none" stroke="{t["green"]}" stroke-width="3" stroke-linecap="round" stroke-dasharray="26" stroke-dashoffset="26"><animate attributeName="stroke-dashoffset" values="26;0;0" keyTimes="0;0.25;1" dur="7s" begin="{b+0.9+j*0.35:.2f}s" repeatCount="indefinite"/></path><text x="{x+52}" y="{fy}" font-family="{SANS}" font-size="14.5" fill="{t["text"]}">{esc(f)}</text>')
        if pop:
            s.append(f'<g><rect x="{x+tw-118}" y="{y0+20}" width="94" height="26" rx="13" fill="{t["gold"]}"><animate attributeName="opacity" values="1;0.75;1" dur="2.4s" repeatCount="indefinite"/></rect><text x="{x+tw-71}" y="{y0+37}" text-anchor="middle" font-family="{MONO}" font-size="12" font-weight="700" fill="#1A1405">POPULAR</text></g>')
        s.append('</g></g>')
    # steps
    sy=392
    s.append(f'<line x1="120" y1="{sy}" x2="1080" y2="{sy}" stroke="{t["gold"]}" stroke-width="2.5" stroke-dasharray="4 8"><animate attributeName="stroke-dashoffset" values="0;-48" dur="2.4s" repeatCount="indefinite"/></line>')
    steps=[("1","Send a screenshot"),("2","Exact price first"),("3","I fix / build it"),("4","Before/after proof")]
    for k,(num,lab) in enumerate(steps):
        cx=120+k*320
        s.append(f'''<g opacity="0">{rise(1.1+k*0.2,10,0.5)}
<circle cx="{cx}" cy="{sy}" r="24" fill="{t['panel']}" stroke="{t['gold']}" stroke-width="2.5"/>
<circle cx="{cx}" cy="{sy}" r="24" fill="none" stroke="{t['gold']}" stroke-width="1.6"><animate attributeName="r" values="24;36" dur="2.2s" begin="{1.2+k*0.2:.2f}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.7;0" dur="2.2s" begin="{1.2+k*0.2:.2f}s" repeatCount="indefinite"/></circle>
<text x="{cx}" y="{sy+8}" text-anchor="middle" font-family="{MONO}" font-size="20" font-weight="700" fill="{t['gold']}">{num}</text>
<text x="{cx}" y="{sy+52}" text-anchor="middle" font-family="{SANS}" font-size="15.5" font-weight="600" fill="{t['text']}">{lab}</text></g>''')
    s.append(f'<g opacity="0">{rise(2.2,8,0.5)}<text x="52" y="{H-18}" font-family="{MONO}" font-size="13" fill="{t["faint"]}">no payment before you approve the price · I reply within a few hours</text></g>')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

for theme,t in THEMES.items():
    suf="" if theme=="dark" else "-light"
    build_work(t, f"work{suf}.svg")
print("work done")
