#!/usr/bin/env python3
"""v6 film strip: endlessly scrolling demo screenshots."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import THEMES, bg, head, rise, MONO, SANS, OUT

ITEMS=[
 ("bug-fix-case-study-desktop","Bug Fix Case Study"),
 ("agency-landing-desktop","Nova Studio Agency"),
 ("dark-portfolio-desktop","Dark Portfolio"),
 ("online-shop-desktop","Online Shop"),
 ("minimal-portfolio-desktop","Minimal Portfolio"),
 ("architecture-desktop","Architecture"),
 ("before-after-fixed-desktop","Before / After Fix"),
 ("checkout-desktop","Checkout Page"),
]

def build_film(t, name):
    W,H=1200,300
    thumbs={f: open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "thumbs", f"{f}.b64")).read().strip() for f,_ in ITEMS}
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">', bg(t,W,H)]
    s.append(head(t,36,46,"demo reel  142 live demos"))
    fw,fh,gap=308,150,18; y=78
    seg=len(ITEMS)*(fw+gap)
    def row(xoff):
        out=[]
        for k,(f,lab) in enumerate(ITEMS):
            x=xoff+k*(fw+gap)
            out.append(f'''<defs><clipPath id="fc{k}_{xoff}"><rect x="{x}" y="{y}" width="{fw}" height="{fh}" rx="10"/></clipPath></defs>
<g clip-path="url(#fc{k}_{xoff})"><image x="{x}" y="{y}" width="{fw}" height="{fh}" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{thumbs[f]}" xlink:href="data:image/jpeg;base64,{thumbs[f]}"/></g>
<rect x="{x}" y="{y}" width="{fw}" height="{fh}" rx="10" fill="none" stroke="{t['stroke']}"/>
<rect x="{x}" y="{y+fh-30}" width="{fw}" height="30" fill="#000000" opacity="0.55"/>
<text x="{x+12}" y="{y+fh-10}" font-family="{MONO}" font-size="13" fill="#FFFFFF">{lab}</text>
<circle cx="{x+fw-16}" cy="{y+16}" r="4" fill="{t['green']}"><animate attributeName="opacity" values="1;0.3;1" dur="1.7s" begin="{k*0.3:.1f}s" repeatCount="indefinite"/></circle>''')
        return "".join(out)
    # sprocket holes top/bottom
    holes=""
    for i in range(30):
        holes+=f'<rect x="{30+i*40}" y="{y-18}" width="16" height="9" rx="2.5" fill="{t["panel"]}" stroke="{t["stroke"]}"/>'
        holes+=f'<rect x="{30+i*40}" y="{y+fh+9}" width="16" height="9" rx="2.5" fill="{t["panel"]}" stroke="{t["stroke"]}"/>'
    s.append(f'''<g opacity="0">{rise(0.3,12,0.55)}
<rect x="24" y="{y-26}" width="{W-48}" height="{fh+52}" rx="14" fill="{t['panel2']}" stroke="{t['stroke']}"/>
{holes}
<defs><clipPath id="filmclip"><rect x="24" y="{y-26}" width="{W-48}" height="{fh+52}" rx="14"/></clipPath></defs>
<g clip-path="url(#filmclip)"><g><animateTransform attributeName="transform" type="translate" values="0 0;-{seg} 0" dur="46s" repeatCount="indefinite"/>{row(30)}{row(30+seg)}</g></g></g>''')
    s.append(f'<g opacity="0">{rise(1.0,8,0.5)}<text x="48" y="{H-16}" font-family="{MONO}" font-size="13" fill="{t["faint"]}">real screenshots from my demos · every one opens live on your phone</text></g>')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

for theme,t in THEMES.items():
    suf="" if theme=="dark" else "-light"
    build_film(t, f"film{suf}.svg")
print("film done")
