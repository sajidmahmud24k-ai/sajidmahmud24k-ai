#!/usr/bin/env python3
"""v7 availability / CTA card."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import THEMES, bg, rise, MONO, SANS, OUT
import json
NUMS=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'numbers.json')))

def build_cta(t, name):
    W,H=1200,216
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">', bg(t,W,H)]
    s.append(f'''<g opacity="0">{rise(0.25,12,0.55)}
<circle cx="64" cy="66" r="9" fill="none" stroke="{t['green']}" stroke-width="2"><animate attributeName="r" values="9;20" dur="2.6s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.8;0" dur="2.6s" repeatCount="indefinite"/></circle>
<circle cx="64" cy="66" r="8" fill="{t['green']}"><animate attributeName="opacity" values="1;0.55;1" dur="2.6s" repeatCount="indefinite"/></circle>
<text x="92" y="75" font-family="{SANS}" font-size="27" font-weight="800" letter-spacing="0.5" fill="url(#goldg)">Available for new projects</text>
<text x="92" y="108" font-family="{SANS}" font-size="16.5" fill="{t['muted']}">Send me a screenshot of the problem — I reply with the exact price first.</text>
<text x="92" y="140" font-family="{MONO}" font-size="13.5" fill="{t['faint']}">Replies within a few hours · Dhaka, Bangladesh (GMT+6)</text>
<text x="92" y="170" font-family="{MONO}" font-size="13.5" fill="{t['faint']}">{NUMS['demos']} live demos · {NUMS['gigs']} Fiverr gigs · {NUMS['platforms']} platforms</text></g>''')
    bx,by,bw,bh=812,58,330,62
    s.append(f'''<g opacity="0">{rise(0.5,12,0.55)}
<defs><clipPath id="btnclip"><rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="31"/></clipPath></defs>
<rect x="{bx+3}" y="{by+6}" width="{bw}" height="{bh}" rx="31" fill="#000000" opacity="0.20"/>
<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="31" fill="url(#goldg)"/>
<g clip-path="url(#btnclip)"><rect x="{bx-120}" y="{by}" width="90" height="{bh}" fill="#FFFFFF" opacity="0.22" transform="skewX(-16)"><animate attributeName="x" values="{bx-120};{bx+bw+40}" dur="5.5s" begin="1.6s" repeatCount="indefinite"/></rect></g>
<text x="{bx+bw/2}" y="{by+40}" text-anchor="middle" font-family="{SANS}" font-size="19" font-weight="700" fill="#1A1405">Message me on Fiverr</text>
<text x="{bx+bw/2}" y="{by+96}" text-anchor="middle" font-family="{MONO}" font-size="13.5" fill="{t['muted']}">sajidmahmud24k@gmail.com</text></g>''')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

for theme,t in THEMES.items():
    suf="" if theme=="dark" else "-light"
    build_cta(t, f"cta{suf}.svg")
print("cta done")
