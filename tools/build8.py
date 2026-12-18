#!/usr/bin/env python3
"""Animated hire-me badges: navy pill, traveling gold border light, pulsing brand chip,
sliding arrow, periodic shimmer. Dark + light variants."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import THEMES, esc, MONO, SANS, OUT

BADGES=[
 ("fiverr","FIVERR","HIRE ME","#1dbf73","F"),
 ("upwork","UPWORK","HIRE ME","#14a800","U"),
 ("freelancer","FREELANCER","HIRE ME","#29b2fe","Fr"),
 ("linkedin","LINKEDIN","CONNECT","#0a66c2","in"),
 ("contra","CONTRA","HIRE ME","#F5C542","C"),
 ("peopleperhour","PEOPLEPERHOUR","HIRE ME","#f77d0a","P"),
 ("demos","LIVE DEMOS","142","#F5C542","▶"),
]

def badge(t, name, label, value, col, glyph, phase):
    W,H=380,68
    dark = t["text"]=="#E9EFF8"
    pill = "#0F1B33" if dark else "#FFF7E0"
    txt = "#E9EFF8" if dark else "#1E2A3A"
    gold = t["gold"]
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    s.append(f'''<defs><clipPath id="bclip"><rect width="{W}" height="{H}" rx="16"/></clipPath>
<linearGradient id="bshine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.16"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient></defs>
<g clip-path="url(#bclip)">
<rect width="{W}" height="{H}" rx="16" fill="{pill}"/>
<rect x="-120" y="0" width="100" height="{H}" fill="url(#bshine)" transform="skewX(-14)"><animate attributeName="x" values="-120;{W+60}" dur="7s" begin="{phase:.1f}s" repeatCount="indefinite"/></rect>
</g>
<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="15" fill="none" stroke="{gold}" stroke-width="2" stroke-dasharray="120 760" opacity="0.75"><animate attributeName="stroke-dashoffset" values="0;-880" dur="6s" begin="{phase:.1f}s" repeatCount="indefinite"/></rect>
<g transform="translate(38,34)"><circle r="17" fill="{col}" opacity="0.25"><animate attributeName="r" values="17;23;17" dur="2.6s" begin="{phase:.1f}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.25;0;0.25" dur="2.6s" begin="{phase:.1f}s" repeatCount="indefinite"/></circle>
<rect x="-16" y="-16" width="32" height="32" rx="9" fill="{col}"/><text y="6" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="700" fill="#FFFFFF">{esc(glyph)}</text><circle cx="14" cy="-14" r="4.5" fill="#3FB950" stroke="{pill}" stroke-width="1.6"><animate attributeName="opacity" values="1;0.45;1" dur="2.2s" begin="{phase:.1f}s" repeatCount="indefinite"/></circle></g>
<text x="68" y="41" font-family="{SANS}" font-size="17" font-weight="700" letter-spacing="1.5" fill="{txt}">{esc(label)}</text>
<rect x="{W-118}" y="14" width="104" height="40" rx="20" fill="{gold}"/>
<text x="{W-72}" y="40" text-anchor="middle" font-family="{MONO}" font-size="14.5" font-weight="700" fill="#1A1405">{esc(value)}</text>
<text x="{W-34}" y="40" text-anchor="middle" font-family="{MONO}" font-size="15" font-weight="700" fill="#1A1405">→<animate attributeName="x" values="{W-38};{W-30};{W-38}" dur="1.8s" begin="{phase:.1f}s" repeatCount="indefinite"/></text>
</svg>''')
    open(os.path.join(OUT,name),"w").write("".join(s))

def email_badge(t, name):
    """Wide email badge with Sajid's profile photo, gold ring, traveling border light."""
    import base64 as _b64
    av=open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "avatar-small-b64.txt")).read().strip()
    W,H=560,84
    dark = t["text"]=="#E9EFF8"
    pill = "#0F1B33" if dark else "#FFF7E0"
    txt = "#E9EFF8" if dark else "#1E2A3A"
    gold = t["gold"]
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">']
    s.append(f'''<defs><clipPath id="eclip"><rect width="{W}" height="{H}" rx="18"/></clipPath>
<clipPath id="avclip"><circle cx="46" cy="42" r="27"/></clipPath>
<linearGradient id="eshine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.16"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient></defs>
<g clip-path="url(#eclip)"><rect width="{W}" height="{H}" rx="18" fill="{pill}"/>
<rect x="-140" y="0" width="110" height="{H}" fill="url(#eshine)" transform="skewX(-14)"><animate attributeName="x" values="-140;{W+60}" dur="7s" begin="1.2s" repeatCount="indefinite"/></rect></g>
<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="17" fill="none" stroke="{gold}" stroke-width="2" stroke-dasharray="140 1080" opacity="0.75"><animate attributeName="stroke-dashoffset" values="0;-1220" dur="6s" repeatCount="indefinite"/></rect>
<circle cx="46" cy="42" r="30" fill="none" stroke="{gold}" stroke-width="2.5" stroke-dasharray="8 6"><animateTransform attributeName="transform" type="rotate" values="0 46 42;360 46 42" dur="14s" repeatCount="indefinite"/></circle>
<g clip-path="url(#avclip)"><image x="19" y="15" width="54" height="54" href="data:image/jpeg;base64,{av}" xlink:href="data:image/jpeg;base64,{av}"/></g>
<circle cx="68" cy="64" r="5" fill="#3FB950" stroke="{pill}" stroke-width="1.8"><animate attributeName="opacity" values="1;0.45;1" dur="2.2s" repeatCount="indefinite"/></circle>
<text x="92" y="38" font-family="{SANS}" font-size="17" font-weight="700" letter-spacing="1.5" fill="{txt}">EMAIL ME</text>
<text x="92" y="62" font-family="{MONO}" font-size="15.5" fill="{gold}">sajidmahmud24k@gmail.com</text>
<rect x="{W-132}" y="22" width="118" height="40" rx="20" fill="{gold}"/>
<text x="{W-84}" y="48" text-anchor="middle" font-family="{MONO}" font-size="14.5" font-weight="700" fill="#1A1405">WRITE</text>
<text x="{W-36}" y="48" text-anchor="middle" font-family="{MONO}" font-size="15" font-weight="700" fill="#1A1405">→<animate attributeName="x" values="{W-40};{W-32};{W-40}" dur="1.8s" repeatCount="indefinite"/></text>
</svg>''')
    open(os.path.join(OUT,name),"w").write("".join(s))

for theme,t in THEMES.items():
    suf="" if theme=="dark" else "-light"
    for k,(slug,label,value,col,glyph) in enumerate(BADGES):
        badge(t, f"badge-{slug}{suf}.svg", label, value, col, glyph, 0.6+k*0.9)
    email_badge(t, f"badge-email{suf}.svg")
print("badges done")
