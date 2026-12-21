#!/usr/bin/env python3
"""v4.1 HUD card from the alagappan567 reference: terminal chrome, PROFILE.IMG,
VISUAL.MAP particle morph, SYSTEM.INFO dotted rows, STACK.STREAM chips."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import THEMES, bg, rise, fade, esc, MONO, SANS, OUT, FONT

CYAN="#22D3EE"; PINK="#F472B6"

def brackets(x,y,w,h,col,s=22):
    _dash=f'<animate attributeName="stroke-dashoffset" values="0;-120" dur="5s" repeatCount="indefinite"/>' 
    return (f'<g stroke="{col}" stroke-width="2.5" fill="none" stroke-dasharray="11 7">'
            f'<path d="M{x} {y+s} V{y+6} Q{x} {y} {x+6} {y} H{x+s}">{_dash}</path>'
            f'<path d="M{x+w-s} {y} H{x+w-6} Q{x+w} {y} {x+w} {y+6} V{y+s}">{_dash}</path>'
            f'<path d="M{x+w} {y+h-s} V{y+h-6} Q{x+w} {y+h} {x+w-6} {y+h} H{x+w-s}">{_dash}</path>'
            f'<path d="M{x+s} {y+h} H{x+6} Q{x} {y+h} {x} {y+h-6} V{y+h-s}">{_dash}</path></g>')

def label_pill(x,y,text,col,t):
    w=18+len(text)*7.6
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="22" rx="6" fill="{t["panel2"]}" stroke="{col}"/>'
            f'<text x="{x+9}" y="{y+15}" font-family="{MONO}" font-size="11.5" letter-spacing="1.5" fill="{col}">{text}</text>')

# particle shapes on 26x13 grid
def shape_code():
    pts=set()
    # </> : left bracket, slash, right bracket
    for (x,y) in [(4,3),(3,4),(2,5),(1,6),(2,7),(3,8),(4,9),
                  (21,3),(22,4),(23,5),(24,6),(23,7),(22,8),(21,9),
                  (14,2),(13,4),(12,6),(11,8),(10,10)]:
        pts.add((x,y)); pts.add((x,y))
    return pts
def shape_play():
    pts=set()
    cx,cy,r=12.5,6,5.2
    for x in range(26):
        for y in range(13):
            d=math.hypot(x-cx,y-cy)
            if abs(d-r)<0.75: pts.add((x,y))
            if 10<=x<=16 and abs(y-cy) <= (16-x)*0.62 and x>=10: pts.add((x,y))
    return pts
def shape_sm():
    pts=set()
    for li,ch in enumerate("SM"):
        glyph=FONT[ch]
        ox=7+li*7
        for j,row in enumerate(glyph):
            for i,v in enumerate(row):
                if v=="1": pts.add((ox+i,3+j))
    return pts

def build_hud(t, name):
    W,H=1200,690
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">', bg(t,W,H)]
    # terminal chrome bar
    s.append(f'''<g opacity="0">{rise(0.15,6,0.5)}
<rect x="24" y="20" width="{W-48}" height="40" rx="10" fill="{t['panel']}" stroke="{t['stroke']}"/>
<circle cx="48" cy="40" r="6.5" fill="#FF5F57"/><circle cx="70" cy="40" r="6.5" fill="#FEBC2E"/><circle cx="92" cy="40" r="6.5" fill="#28C840"/>
<text x="116" y="45" font-family="{MONO}" font-size="13.5" fill="{t['muted']}">sajidmahmud24k-ai / README.md</text>
<text x="{W-40}" y="45" text-anchor="end" font-family="{MONO}" font-size="12" fill="{t['faint']}">sajid.connect@github</text></g>''')
    # WORKSPACE panel (code-window illustration, no photo — Sajid's v8 request)
    px,py,pw,ph=24,76,356,296
    scan="".join(f'<line x1="{px+6}" y1="{py+8+i*7}" x2="{px+pw-6}" y2="{py+8+i*7}" stroke="#000000" stroke-width="1.6" opacity="0.05"/>' for i in range(40))
    code=[(0,"#F472B6",64),(0,"#E8EEF7",120),(0,"#F5D67B",44),
          (1,"#22D3EE",52),(1,"#E8EEF7",150),(1,"#F5D67B",60),
          (1,"#E8EEF7",96),(2,"#3FB950",70),(2,"#E8EEF7",118),
          (1,"#F472B6",58),(0,"#E8EEF7",84)]
    lines=""
    for li,(ind,col,wd) in enumerate(code):
        ly=py+86+li*19
        lines+=f'<text x="{px+18}" y="{ly+5}" font-family="{MONO}" font-size="10.5" fill="{t["faint"]}">{li+1}</text>'
        lines+=f'<rect x="{px+40+ind*16}" y="{ly-4}" width="0" height="9" rx="4.5" fill="{col}" opacity="0.85"><animate attributeName="width" values="0;{wd};{wd};0" keyTimes="0;0.18;0.88;1" dur="13s" begin="{0.8+li*0.55:.2f}s" repeatCount="indefinite"/></rect>'
    s.append(f'''<g opacity="0">{rise(0.35,12,0.55)}
<defs><clipPath id="imgclip"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12"/></clipPath></defs>
<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="{t['panel']}"/>
<g clip-path="url(#imgclip)">
<rect x="{px}" y="{py+44}" width="{pw}" height="1.5" fill="{t['stroke']}"/>
<circle cx="{px+24}" cy="{py+22}" r="5.5" fill="#FF5F57"/><circle cx="{px+44}" cy="{py+22}" r="5.5" fill="#FEBC2E"/><circle cx="{px+64}" cy="{py+22}" r="5.5" fill="#28C840"/>
<text x="{px+84}" y="{py+27}" font-family="{MONO}" font-size="12" fill="{t['muted']}">portfolio — index.html</text>
{lines}
<rect x="{px+40}" y="{py+86+11*19-5}" width="9" height="13" fill="{CYAN}"><animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/></rect>
{scan}
<rect x="{px}" y="{py+40}" width="{pw}" height="46" fill="{CYAN}" opacity="0.06"><animate attributeName="y" values="{py-50};{py+ph}" dur="5.5s" repeatCount="indefinite"/></rect>
<rect x="{px}" y="{py+ph-34}" width="{pw}" height="34" fill="{t['panel2']}"/>
<circle cx="{px+20}" cy="{py+ph-17}" r="4" fill="{t['green']}"><animate attributeName="opacity" values="1;0.35;1" dur="2.2s" repeatCount="indefinite"/></circle>
<text x="{px+32}" y="{py+ph-12}" font-family="{MONO}" font-size="11.5" fill="{t['muted']}">main · 0 errors · responsive ✓</text>
</g>
{brackets(px+8,py+8,pw-16,ph-16,CYAN)}
{label_pill(px+16,py+52,"WORKSPACE",CYAN,t)}
</g>''')
    # VISUAL.MAP panel
    vx,vy,vw,vh=24,388,356,196
    shapes=[shape_code(),shape_play(),shape_sm()]
    caps=["code.render()","fix.mobile()","hello.world()"]
    cols=[CYAN,PINK,t["gold"]]
    s.append(f'<g opacity="0">{rise(0.55,12,0.55)}<rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" rx="12" fill="{t["panel2"]}" stroke="{t["stroke"]}"/>')
    s.append(brackets(vx+8,vy+8,vw-16,vh-16,CYAN))
    s.append(label_pill(vx+16,vy+14,"VISUAL.MAP",CYAN,t))
    gx,gy,cs=vx+38,vy+52,11.4
    # faint base grid
    for i in range(26):
        for j in range(13):
            s.append(f'<circle cx="{gx+i*cs:.0f}" cy="{gy+j*cs:.0f}" r="1.6" fill="{t["faint"]}" opacity="0.35"/>')
    for si,pts in enumerate(shapes):
        kt = ["0;0.28;0.36;0.92;1","0;0.30;0.38;0.62;0.70;1","0;0.64;0.72;0.94;1"][si]
        vals = ["1;1;0;0;1","0;0;1;1;0;0","0;0;1;1;0"][si]
        dots="".join(f'<circle cx="{gx+x*cs:.0f}" cy="{gy+y*cs:.0f}" r="6" fill="{cols[si]}" opacity="0.22"/><circle cx="{gx+x*cs:.0f}" cy="{gy+y*cs:.0f}" r="3.4" fill="{cols[si]}"/>' for (x,y) in sorted(pts))
        s.append(f'<g opacity="{"1" if si==0 else "0"}"><animate attributeName="opacity" values="{vals}" keyTimes="{kt}" dur="13s" repeatCount="indefinite"/>{dots}</g>')
        s.append(f'<text x="{vx+vw/2}" y="{vy+vh-16}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{cols[si]}" opacity="{"1" if si==0 else "0"}"><animate attributeName="opacity" values="{vals}" keyTimes="{kt}" dur="13s" repeatCount="indefinite"/>{caps[si]}</text>')
    s.append('</g>')
    # SYSTEM.INFO
    ix=404
    s.append(f'<g opacity="0">{rise(0.45,12,0.55)}{label_pill(ix,76,"SYSTEM.INFO",CYAN,t)}')
    s.append(f'<rect x="{ix+150}" y="76" width="150" height="22" rx="11" fill="{t["gold"]}"/><text x="{ix+225}" y="91" text-anchor="middle" font-family="{MONO}" font-size="12" font-weight="700" fill="#1A1405">sajidmahmud24k-ai</text>')
    rows=[
      ("Subject","Sajid Mahmud"),
      ("Role","Front-End Web Designer"),
      ("Focus","HTML/CSS fixes & responsive landing pages"),
      ("Based","Dhaka, Bangladesh (GMT+6)"),
      ("Stack","HTML5 · CSS3 · JavaScript · Bootstrap"),
      ("Tools","VS Code · Git & GitHub · DevTools · Photoshop"),
      ("Demos","146 live practice demos"),
      ("Platforms","Fiverr · Upwork · Freelancer · Contra · PPH"),
      ("Learning","JavaScript — জাদুর শহর JS, 46 chapters"),
      ("Grid.GitHub","sajidmahmud24k-ai"),
      ("Grid.Fiverr","sajidmahmud24k"),
    ]
    s.append(f'<rect x="{ix-8}" y="110" width="756" height="26" rx="7" fill="{CYAN}" opacity="0.05"><animate attributeName="y" values="110;{128+10*30-18};110" dur="13s" begin="2.6s" repeatCount="indefinite"/></rect>')
    for k,(lab,val) in enumerate(rows):
        y=128+k*30
        s.append(f'<g opacity="0">{rise(0.6+k*0.09,8,0.45)}<text x="{ix}" y="{y}" font-family="{MONO}" font-size="14.5" fill="{CYAN}">{lab}</text><line x1="{ix+118}" y1="{y-4}" x2="{ix+196}" y2="{y-4}" stroke="{t["faint"]}" stroke-width="1.6" stroke-dasharray="2 5"/><text x="{ix+206}" y="{y}" font-family="{MONO}" font-size="14.5" fill="{t["text"]}">{esc(val)}</text></g>')
    s.append(f'<rect x="{ix+352}" y="{128+10*30-13}" width="9" height="17" fill="{CYAN}"><animate attributeName="opacity" values="1;0;1" dur="0.9s" begin="2s" repeatCount="indefinite"/></rect>')
    s.append('</g>')
    # PRINCIPLES
    py2=478
    s.append(f'<g opacity="0">{rise(1.6,10,0.5)}{label_pill(ix,py2,"PRINCIPLES",CYAN,t)}')
    princ=["Before/after screenshots with every fix","Checked on phone, tablet and desktop","Exact price before you pay anything"]
    for k,p in enumerate(princ):
        y=py2+38+k*28
        s.append(f'<text x="{ix+4}" y="{y}" font-family="{MONO}" font-size="15" fill="{t["gold"]}">&gt;</text><text x="{ix+26}" y="{y}" font-family="{SANS}" font-size="15.5" fill="{t["text"]}">{esc(p)}</text>')
    s.append('</g>')
    # STACK.STREAM chips marquee
    sy=614
    chips=["HTML5","CSS3","JavaScript","VS Code","Git","GitHub","DevTools","Photoshop","Responsive","Landing Pages","Bug Fixes","Portfolios","Mobile Menus","FAQ Sections"]
    chipcols=["#E34F26","#1572B6","#E8C51C","#2FA8E0","#F05033","#E9EFF8","#3FB950","#31A8FF","#FF8A3D","#F5C542","#FF6B6B","#A78BFA","#22D3EE","#F472B6"]
    def chiprow(xoff):
        out=[]; x=xoff
        for nm,col in zip(chips,chipcols):
            w=44+len(nm)*8.2
            out.append(f'<rect x="{x:.0f}" y="{sy+14}" width="{w:.0f}" height="34" rx="17" fill="{t["panel"]}" stroke="{t["stroke"]}"/><circle cx="{x+18:.0f}" cy="{sy+31}" r="6" fill="{col}"/><text x="{x+31:.0f}" y="{sy+36}" font-family="{MONO}" font-size="13.5" fill="{t["text"]}">{nm}</text>')
            x+=w+14
        return "".join(out), x-xoff
    row1,segw=chiprow(24)
    row2,_=chiprow(24+segw)
    s.append(f'''<g opacity="0">{rise(1.9,10,0.5)}
{label_pill(24,sy-26,"STACK.STREAM",CYAN,t)}
<defs><clipPath id="streamclip"><rect x="24" y="{sy}" width="{W-48}" height="62" rx="12"/></clipPath></defs>
<rect x="24" y="{sy}" width="{W-48}" height="62" rx="12" fill="{t['panel2']}" stroke="{t['stroke']}"/>
<g clip-path="url(#streamclip)"><g><animateTransform attributeName="transform" type="translate" values="0 0;-{segw:.0f} 0" dur="22s" repeatCount="indefinite"/>{row1}{row2}</g></g></g>''')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

for theme,t in THEMES.items():
    suf="" if theme=="dark" else "-light"
    build_hud(t, f"hud{suf}.svg")
print("hud done")
