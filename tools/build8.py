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
 ("contra","CONTRA","HIRE ME","#111111","C"),
 ("peopleperhour","PEOPLEPERHOUR","HIRE ME","#00857C","P"),
 ("demos","LIVE DEMOS","144","#24292F","▶"),
]

LOGOS={'fiverr': 'M23.004 15.588a.995.995 0 1 0 .002-1.99.995.995 0 0 0-.002 1.99zm-.996-3.705h-.85c-.546 0-.84.41-.84 1.092v2.466h-1.61v-3.558h-.684c-.547 0-.84.41-.84 1.092v2.466h-1.61v-4.874h1.61v.74c.264-.574.626-.74 1.163-.74h1.972v.74c.264-.574.625-.74 1.162-.74h.527v1.316zm-6.786 1.501h-3.359c.088.546.43.858 1.006.858.43 0 .732-.175.83-.487l1.425.4c-.351.848-1.22 1.364-2.255 1.364-1.748 0-2.549-1.355-2.549-2.515 0-1.14.703-2.505 2.45-2.505 1.856 0 2.471 1.384 2.471 2.408 0 .224-.01.37-.02.477zm-1.562-.945c-.04-.42-.342-.81-.889-.81-.508 0-.81.225-.908.81h1.797zM7.508 15.44h1.416l1.767-4.874h-1.62l-.86 2.837-.878-2.837H5.72l1.787 4.874zm-6.6 0H2.51v-3.558h1.524v3.558h1.591v-4.874H2.51v-.302c0-.332.235-.536.606-.536h.918V8.412H2.85c-1.162 0-1.943.712-1.943 1.755v.4H0v1.316h.908v3.558z', 'upwork': 'M18.561 13.158c-1.102 0-2.135-.467-3.074-1.227l.228-1.076.008-.042c.207-1.143.849-3.06 2.839-3.06 1.492 0 2.703 1.212 2.703 2.703-.001 1.489-1.212 2.702-2.704 2.702zm0-8.14c-2.539 0-4.51 1.649-5.31 4.366-1.22-1.834-2.148-4.036-2.687-5.892H7.828v7.112c-.002 1.406-1.141 2.546-2.547 2.548-1.405-.002-2.543-1.143-2.545-2.548V3.492H0v7.112c0 2.914 2.37 5.303 5.281 5.303 2.913 0 5.283-2.389 5.283-5.303v-1.19c.529 1.107 1.182 2.229 1.974 3.221l-1.673 7.873h2.797l1.213-5.71c1.063.679 2.285 1.109 3.686 1.109 3 0 5.439-2.452 5.439-5.45 0-3-2.439-5.439-5.439-5.439z', 'freelancer': 'M14.096 3.076l1.634 2.292L24 3.076M5.503 20.924l4.474-4.374-2.692-2.89m6.133-10.584L11.027 5.23l4.022.15M4.124 3.077l.857 1.76 4.734.294m-3.058 7.072l3.497-6.522L0 5.13m7.064 7.485l3.303 3.548 3.643-3.57 1.13-6.652-4.439-.228Z', 'linkedin': 'M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z', 'github': 'M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12', 'gmail': 'M24 5.457v13.909c0 .904-.732 1.636-1.636 1.636h-3.819V11.73L12 16.64l-6.545-4.91v9.273H1.636A1.636 1.636 0 0 1 0 19.366V5.457c0-2.023 2.309-3.178 3.927-1.964L5.455 4.64 12 9.548l6.545-4.91 1.528-1.145C21.69 2.28 24 3.434 24 5.457z'}

def badge(t, name, label, value, col, glyph, phase):
    W,H=380,68
    dark = t["text"]=="#E9EFF8"
    pill = "#0F1B33" if dark else "#FFF7E0"
    txt = "#E9EFF8" if dark else "#1E2A3A"
    gold = t["gold"]
    slug=name.replace("badge-","").replace("-light","").replace(".svg","")
    if slug in LOGOS:
        logo=f'<g transform="translate(-10.5,-10.5) scale(0.875)"><path d="{LOGOS[slug]}" fill="#FFFFFF"/></g>'
    elif slug=="contra":
        logo='<path d="M7.5,-8.5 A11.5,11.5 0 1,0 7.5,8.5" fill="none" stroke="#FFFFFF" stroke-width="4.6" stroke-linecap="round"/>'
    elif slug=="peopleperhour":
        logo=f'<text y="7" text-anchor="middle" font-family="{SANS}" font-size="19" font-weight="800" fill="#FFFFFF">P</text><circle cx="7.5" cy="6.5" r="2.2" fill="#FFFFFF"/>'
    else:
        logo=f'<g transform="translate(-10.5,-10.5) scale(0.875)"><path d="{LOGOS["github"]}" fill="#FFFFFF"/></g>'
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    s.append(f'''<defs><clipPath id="bclip"><rect width="{W}" height="{H}" rx="16"/></clipPath>
<linearGradient id="bshine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.16"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient></defs>
<g clip-path="url(#bclip)">
<rect width="{W}" height="{H}" rx="16" fill="{pill}"/>
<rect x="-120" y="0" width="100" height="{H}" fill="url(#bshine)" transform="skewX(-14)"><animate attributeName="x" values="-120;{W+60}" dur="7s" begin="{phase:.1f}s" repeatCount="indefinite"/></rect>
</g>
<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="15" fill="none" stroke="{gold}" stroke-width="2" stroke-dasharray="120 760" opacity="0.75"><animate attributeName="stroke-dashoffset" values="0;-880" dur="6s" begin="{phase:.1f}s" repeatCount="indefinite"/></rect>
<g transform="translate(38,34)"><circle r="19" fill="{col}" opacity="0.22"><animate attributeName="r" values="19;26;19" dur="2.6s" begin="{phase:.1f}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.22;0;0.22" dur="2.6s" begin="{phase:.1f}s" repeatCount="indefinite"/></circle>
<rect x="-18" y="-18" width="36" height="36" rx="10" fill="{col}"/><g><animateTransform attributeName="transform" type="scale" values="1;1.07;1" dur="3.2s" begin="{phase:.1f}s" repeatCount="indefinite"/>{logo}</g><circle cx="16" cy="-16" r="4.5" fill="#3FB950" stroke="{pill}" stroke-width="1.6"><animate attributeName="opacity" values="1;0.45;1" dur="2.2s" begin="{phase:.1f}s" repeatCount="indefinite"/></circle></g>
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
<g transform="translate(102,30)"><rect x="-13" y="-13" width="26" height="26" rx="7" fill="#FFFFFF"/><g transform="translate(-8.5,-8.5) scale(0.71)"><path d="{LOGOS['gmail']}" fill="#EA4335"/></g></g>
<text x="126" y="38" font-family="{SANS}" font-size="17" font-weight="700" letter-spacing="1.5" fill="{txt}">EMAIL ME</text>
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
