#!/usr/bin/env python3
"""v4 extra cards: streak squares, language bubbles, socials, marquee."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import THEMES, bg, head, rise, fade, esc, MONO, SANS, OUT

data=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "activity-data.json")))
cells=data["cells"]
xs=sorted(set(c[0] for c in cells)); ys=sorted(set(c[1] for c in cells))
grid={}
for x,y,l in cells: grid[(xs.index(x), ys.index(y))]=l

def build_streak(t, name):
    W,H=1200,380
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">', bg(t,W,H)]
    s.append(head(t,36,46,"streak  contribution squares",num="08"))
    gx,gy,cs=44,96,17.6
    for wi in range(len(xs)):
        for di in range(7):
            lv=grid.get((wi,di),0)
            b=0.3+wi*0.035+di*0.02
            shim=""
            if lv>0:
                shim=f'<animate attributeName="opacity" values="1;0.78;1" dur="4.2s" begin="{b+2+wi*0.06:.2f}s" repeatCount="indefinite"/>'
            s.append(f'<rect x="{gx+wi*cs:.1f}" y="{gy+di*cs:.1f}" width="14" height="14" rx="3" fill="{t["shades"][lv]}" opacity="0"><animate attributeName="opacity" values="0;1" dur="0.3s" begin="{b:.2f}s" fill="freeze"/>{shim}</rect>')
    import datetime as _d2
    _tdi=(_d2.date.today().weekday()+1)%7; _twi=len(xs)-1
    s.append(f'<rect x="{gx+_twi*cs-2.5:.1f}" y="{gy+_tdi*cs-2.5:.1f}" width="19" height="19" rx="5" fill="none" stroke="{t["gold2"]}" stroke-width="2"><animate attributeName="opacity" values="1;0.25;1" dur="1.8s" repeatCount="indefinite"/></rect>')
    s.append(f'<text x="{gx+50*cs+7:.0f}" y="{gy+7*cs+22:.0f}" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{t["muted"]}">Nov 29</text>')
    s.append(f'<text x="{gx+53*cs:.0f}" y="{gy+7*cs+22:.0f}" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{t["muted"]}">Dec 19</text>')
    for di,lab in [(0,"Sun"),(3,"Wed"),(6,"Sat")]:
        s.append(f'<text x="{gx-8}" y="{gy+di*cs+12:.0f}" text-anchor="end" font-family="{MONO}" font-size="11" fill="{t["faint"]}">{lab}</text>')
    # right stats panel
    px=1006
    s.append(f'<rect x="{px}" y="84" width="158" height="196" rx="14" fill="{t["panel"]}" stroke="{t["stroke"]}"/>')
    rows=[("348","total contributions"),("5","current streak"),("7","longest streak")]
    for k,(num,lab) in enumerate(rows):
        y=128+k*62
        ring=(f'<circle cx="{px+79}" cy="{y-12}" r="20" fill="none" stroke="url(#goldg)" stroke-width="3.5" stroke-dasharray="50 76" stroke-linecap="round"><animate attributeName="stroke-dashoffset" values="0;-126" dur="5s" repeatCount="indefinite"/></circle>'
              f'<circle cx="{px+79}" cy="{y-12}" r="25" fill="none" stroke="{t["orange"]}" stroke-width="1.6" stroke-dasharray="4 10" opacity="0.7"><animate attributeName="stroke-dashoffset" values="0;157" dur="9s" repeatCount="indefinite"/></circle>') if k==1 else ""
        s.append(f'''<g opacity="0">{rise(0.8+k*0.25,10,0.5)}
{ring}
<text x="{px+79}" y="{y}" text-anchor="middle" font-family="{MONO}" font-size="27" font-weight="700" fill="url(#goldg)">{num}</text>
<text x="{px+79}" y="{y+20}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{t['muted']}">{lab}</text></g>''')
    s.append(f'<g opacity="0">{rise(2.0,8,0.5)}<text x="52" y="{H-22}" font-family="{MONO}" font-size="13" fill="{t["faint"]}">squares as of Dec 18, 2026 · the snake below redraws them every day</text></g>')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

def build_bubbles(t, name):
    W,H=1200,400
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">', bg(t,W,H)]
    s.append(head(t,36,46,"languages  bubble view",num="04"))
    bubbles=[
      ("HTML","58%",300,205,94,"#E34F26",3.2),
      ("JavaScript","28%",545,165,66,"#E8C51C",2.7),
      ("CSS","12%",690,255,48,"#1572B6",3.6),
      ("VS Code","",815,150,36,"#2FA8E0",3.0),
      ("Git","",905,245,32,"#F05033",2.5),
      ("Ps","",995,150,30,"#31A8FF",3.4),
      ("DevTools","",1075,250,28,"#3FB950",2.9),
      ("RWD","",1120,140,24,"#FF8A3D",3.1),
    ]
    centers=[(b[2],b[3]) for b in bubbles]
    for k in range(len(centers)-1):
        x1,y1=centers[k]; x2,y2=centers[k+1]
        s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{t["faint"]}" stroke-width="1.4" stroke-dasharray="3 6" opacity="0.5"><animate attributeName="stroke-dashoffset" values="0;-36" dur="3s" repeatCount="indefinite"/></line>')
    for k,(lab,pct,cx,cy,r,col,dur) in enumerate(bubbles):
        fs = 21 if r>80 else 16 if r>55 else 13.5 if r>40 else 11.5
        pct_t = f'<text x="{cx}" y="{cy+22}" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{t["text"]}">{pct}</text>' if pct else ""
        s.append(f'''<g opacity="0">{rise(0.4+k*0.16,14,0.55)}
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -7;0 0" dur="{dur+1.6:.1f}s" begin="{0.4+k*0.16:.2f}s" repeatCount="indefinite"/>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" opacity="0.20"/>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="2.5"/>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="1.6"><animate attributeName="r" values="{r};{r+7}" dur="4s" begin="{0.4+k*0.16:.2f}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.4;0" dur="4s" begin="{0.4+k*0.16:.2f}s" repeatCount="indefinite"/></circle>
<circle cx="{cx-r*0.32:.0f}" cy="{cy-r*0.36:.0f}" r="{max(4,r*0.14):.0f}" fill="#FFFFFF" opacity="0.35"/>
<text x="{cx}" y="{cy+ (2 if pct else 5)}" text-anchor="middle" font-family="{SANS}" font-size="{fs}" font-weight="700" fill="{t['text']}">{lab}</text>
{pct_t}</g></g>''')
    s.append(f'<g opacity="0">{rise(2.2,8,0.5)}<text x="36" y="{H-22}" font-family="{MONO}" font-size="13" fill="{t["faint"]}">bubble size = share of code in my repos · tools I use every day</text></g>')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

def build_socials(t, name):
    W,H=1200,178
    items=[
      ("Fiverr","sajidmahmud24k","#1dbf73","F"),
      ("Upwork","hire me","#14a800","U"),
      ("Freelancer","sajidmahmud24k","#29b2fe","Fr"),
      ("LinkedIn","sajid-mahmud-frontend","#0a66c2","in"),
      ("Contra","sajidmahmud","#F5C542","C"),
      ("PeoplePerHour","sajidmahmud24k","#f77d0a","P"),
      ("YouTube","@sajidmahmud24k","#FF0033","▶"),
      ("Gmail","sajidmahmud24k","#EA4335","@"),
    ]
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">', bg(t,W,H)]
    s.append(head(t,36,46,"find me  everywhere",num="16"))
    bw,bh,gap=132,86,10; x0,y0=36,72
    for k,(nm,handle,col,glyph) in enumerate(items):
        x=x0+k*(bw+gap); y=y0; b=0.35+k*0.12
        s.append(f'''<g opacity="0">{rise(b,12,0.5)}
<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="14" fill="{t['panel']}" stroke="{t['stroke']}"/>
<g transform="translate({x+27},{y+27})"><g><animateTransform attributeName="transform" type="scale" values="1;1.06;1" dur="3.8s" begin="{b+1:.2f}s" repeatCount="indefinite"/>
<rect x="-17" y="-17" width="34" height="34" rx="9" fill="{col}"/>
<text x="0" y="6" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="700" fill="#FFFFFF">{glyph}</text></g></g>
<text x="{x+50}" y="{y+33}" font-family="{SANS}" font-size="11" font-weight="700" fill="{t['text']}">{nm}</text>
<text x="{x+14}" y="{y+66}" font-family="{MONO}" font-size="10.5" fill="{t['muted']}">{handle}</text></g>''')
    s.append(f'<defs><clipPath id="socclip"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs><g clip-path="url(#socclip)"><rect x="-180" y="0" width="150" height="{H}" fill="#FFFFFF" opacity="0.035" transform="skewX(-14)"><animate attributeName="x" values="-180;1300" dur="8s" begin="2s" repeatCount="indefinite"/></rect></g>')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

def build_marquee(t, name):
    W,H=1200,58
    seg="HTML · CSS · JAVASCRIPT · RESPONSIVE DESIGN · BUG FIXES · LANDING PAGES · PORTFOLIOS · MOBILE MENUS · "
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    s.append(f'''<defs><clipPath id="mqclip"><rect width="{W}" height="{H}" rx="12"/></clipPath></defs>
<rect width="{W}" height="{H}" rx="12" fill="{t['panel2']}" stroke="{t['stroke']}"/>
<g clip-path="url(#mqclip)"><g>
<animateTransform attributeName="transform" type="translate" values="0 0;-1180 0" dur="16s" repeatCount="indefinite"/>
<text x="10" y="37" font-family="{MONO}" font-size="19" letter-spacing="2" fill="{t['gold']}" textLength="1170" lengthAdjust="spacingAndGlyphs">{seg}</text>
<text x="1190" y="37" font-family="{MONO}" font-size="19" letter-spacing="2" fill="{t['gold']}" textLength="1170" lengthAdjust="spacingAndGlyphs">{seg}</text>
</g></g></svg>''')
    open(os.path.join(OUT,name),"w").write("".join(s))

for theme,t in THEMES.items():
    suf="" if theme=="dark" else "-light"
    build_streak(t, f"streak{suf}.svg")
    # build_bubbles / build_marquee intentionally not emitted in v10 (see README)
    build_socials(t, f"socials{suf}.svg")
print("v4 cards done")
