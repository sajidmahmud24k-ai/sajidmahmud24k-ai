#!/usr/bin/env python3
"""Build Sajid Mahmud GitHub profile v3 animated SVG cards (dark + light)."""
import json, math, os, random
# (no PIL needed: portrait grid is precomputed in grid.json)

OUT = os.environ.get("PROFILE_ASSETS", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets"))
os.makedirs(OUT, exist_ok=True)
PHOTO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "photo.jpg")
random.seed(42)

THEMES = {
 "dark": dict(
   bg1="#070D1F", bg2="#0D1730", bg3="#0A0F22", panel="#0F1B33", panel2="#0B1428",
   stroke="#22345E", text="#E9EFF8", muted="#93A5C4", faint="#7E93B5",
   gold="#F5C542", gold2="#FFD970", orange="#FF8A3D", green="#3FB950",
   shades=["#16233F","#3A2E0D","#6B5310","#9A7616","#C99A1F","#F5C542","#FFE9A8"],
   chip="#12203F", bar_track="#16233F",
 ),
 "light": dict(
   bg1="#FFF9EC", bg2="#FFF1CF", bg3="#FFEFC4", panel="#FFFFFF", panel2="#FFF7E0",
   stroke="#E7D29A", text="#1E2A3A", muted="#5C6B80", faint="#66788F",
   gold="#8F6508", gold2="#D9A41E", orange="#B44E08", green="#1A7F37",
   shades=["#EAD9A8","#E3C87E","#DDBB5E","#C99A1F","#B8860B","#8F6508","#6B4A06"],
   chip="#FFF3D6", bar_track="#EAD9A8",
 ),
}
SANS = "Sora, Segoe UI, Helvetica Neue, Arial, sans-serif"
MONO = "JetBrains Mono, ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
# embedded real fonts (subset woff2, Latin) so the cards render in Sora + JetBrains Mono everywhere
import json as _fj
_font_faces = _fj.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts.json")))
FONT_CSS = "<style>" + "".join(
    f"@font-face{{font-family:'{f['family']}';font-style:normal;font-weight:100 900;font-display:swap;src:url(data:font/woff2;base64,{f['b64']}) format('woff2');}}"
    for f in _font_faces) + "</style>"

def esc(s): return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def fade(begin, dur=0.7):
    return f'<animate attributeName="opacity" values="0;1" dur="{dur}s" begin="{begin}s" fill="freeze"/>'

def rise(begin, dy=14, dur=0.7):
    return (f'<animate attributeName="opacity" values="0;1" dur="{dur}s" begin="{begin}s" fill="freeze"/>'
            f'<animateTransform attributeName="transform" type="translate" values="0 {dy};0 0" dur="{dur}s" begin="{begin}s" fill="freeze"/>')

def bg(t, w, h, r=18):
    return FONT_CSS + f'''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="{t['bg1']}"/><stop offset="0.55" stop-color="{t['bg2']}"/><stop offset="1" stop-color="{t['bg3']}"/>
</linearGradient>
<linearGradient id="goldg" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="{t['orange']}"/><stop offset="0.5" stop-color="{t['gold']}"/><stop offset="1" stop-color="{t['gold2']}"/>
</linearGradient>
<radialGradient id="aurora1"><stop offset="0" stop-color="{t['gold']}" stop-opacity="0.15"/><stop offset="1" stop-color="{t['gold']}" stop-opacity="0"/></radialGradient>
<radialGradient id="aurora2"><stop offset="0" stop-color="#22D3EE" stop-opacity="0.09"/><stop offset="1" stop-color="#22D3EE" stop-opacity="0"/></radialGradient>
<clipPath id="cardclip"><rect width="{w}" height="{h}" rx="{r}"/></clipPath>
</defs>
<rect width="{w}" height="{h}" rx="{r}" fill="url(#bg)"/>
<g clip-path="url(#cardclip)">
<ellipse cx="{w-140}" cy="-20" rx="330" ry="200" fill="{t['gold']}" opacity="0.055"><animate attributeName="cx" values="{w-140};{w-320};{w-140}" dur="26s" repeatCount="indefinite"/></ellipse>
<ellipse cx="90" cy="{h+10}" rx="300" ry="180" fill="#22D3EE" opacity="0.04"><animate attributeName="cx" values="90;260;90" dur="30s" repeatCount="indefinite"/></ellipse>
<circle cx="{w*0.88:.0f}" cy="{h*0.02:.0f}" r="{w*0.16:.0f}" fill="{t['gold']}" opacity="0.06"><animate attributeName="opacity" values="0.04;0.09;0.04" dur="6s" repeatCount="indefinite"/></circle>
<circle cx="{w*0.03:.0f}" cy="{h*1.0:.0f}" r="{w*0.13:.0f}" fill="{t['gold']}" opacity="0.05"><animate attributeName="opacity" values="0.03;0.07;0.03" dur="7s" repeatCount="indefinite"/></circle>
<ellipse cx="{w*0.55:.0f}" cy="{h*1.05:.0f}" rx="280" ry="150" fill="#8B5CF6" opacity="0.035"><animate attributeName="cx" values="{w*0.55:.0f};{w*0.42:.0f};{w*0.55:.0f}" dur="34s" repeatCount="indefinite"/></ellipse>
<rect x="0" y="0" width="{w}" height="1.5" fill="#FFFFFF" opacity="0.07"/>
</g>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="{r}" fill="none" stroke="{t['stroke']}" stroke-width="1.5"/>
<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="{r}" fill="none" stroke="{t['gold']}" stroke-width="2" stroke-dasharray="150 3200" opacity="0.32"><animate attributeName="stroke-dashoffset" values="0;-3350" dur="18s" repeatCount="indefinite"/></rect>
<g stroke="{t['gold']}" stroke-width="2.5" fill="none" opacity="0.85">
<path d="M14 40 V22 Q14 14 22 14 H40"/><path d="M{w-40} 14 H{w-22} Q{w-14} 14 {w-14} 22 V40"/>
<path d="M{w-14} {h-40} V{h-22} Q{w-14} {h-14} {w-22} {h-14} H{w-40}"/><path d="M40 {h-14} H22 Q14 {h-14} 14 {h-22} V{h-40}"/>
</g>'''

def faint_squares(t, w, h, n=46):
    out=[]
    for i in range(n):
        x=random.uniform(10,w-20); y=random.uniform(10,h-20); s=random.choice([5,7,9])
        o=random.uniform(0.05,0.16); d=random.uniform(2.5,5.5); b=random.uniform(0,4)
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{s}" height="{s}" rx="1.5" fill="{t["gold"]}" opacity="{o:.2f}"><animate attributeName="opacity" values="{o:.2f};{o+0.12:.2f};{o:.2f}" dur="{d:.1f}s" begin="{b:.1f}s" repeatCount="indefinite"/></rect>')
    return "".join(out)

def head(t, x, y, label, begin=0.15, num=""):
    numtxt = (f'<text x="{x+20}" y="{y}" font-family="{MONO}" font-size="13" font-weight="700" fill="{t["orange"]}">{num}</text>'
              f'<text x="{x+52}" y="{y}" font-family="{MONO}" font-size="19" font-weight="700" letter-spacing="1.5" fill="{t["gold"]}">{esc(label)}</text>') if num else \
             f'<text x="{x+20}" y="{y}" font-family="{MONO}" font-size="19" font-weight="700" letter-spacing="1.5" fill="{t["gold"]}">{esc(label)}</text>'
    lw = 20 + (32 if num else 0) + len(label)*12.6
    return (f'<g opacity="0">{rise(begin,8,0.6)}'
            f'<rect x="{x}" y="{y-13}" width="11" height="11" rx="2.5" fill="{t["gold"]}"/>'
            f'{numtxt}'
            f'<rect x="{x}" y="{y+9}" width="{lw:.0f}" height="2" fill="{t["stroke"]}"/>'
            f'<rect x="{x}" y="{y+9}" width="0" height="2" fill="url(#goldg)"><animate attributeName="width" values="0;{lw:.0f}" dur="1.2s" begin="{begin+0.5:.2f}s" fill="freeze"/></rect></g>')

# ---------- pixel portrait ----------
# Precomputed 52x52 luminance grid of Sajid's approved golden photo (grid.json),
# so the daily auto-update needs no image library.
import json as _json
GRID = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "grid.json")))

def pixel_portrait(t, x, y, size, begin0=0.2):
    shades = ["#F7ECD2","#E8CF96","#D9B45C","#C19434","#A67C1E","#7E5A10","#5C3F08"] if t["bg1"]=="#FFF9EC" else t["shades"]
    n=len(GRID); cell=size/n; out=[]
    out.append(f'<rect x="{x-10}" y="{y-10}" width="{size+20}" height="{size+20}" rx="14" fill="{t["panel2"]}" stroke="{t["stroke"]}"/>')
    for j in range(n):
        for i in range(n):
            lvl=GRID[j][i]
            begin = begin0 + (i+j)*0.016
            shimmer = ""
            if lvl>=4:
                shimmer=f'<animate attributeName="opacity" values="1;0.86;1" dur="5.2s" begin="{begin+1.6+(i+j)*0.045:.2f}s" repeatCount="indefinite"/>'
            out.append(f'<rect x="{x+i*cell:.1f}" y="{y+j*cell:.1f}" width="{cell-1.4:.1f}" height="{cell-1.4:.1f}" rx="1.6" fill="{shades[lvl]}" opacity="0"><animate attributeName="opacity" values="0;1" dur="0.35s" begin="{begin:.2f}s" fill="freeze"/>{shimmer}</rect>')
    out.append(f'''<defs><clipPath id="portclip"><rect x="{x-10}" y="{y-10}" width="{size+20}" height="{size+20}" rx="14"/></clipPath>
<linearGradient id="portsweep" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.08"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient></defs>
<g clip-path="url(#portclip)"><rect x="{x-160}" y="{y-10}" width="140" height="{size+20}" fill="url(#portsweep)" transform="skewX(-12)"><animate attributeName="x" values="{x-160};{x+size+60}" dur="9s" begin="2.5s" repeatCount="indefinite"/></rect></g>
<rect x="{x-10}" y="{y-10}" width="{size+20}" height="{size+20}" rx="14" fill="none" stroke="{t['gold']}" stroke-width="1.6" opacity="0.5"><animate attributeName="opacity" values="0.3;0.5;0.3" dur="5.5s" repeatCount="indefinite"/></rect>''')
    return "".join(out)

# ---------- pixel letters ----------
FONT = {
 'S':["01110","10001","10000","01110","00001","10001","01110"],
 'A':["01110","10001","10001","11111","10001","10001","10001"],
 'J':["00111","00010","00010","00010","00010","10010","01100"],
 'I':["01110","00100","00100","00100","00100","00100","01110"],
 'D':["11100","10010","10001","10001","10001","10010","11100"],
 'M':["10001","11011","10101","10101","10001","10001","10001"],
 'H':["10001","10001","10001","11111","10001","10001","10001"],
 'U':["10001","10001","10001","10001","10001","10001","01110"],
 ' ':["00000"]*7,
}
def pixel_word(t, word, x, y, cell, begin0, color=None):
    color = color or t["gold"]
    out=[]; cx=x
    for ch in word:
        glyph=FONT[ch]
        for j,row in enumerate(glyph):
            for i,v in enumerate(row):
                if v=="1":
                    begin=begin0 + (cx-x)/cell*0.02 + j*0.05
                    pulse=f'<animate attributeName="opacity" values="1;0.8;1" dur="4.6s" begin="{begin+2.2:.2f}s" repeatCount="indefinite"/>'
                    alt = t["gold2"] if color==t["gold"] else t["gold"]
                    wave=f'<animate attributeName="fill" values="{color};{alt};{color}" dur="5.5s" begin="{begin+2.2+((cx-x)/cell+i)*0.09:.2f}s" repeatCount="indefinite"/>'
                    out.append(f'<rect x="{cx+i*cell:.1f}" y="{y+j*cell:.1f}" width="{cell-2:.1f}" height="{cell-2:.1f}" rx="2" fill="{color}" opacity="0"><animate attributeName="opacity" values="0;1" dur="0.3s" begin="{begin:.2f}s" fill="freeze"/>{pulse}{wave}</rect>')
        cx += 6*cell
    return "".join(out), cx-x

def chip(t, x, y, text, begin, dot=None):
    w = 26 + len(text)*8.6
    d = (f'<circle cx="{x+16}" cy="{y+15}" r="5" fill="none" stroke="{dot}" stroke-width="1.6"><animate attributeName="r" values="5;12" dur="1.8s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.8;0" dur="1.8s" repeatCount="indefinite"/></circle>'
         f'<circle cx="{x+16}" cy="{y+15}" r="5" fill="{dot}"><animate attributeName="opacity" values="1;0.35;1" dur="1.8s" repeatCount="indefinite"/></circle>') if dot else ""
    tx = x+30 if dot else x+14
    return (f'<g opacity="0">{rise(begin,8,0.5)}<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -2;0 0" dur="5s" begin="{begin+0.6:.2f}s" repeatCount="indefinite"/>'
            f'<rect x="{x}" y="{y}" width="{w:.0f}" height="30" rx="15" fill="{t["chip"]}" stroke="{t["stroke"]}"/>'
            f'{d}<text x="{tx}" y="{y+20}" font-family="{MONO}" font-size="13.5" fill="{t["text"]}">{esc(text)}</text></g></g>'), w

def build_hero(t, name):
    W,H=1200,648
    photo=open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "photo-full-b64.txt")).read().strip()
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">']
    s.append(bg(t,W,H))
    s.append(faint_squares(t,W,H,40))
    # blueprint grid + ghost monogram behind the name (graphic-design layer)
    grid=""
    for gx in range(470,1200,46): grid+=f'<line x1="{gx}" y1="44" x2="{gx}" y2="500" stroke="{t["gold"]}" stroke-width="1" opacity="0.045"/>'
    for gy in range(44,500,46): grid+=f'<line x1="470" y1="{gy}" x2="1200" y2="{gy}" stroke="{t["gold"]}" stroke-width="1" opacity="0.045"/>'
    s.append(f'<g>{grid}<text x="1150" y="400" text-anchor="end" font-family="{SANS}" font-size="290" font-weight="800" fill="none" stroke="{t["gold"]}" stroke-width="1.5" opacity="0.07">SM</text></g>')
    # rising gold dust (ambient particles over the name side)
    _dust=""
    for _i in range(14):
        _dx=470+(_i*53)%700; _r=1.4+(_i%3)*0.7; _dur=9+(_i%5)*1.7; _beg=_i*0.8
        _dust+=f'<circle cx="{_dx}" cy="520" r="{_r:.1f}" fill="{t["gold2"]}" opacity="0"><animate attributeName="cy" values="520;90" dur="{_dur:.1f}s" begin="{_beg:.1f}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;0.55;0.55;0" keyTimes="0;0.15;0.8;1" dur="{_dur:.1f}s" begin="{_beg:.1f}s" repeatCount="indefinite"/><animate attributeName="cx" values="{_dx};{_dx+14};{_dx}" dur="{_dur:.1f}s" begin="{_beg:.1f}s" repeatCount="indefinite"/></circle>'
    s.append(f'<g clip-path="url(#cardclip)">{_dust}</g>')
    # HUD scanline sweep
    s.append(f'''<defs><linearGradient id="scan" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="{t['gold']}" stop-opacity="0"/><stop offset="0.5" stop-color="{t['gold']}" stop-opacity="0.10"/><stop offset="1" stop-color="{t['gold']}" stop-opacity="0"/>
</linearGradient><clipPath id="photoclip"><circle cx="426" cy="442" r="40"/></clipPath></defs>
<g clip-path="url(#cardclip)"><rect x="0" y="-110" width="{W}" height="110" fill="url(#scan)"><animate attributeName="y" values="-110;{H}" dur="6s" repeatCount="indefinite"/></rect></g>
<g opacity="0">{rise(0.3,6,0.5)}
<text x="36" y="34" font-family="{MONO}" font-size="12.5" letter-spacing="2" fill="{t['faint']}">SYS // SAJID.MAHMUD</text>
<circle cx="998" cy="30" r="4.5" fill="{t['green']}"><animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/></circle>
<text x="1164" y="34" text-anchor="end" font-family="{MONO}" font-size="12.5" letter-spacing="2" fill="{t['faint']}">DHAKA · GMT+6</text></g>''')
    # halftone dotted portrait (Sajid 2026-12-18: dotted professional look, builds up square by square,
    # then melts to reveal the real photo briefly, then the dots return - 16s loop)
    px,py,pw,ph=36,52,380,380
    _ht=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "halftone.json")))
    _N=_ht["n"]; _cell=pw/_N
    def _dotcol(lum):
        if t["text"]=="#E9EFF8":
            if lum<0.22: return "#8A5F14"
            if lum<0.45: return "#C9971F"
            if lum<0.68: return "#EFC33F"
            if lum<0.86: return "#FFD968"
            return "#FFEFC0"
        if lum<0.22: return "#4A3208"
        if lum<0.45: return "#7A5410"
        if lum<0.68: return "#A87B12"
        if lum<0.86: return "#C9971F"
        return "#E3C87E"
    _dots=""
    for _gy in range(_N):
        for _gx in range(_N):
            _lum=_ht["lum"][_gy][_gx]/100.0
            _drive=_lum if t["text"]=="#E9EFF8" else 1-_lum
            _r=0.5+_drive*3.9
            if _r<0.75: continue
            _band=(_gx+_gy)/((_N-1)*2)
            _b=0.025+_band*0.10; _m=0.56+_band*0.07; _rb=0.87+_band*0.05
            _kt=f"0;{_b:.3f};{_b+0.022:.3f};{_m:.3f};{_m+0.028:.3f};{_rb:.3f};{_rb+0.022:.3f};1"
            _cx=px+(_gx+0.5)*_cell; _cy=py+(_gy+0.5)*_cell
            _dots+=f'<circle cx="{_cx:.1f}" cy="{_cy:.1f}" r="0" fill="{_dotcol(_lum)}"><animate attributeName="r" values="0;0;{_r:.2f};{_r:.2f};0;0;{_r:.2f};{_r:.2f}" keyTimes="{_kt}" dur="16s" repeatCount="indefinite"/></circle>'
    s.append(f'''<defs><clipPath id="fullphoto"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="18"/></clipPath>
<linearGradient id="capfade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000000" stop-opacity="0"/><stop offset="1" stop-color="#000000" stop-opacity="0.72"/></linearGradient>
<linearGradient id="photosweep" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.10"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>
<radialGradient id="dotpanel" cx="0.5" cy="0.42" r="0.75"><stop offset="0" stop-color="{t['panel2']}"/><stop offset="1" stop-color="{t['bg2']}"/></radialGradient></defs>
<ellipse cx="{px+pw/2}" cy="{py+ph/2}" rx="230" ry="230" fill="{t['gold']}" opacity="0.07"><animate attributeName="opacity" values="0.05;0.10;0.05" dur="7s" repeatCount="indefinite"/></ellipse>
<g opacity="0">{fade(0.35,0.7)}
<g clip-path="url(#fullphoto)"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="url(#dotpanel)"/>
<image x="{px}" y="{py}" width="{pw}" height="{ph}" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{photo}" xlink:href="data:image/jpeg;base64,{photo}" opacity="0"><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.60;0.65;0.84;0.885;1" dur="16s" repeatCount="indefinite"/></image>
{_dots}
<rect x="{px}" y="{py+ph-92}" width="{pw}" height="92" fill="url(#capfade)"/>
<rect x="{px-140}" y="{py}" width="120" height="{ph}" fill="url(#photosweep)" transform="skewX(-12)"><animate attributeName="x" values="{px-140};{px+pw+60}" dur="9s" begin="3s" repeatCount="indefinite"/></rect></g>
<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="18" fill="none" stroke="url(#goldg)" stroke-width="2.5"/>
<rect x="{px-5}" y="{py-5}" width="{pw+10}" height="{ph+10}" rx="21" fill="none" stroke="{t['gold']}" stroke-width="1.6" stroke-dasharray="90 1420" opacity="0.55"><animate attributeName="stroke-dashoffset" values="0;-1510" dur="12s" repeatCount="indefinite"/></rect>
<rect x="{px+7}" y="{py+7}" width="{pw-14}" height="{ph-14}" rx="13" fill="none" stroke="#FFFFFF" stroke-width="1" opacity="0.35"/>
<path d="M{px+2} {py+34} v-22 a10 10 0 0 1 10 -10 h22" fill="none" stroke="{t['gold']}" stroke-width="3.5" stroke-linecap="round"/>
<path d="M{px+pw-34} {py+2} h22 a10 10 0 0 1 10 10 v22" fill="none" stroke="{t['gold']}" stroke-width="3.5" stroke-linecap="round"/>
<path d="M{px+pw-2} {py+ph-34} v22 a10 10 0 0 1 -10 10 h-22" fill="none" stroke="{t['gold']}" stroke-width="3.5" stroke-linecap="round"/>
<path d="M{px+34} {py+ph-2} h-22 a10 10 0 0 1 -10 -10 v-22" fill="none" stroke="{t['gold']}" stroke-width="3.5" stroke-linecap="round"/>
<text x="{px+22}" y="{py+ph-46}" font-family="{SANS}" font-size="19" font-weight="700" fill="#FFFFFF">Sajid Mahmud</text>
<text x="{px+22}" y="{py+ph-22}" font-family="{MONO}" font-size="11.5" letter-spacing="1.5" fill="#F5D67B">FRONT-END WEB DESIGNER</text></g>''')
    # SM monogram emblem with orbiting skill dots (no second photo)
    cx,cy=432,446
    s.append(f'''<g opacity="0">{fade(1.9,0.6)}
<circle cx="{cx}" cy="{cy}" r="58" fill="{t['panel']}" stroke="{t['stroke']}"/>
<g><animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="30s" repeatCount="indefinite"/>
<circle cx="{cx}" cy="{cy}" r="52" fill="none" stroke="{t['orange']}" stroke-width="2" stroke-dasharray="4 14"/></g>
<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="20s" repeatCount="indefinite"/>
<circle cx="{cx}" cy="{cy}" r="46" fill="none" stroke="{t['gold']}" stroke-width="2.5" stroke-dasharray="10 8"/>
<circle cx="{cx+46}" cy="{cy}" r="5.5" fill="#F97316"/><circle cx="{cx-23}" cy="{cy+40}" r="5" fill="#38BDF8"/><circle cx="{cx-23}" cy="{cy-40}" r="5" fill="#FACC15"/></g>
<circle cx="{cx}" cy="{cy}" r="40" fill="{t['panel2']}" stroke="url(#goldg)" stroke-width="2"/>
<text x="{cx}" y="{cy+12}" text-anchor="middle" font-family="{SANS}" font-size="33" font-weight="800" fill="url(#goldg)">SM</text></g>''')
    s.append(f'<g opacity="0">{rise(2.0,8,0.5)}<text x="{cx}" y="{cy+80}" text-anchor="middle" font-family="{MONO}" font-size="11.5" fill="{t["muted"]}">HTML · CSS · JS</text></g>')
    # name glow + sparkles
    s.append(f'''<defs><radialGradient id="nameglow"><stop offset="0" stop-color="{t['gold']}" stop-opacity="0.20"/><stop offset="1" stop-color="{t['gold']}" stop-opacity="0"/></radialGradient>
<linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.20"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>
<clipPath id="nameclip"><rect x="486" y="80" width="680" height="310"/></clipPath></defs>
<ellipse cx="820" cy="235" rx="380" ry="185" fill="{t['gold']}" opacity="0.07"><animate attributeName="opacity" values="0.05;0.09;0.05" dur="5s" repeatCount="indefinite"/></ellipse>''')
    spark=[(1146,120,6),(1088,352,6),(1158,250,5)]
    for k,(sx2,sy2,sr) in enumerate(spark):
        s.append(f'<path d="M{sx2} {sy2-sr} L{sx2+sr*0.28:.0f} {sy2-sr*0.28:.0f} L{sx2+sr} {sy2} L{sx2+sr*0.28:.0f} {sy2+sr*0.28:.0f} L{sx2} {sy2+sr} L{sx2-sr*0.28:.0f} {sy2+sr*0.28:.0f} L{sx2-sr} {sy2} L{sx2-sr*0.28:.0f} {sy2-sr*0.28:.0f} Z" fill="{t["gold2"]}" opacity="0"><animate attributeName="opacity" values="0;1;0" dur="{2.2+k*0.35:.1f}s" begin="{1.5+k*0.4:.1f}s" repeatCount="indefinite"/></path>')
    # eyebrow + name
    s.append(f'<g opacity="0">{rise(0.5,6,0.5)}<rect x="492" y="60" width="26" height="3" fill="{t["gold"]}"/><text x="528" y="68" font-family="{MONO}" font-size="12.5" letter-spacing="3.5" fill="{t["muted"]}">FRONT-END WEB DESIGNER · DHAKA</text></g>')
    w1,_ = pixel_word(t,"SAJID", 486, 84, 19, 0.7)
    s.append(w1)
    w2,_ = pixel_word(t,"MAHMUD", 486, 238, 19, 1.15, color=t["orange"])
    s.append(w2)
    s.append(f'<g clip-path="url(#nameclip)"><rect x="380" y="70" width="150" height="330" fill="url(#shine)" transform="skewX(-14)" opacity="0"><animate attributeName="x" values="380;1250" dur="7s" begin="3.5s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.06;0.94;1" dur="7s" begin="3.5s" repeatCount="indefinite"/></rect></g>')
    s.append(f'<line x1="492" y1="392" x2="1164" y2="392" stroke="{t["stroke"]}" stroke-width="1.5"/><line x1="492" y1="392" x2="492" y2="392" stroke="{t["gold"]}" stroke-width="2.5"><animate attributeName="x2" values="492;1164" dur="1.6s" begin="2.6s" fill="freeze"/></line>')
    # typing line with rotating phrases
    phrases=[("Front-end web designer — HTML · CSS · JavaScript",1084),("Mobile layout & CSS bug fixes",848),("Responsive landing pages & portfolios",944)]
    cyc=[("1;1;0;0;1","0;0.25;0.33;0.92;1"),("0;0;1;1;0;0","0;0.27;0.35;0.58;0.66;1"),("0;0;1;1;0","0;0.60;0.68;0.92;1")]
    s.append(f'''<defs><clipPath id="typeclip"><rect x="492" y="404" width="0" height="34"><animate attributeName="width" values="0;640" dur="2.0s" begin="1.9s" fill="freeze"/></rect></clipPath></defs>''')
    for k,(txt,curx) in enumerate(phrases):
        vals,kt=cyc[k]
        clip=' clip-path="url(#typeclip)"' if k==0 else ""
        s.append(f'''<g opacity="{"1" if k==0 else "0"}"><animate attributeName="opacity" values="{vals}" keyTimes="{kt}" dur="12s" begin="4.2s" repeatCount="indefinite"/>
<g{clip}><text x="492" y="428" font-family="{MONO}" font-size="20" fill="{t['text']}">{esc(txt)}</text></g>
<rect x="{curx}" y="408" width="11" height="24" fill="{t['gold']}"><animate attributeName="opacity" values="1;0;1" dur="0.9s" repeatCount="indefinite"/></rect></g>''')
    s.append(f'<rect x="492" y="408" width="11" height="24" fill="{t["gold"]}"><animate attributeName="x" values="492;1084" dur="2.0s" begin="1.9s" fill="freeze"/><animate attributeName="opacity" values="1;1;0" keyTimes="0;0.95;1" dur="2.3s" begin="1.9s" fill="freeze"/></rect>')
    s.append(f'<g opacity="0">{rise(3.2,10,0.6)}<text x="492" y="462" font-family="{SANS}" font-size="17" fill="{t["muted"]}">I fix broken mobile layouts and build responsive landing pages.</text></g>')
    c1,wc1 = chip(t, 492, 482, "Dhaka, Bangladesh · GMT+6", 3.5)
    c2,wc2 = chip(t, 492+wc1+12, 482, "Open to work", 3.65, dot=t["green"])
    s.append(c1); s.append(c2)
    # big CTA pill inside the hero (visual; the clickable link lives in the CTA card + badges below)
    s.append(f'''<g opacity="0">{rise(3.8,10,0.55)}
<defs><clipPath id="pillclip"><rect x="492" y="526" width="330" height="48" rx="24"/></clipPath></defs>
<rect x="495" y="531" width="330" height="48" rx="24" fill="#000000" opacity="0.20"/>
<rect x="492" y="526" width="330" height="48" rx="24" fill="url(#goldg)"/>
<g clip-path="url(#pillclip)"><rect x="380" y="526" width="80" height="48" fill="#FFFFFF" opacity="0.22" transform="skewX(-16)"><animate attributeName="x" values="380;860" dur="5.5s" begin="4.4s" repeatCount="indefinite"/></rect></g>
<text x="657" y="557" text-anchor="middle" font-family="{SANS}" font-size="18" font-weight="700" fill="#1A1405">Message me on Fiverr</text>
<rect x="836" y="526" width="252" height="48" rx="24" fill="none" stroke="{t['gold']}" stroke-width="2"/>
<text x="962" y="557" text-anchor="middle" font-family="{MONO}" font-size="15.5" fill="{t['text']}">146 live demos</text></g>''')
    # quick-stats strip
    strip=[("146","DEMOS"),("465","CONTRIB"),("401","COMMITS"),("11","REPOS"),("8","FOLLOWERS"),("3","STARS")]
    sx=492
    for k,(num,lab) in enumerate(strip):
        x=sx+k*114
        val=int(num); steps=[0, round(val*0.35), round(val*0.7), val]; cnt=""
        for si,sv in enumerate(steps):
            if si==len(steps)-1:
                cnt+=f'<text x="{x+12}" y="610" font-family="{MONO}" font-size="21" font-weight="700" fill="url(#goldg)" opacity="0"><animate attributeName="opacity" values="0;1" dur="0.35s" begin="{3.9+k*0.15+si*0.45:.2f}s" fill="freeze"/>{sv}</text>'
            else:
                cnt+=f'<text x="{x+12}" y="610" font-family="{MONO}" font-size="21" font-weight="700" fill="url(#goldg)" opacity="0"><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.2;0.85;1" dur="0.45s" begin="{3.9+k*0.15+si*0.45:.2f}s" fill="freeze"/>{sv}</text>'
        s.append(f'''<g opacity="0">{rise(3.9+k*0.15,10,0.5)}
<line x1="{x}" y1="592" x2="{x}" y2="626" stroke="{t['gold']}" stroke-width="2.5"/>
{cnt}
<text x="{x+12}" y="628" font-family="{MONO}" font-size="10.5" letter-spacing="1.5" fill="{t['muted']}">{lab}</text></g>''')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

# ---------- about / git log ----------
def build_about(t, name):
    W,H=1200,380
    rows=[
      ("7657b1e","(HEAD → main) 146 live practice demos published","today"),
      ("7175478","refreshed every demo screenshot — current live designs","this week"),
      ("48543a8","built animated profile cards that build themselves","this week"),
      ("js-book","learning JavaScript — জাদুর শহর JS, chapter by chapter","in progress"),
      ("init","init: started learning HTML/CSS, Dhaka","Mar 2025"),
    ]
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">', bg(t,W,H)]
    s.append(head(t,36,46,"about  git log --graph",num="01"))
    y0=86; dy=56
    total=dy*(len(rows)-1)
    s.append(f'<line x1="52" y1="{y0}" x2="52" y2="{y0+total}" stroke="{t["gold"]}" stroke-width="2.5" stroke-dasharray="{total}" stroke-dashoffset="{total}"><animate attributeName="stroke-dashoffset" values="{total};0" dur="1.4s" begin="0.4s" fill="freeze"/></line>')
    s.append(f'<rect x="36" y="{y0-22}" width="1128" height="34" rx="8" fill="{t["gold"]}" opacity="0.05"><animate attributeName="y" values="{y0-22};{y0+total-12};{y0-22}" dur="12s" begin="2.4s" repeatCount="indefinite"/></rect>')
    for k,(h,msg,when) in enumerate(rows):
        y=y0+k*dy; b=0.5+k*0.28
        s.append(f'''<g opacity="0">{rise(b,10,0.55)}
<rect x="45" y="{y-7}" width="14" height="14" rx="3" fill="{t['gold']}"><animate attributeName="opacity" values="1;0.62;1" dur="3.6s" begin="{b+1.4:.2f}s" repeatCount="indefinite"/></rect>
<text x="78" y="{y+5}" font-family="{MONO}" font-size="16.5" font-weight="700" fill="{t['gold']}">{h}</text>
<text x="212" y="{y+5}" font-family="{MONO}" font-size="16.5" fill="{t['text']}">{esc(msg)}</text>
<text x="1164" y="{y+5}" text-anchor="end" font-family="{MONO}" font-size="14" fill="{t['faint']}">{when}</text></g>''')
    s.append(f'<rect x="1086" y="{y0+total-14}" width="10" height="20" fill="{t["gold"]}"><animate attributeName="opacity" values="1;0;1" dur="0.9s" begin="2.2s" repeatCount="indefinite"/></rect>')
    s.append(f'<g opacity="0">{rise(2.2,8,0.5)}<text x="52" y="{H-24}" font-family="{MONO}" font-size="13.5" fill="{t["muted"]}">Every demo is live — open any of them on your phone to check my work.</text></g>')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

# ---------- stack ----------
def build_stack(t, name):
    W,H=1200,430
    tiles=[
      ("html5","HTML5","#E34F26"),("css3","CSS3","#1572B6"),("js","JavaScript","#E8C51C"),
      ("git","Git","#F05033"),("github","GitHub","#8B949E"),("vscode","VS Code","#2FA8E0"),
      ("ps","Photoshop","#31A8FF"),("resp","Responsive Design","#FF8A3D"),("bs","Bootstrap","#7952B3"),
    ]
    def icon(kind, cx, cy, col):
        # simple brand-style glyphs drawn as SVG shapes (not letter-only tiles)
        if kind=="html5": return (f'<path d="M{cx-17} {cy-19} h34 l-3 30 l-14 5 l-14 -5 z" fill="#E34F26"/>'
            f'<path d="M{cx} {cy-19} h17 l-3 30 l-14 5 z" fill="#F06529"/>'
            f'<text x="{cx}" y="{cy+9}" text-anchor="middle" font-family="{SANS}" font-size="24" font-weight="800" fill="#FFFFFF">5</text>')
        if kind=="css3": return (f'<path d="M{cx-17} {cy-19} h34 l-3 30 l-14 5 l-14 -5 z" fill="#1572B6"/>'
            f'<path d="M{cx} {cy-19} h17 l-3 30 l-14 5 z" fill="#33A9DC"/>'
            f'<text x="{cx}" y="{cy+9}" text-anchor="middle" font-family="{SANS}" font-size="24" font-weight="800" fill="#FFFFFF">3</text>')
        if kind=="js": return (f'<rect x="{cx-17}" y="{cy-17}" width="34" height="34" rx="4" fill="#F7DF1E"/>'
            f'<text x="{cx+13}" y="{cy+13}" text-anchor="end" font-family="{SANS}" font-size="17" font-weight="800" fill="#000000">JS</text>')
        if kind=="git": return (f'<rect x="{cx-15}" y="{cy-15}" width="30" height="30" rx="5" fill="#F05033" transform="rotate(45 {cx} {cy})"/>'
            f'<g stroke="#FFFFFF" stroke-width="2.6" fill="none"><path d="M{cx-6} {cy+9} V{cy-9} M{cx-6} {cy-2} C{cx-6} {cy+4} {cx+8} {cy+2} {cx+8} {cy-6}"/></g>'
            f'<circle cx="{cx-6}" cy="{cy+10}" r="3.4" fill="#FFFFFF"/><circle cx="{cx-6}" cy="{cy-10}" r="3.4" fill="#FFFFFF"/><circle cx="{cx+8}" cy="{cy-7}" r="3.4" fill="#FFFFFF"/>')
        if kind=="github": return (f'<circle cx="{cx}" cy="{cy}" r="18" fill="{t["panel2"]}" stroke="{t["text"]}" stroke-width="2"/>'
            f'<path d="M{cx-9} {cy-9} l-2 -6 l7 3 M{cx+9} {cy-9} l2 -6 l-7 3" fill="none" stroke="{t["text"]}" stroke-width="2.4" stroke-linecap="round"/>'
            f'<circle cx="{cx-5.5}" cy="{cy-1}" r="1.8" fill="{t["text"]}"/><circle cx="{cx+5.5}" cy="{cy-1}" r="1.8" fill="{t["text"]}"/>'
            f'<path d="M{cx-10} {cy+9} q3 4 6 1 M{cx+10} {cy+9} q-3 4 -6 1 M{cx} {cy+12} v-3" fill="none" stroke="{t["text"]}" stroke-width="2.2" stroke-linecap="round"/>')
        if kind=="vscode": return (f'<path d="M{cx-15} {cy-14} l13 7 v14 l-13 7 z" fill="#007ACC"/>'
            f'<path d="M{cx-2} {cy-7} l14 -9 v32 l-14 -9 z" fill="#1F9CF0"/>'
            f'<path d="M{cx-15} {cy-14} l13 7 v14 l-13 7 z" fill="none" stroke="#0B5FA5" stroke-width="1.6"/>')
        if kind=="bs": return (f'<rect x="{cx-17}" y="{cy-17}" width="34" height="34" rx="7" fill="#7952B3"/>'
            f'<text x="{cx}" y="{cy+8}" text-anchor="middle" font-family="{SANS}" font-size="21" font-weight="800" fill="#FFFFFF">B</text>')
        if kind=="ps": return (f'<rect x="{cx-17}" y="{cy-17}" width="34" height="34" rx="5" fill="#001E36" stroke="#31A8FF" stroke-width="2"/>'
            f'<text x="{cx}" y="{cy+7}" text-anchor="middle" font-family="{SANS}" font-size="19" font-weight="700" fill="#31A8FF">Ps</text>')
        return (f'<g fill="none" stroke="{col}" stroke-width="3"><rect x="{cx-20}" y="{cy-13}" width="26" height="20" rx="3"/><line x1="{cx-14}" y1="{cy+12}" x2="{cx}" y2="{cy+12}"/>'
            f'<rect x="{cx+9}" y="{cy-8}" width="12" height="22" rx="3"/><line x1="{cx+13}" y1="{cy+9}" x2="{cx+17}" y2="{cy+9}"/></g>')
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">', bg(t,W,H)]
    s.append(head(t,36,46,"stack  ls ~/stack | wc -l  9",num="03"))
    tw,th,gap=362,96,20; x0,y0=36,72
    for k,(glyph,label,col) in enumerate(tiles):
        x=x0+(k%3)*(tw+gap); y=y0+(k//3)*(th+gap); b=0.35+k*0.13
        s.append(f'''<g opacity="0">{rise(b,16,0.55)}
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -3;0 0" dur="{5+k*0.3:.1f}s" begin="{b+0.6:.2f}s" repeatCount="indefinite"/>
<rect x="{x}" y="{y}" width="{tw}" height="{th}" rx="14" fill="{t['panel']}" stroke="{t['stroke']}"/>
<rect x="{x}" y="{y}" width="{tw}" height="5" rx="2.5" fill="{col}"/>
<defs><clipPath id="tile{k}"><rect x="{x}" y="{y}" width="{tw}" height="{th}" rx="14"/></clipPath></defs>
<g clip-path="url(#tile{k})"><rect x="{x-70}" y="{y}" width="56" height="{th}" fill="#FFFFFF" opacity="0.05" transform="skewX(-14)"><animate attributeName="x" values="{x-70};{x+tw+30}" dur="6.5s" begin="{b+1.6:.2f}s" repeatCount="indefinite"/></rect></g>
<circle cx="{x+tw/2}" cy="{y+40}" r="27" fill="{col}" opacity="0.10"><animate attributeName="r" values="25;29;25" dur="{4+k*0.2:.1f}s" repeatCount="indefinite"/></circle>
{icon(glyph, x+tw/2, y+40, col)}
<text x="{x+tw/2}" y="{y+80}" text-anchor="middle" font-family="{SANS}" font-size="16" font-weight="600" fill="{t['text']}">{esc(label)}</text></g></g>''')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

# ---------- stats ----------
def build_stats(t, name):
    W,H=1200,440
    s=[f'<svg width="{W}" height="{H}" viewBox="0 {W} {H}" xmlns="http://www.w3.org/2000/svg">', bg(t,W,H)]
    s.append(head(t,36,46,"what I have built  ·  146 demos by type",num="05"))
    # real category counts from the portfolio-demos README table (142 demos, counted 2026-12-18)
    cats=[("Landing pages",51,"#F5C542"),("Components & interactions",30,"#FF8A3D"),("Page designs & tools",26,"#E34F26"),("Shops & commerce",24,"#3FB950"),("Portfolios & personal",11,"#22D3EE")]
    total=sum(v for _,v,_ in cats)
    x0,y0,bw=56,104,640
    s.append(f'<defs><clipPath id="catclip"><rect x="{x0}" y="{y0-10}" width="{bw}" height="290"/></clipPath><linearGradient id="catshine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.14"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient></defs>')
    for k,(label,val,col) in enumerate(cats):
        y=y0+k*46; b=0.4+k*0.16
        wdt=bw*val/51.0
        s.append(f'''<g opacity="0">{rise(b,8,0.5)}
<text x="{x0}" y="{y+4}" font-family="{MONO}" font-size="14.5" fill="{t['text']}">{esc(label)}</text>
<text x="{x0+bw}" y="{y+4}" text-anchor="end" font-family="{MONO}" font-size="14.5" font-weight="700" fill="{t['gold']}">{val} · {round(val/total*100)}%</text>
<rect x="{x0}" y="{y+12}" width="{bw}" height="14" rx="7" fill="{t['bar_track']}"/>
<rect x="{x0}" y="{y+12}" width="0" height="14" rx="7" fill="{col}"><animate attributeName="width" values="0;{wdt:.0f}" dur="1.1s" begin="{b+0.15:.2f}s" fill="freeze"/></rect></g>''')
    s.append(f'<g clip-path="url(#catclip)"><rect x="{x0-160}" y="{y0-10}" width="140" height="290" fill="url(#catshine)" transform="skewX(-12)"><animate attributeName="x" values="{x0-160};{x0+bw+40}" dur="7s" begin="2.8s" repeatCount="indefinite"/></rect></g>')
    s.append(f'<g opacity="0">{rise(1.6,8,0.5)}<text x="{x0}" y="{y0+5*46+16}" font-family="{MONO}" font-size="12.5" fill="{t["faint"]}">counted from the demo list in my portfolio-demos repo · every demo opens live</text></g>')
    # right: the numbers behind the work (small, honest, no repetition of the hero strip)
    rx=756
    s.append(f'<g opacity="0">{rise(0.5,8,0.5)}<text x="{rx}" y="104" font-family="{MONO}" font-size="16" font-weight="700" fill="{t["gold"]}">by the numbers</text></g>')
    nums=[("146","live practice demos"),("11","public repos"),("4","Fiverr gigs live"),("7","freelance platforms"),("46","JS chapters learning")]
    for k,(num,label) in enumerate(nums):
        y=140+k*54; b=0.6+k*0.15
        steps=[0, round(int(num)*0.4), round(int(num)*0.75), int(num)]
        cnt=""
        for si,sv in enumerate(steps):
            if si==len(steps)-1:
                cnt+=f'<text x="{rx+8}" y="{y}" font-family="{MONO}" font-size="26" font-weight="700" fill="url(#goldg)" opacity="0"><animate attributeName="opacity" values="0;1" dur="0.35s" begin="{b+si*0.45:.2f}s" fill="freeze"/>{sv}</text>'
            else:
                cnt+=f'<text x="{rx+8}" y="{y}" font-family="{MONO}" font-size="26" font-weight="700" fill="url(#goldg)" opacity="0"><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.2;0.85;1" dur="0.45s" begin="{b+si*0.45:.2f}s" fill="freeze"/>{sv}</text>'
        s.append(f'''<g opacity="0">{rise(b,8,0.5)}
<rect x="{rx}" y="{y-26}" width="388" height="44" rx="10" fill="{t['panel']}" stroke="{t['stroke']}"/>
{cnt}
<text x="{rx+96}" y="{y}" font-family="{MONO}" font-size="14.5" fill="{t['muted']}">{label}</text></g>''')
    s.append(f'<g opacity="0">{rise(2.0,8,0.5)}<text x="{rx}" y="424" font-family="{MONO}" font-size="12.5" fill="{t["faint"]}">practice work, practiced in the open</text></g>')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

# ---------- milestones ----------
def trophy(t, cx, cy, scale, begin):
    cid=f"cup{cx}"
    return f'''<g opacity="0">{rise(begin,18,0.6)}
<g transform="translate({cx},{cy}) scale({scale})">
<clipPath id="{cid}"><path d="M-34 -44 h68 v16 c0 26 -15 42 -34 42 c-19 0 -34 -16 -34 -42 z"/></clipPath>
<path d="M-34 -44 h68 v16 c0 26 -15 42 -34 42 c-19 0 -34 -16 -34 -42 z" fill="url(#goldg)"/>
<path d="M-34 -38 c-20 -2 -26 20 -6 28" fill="none" stroke="{t['gold']}" stroke-width="6"/>
<path d="M34 -38 c20 -2 26 20 6 28" fill="none" stroke="{t['gold']}" stroke-width="6"/>
<rect x="-6" y="14" width="12" height="16" fill="{t['gold']}"/>
<rect x="-22" y="30" width="44" height="9" rx="3" fill="{t['gold']}"/>
<path d="M0 -34 l5 10 11 1.6 -8 7.8 1.9 11 -9.9 -5.2 -9.9 5.2 1.9 -11 -8 -7.8 11 -1.6 z" fill="{t['panel2']}"/>
<g clip-path="url(#{cid})"><rect x="-40" y="-50" width="14" height="92" fill="#FFFFFF" opacity="0.22" transform="rotate(18)"><animateTransform attributeName="transform" type="translate" values="-30 0;90 0" dur="2.6s" begin="{begin+0.8}s" repeatCount="indefinite"/></rect></g>
</g></g>'''

def build_milestones(t, name):
    W,H=1200,364
    # level = my own milestone tiers (not external ranks): demos Lv5, repos Lv3, gigs Lv2, JS Lv4
    items=[("146","Live Demos","all open on your phone",5),("11","Public Repos","code you can read",3),
           ("4","Fiverr Gigs","fixes · landing · portfolio",2),("46","JS Chapters","learning, chapter by chapter",4)]
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">', bg(t,W,H)]
    s.append(head(t,36,46,"milestones",num="11"))
    for k,(num,label,sub,lvl) in enumerate(items):
        cx=180+k*280
        s.append(f'<circle cx="{cx}" cy="150" r="62" fill="{t["gold"]}" opacity="0.10"><animate attributeName="r" values="58;66;58" dur="5.5s" begin="{k*0.4:.1f}s" repeatCount="indefinite"/></circle>')
        s.append(trophy(t,cx,150,1.05,0.4+k*0.22))
        segs=""
        for q in range(5):
            fill = "url(#goldg)" if q < lvl else t["bar_track"]
            segs += f'<rect x="{cx-52+q*22}" y="296" width="17" height="9" rx="4.5" fill="{fill}" opacity="0"><animate attributeName="opacity" values="0;1" dur="0.3s" begin="{1.1+k*0.22+q*0.12:.2f}s" fill="freeze"/></rect>'
        segs += f'<defs><clipPath id="lvlclip{k}"><rect x="{cx-52}" y="296" width="{lvl*22-5}" height="9" rx="4.5"/></clipPath></defs><g clip-path="url(#lvlclip{k})"><rect x="{cx-80}" y="296" width="26" height="9" fill="#FFFFFF" opacity="0.35" transform="skewX(-16)"><animate attributeName="x" values="{cx-80};{cx+60}" dur="3.4s" begin="{2.2+k*0.5:.1f}s" repeatCount="indefinite"/></rect></g>'
        s.append(f'''<g opacity="0">{rise(0.7+k*0.22,10,0.5)}
<text x="{cx}" y="238" text-anchor="middle" font-family="{MONO}" font-size="27" font-weight="700" fill="url(#goldg)">{num}</text>
<rect x="{cx-22}" y="246" width="0" height="2.5" rx="1.25" fill="url(#goldg)"><animate attributeName="width" values="0;44" dur="0.9s" begin="{0.9+k*0.22:.2f}s" fill="freeze"/></rect>
<text x="{cx}" y="268" text-anchor="middle" font-family="{SANS}" font-size="16.5" font-weight="600" fill="{t['text']}">{label}</text>
<text x="{cx}" y="290" text-anchor="middle" font-family="{MONO}" font-size="12.5" fill="{t['muted']}">{sub}</text>
{segs}
<text x="{cx}" y="326" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{t['gold']}">LVL {lvl} / 5</text></g>''')
    s.append(f'<g opacity="0">{rise(2.2,8,0.5)}<text x="52" y="{H-16}" font-family="{MONO}" font-size="12.5" fill="{t["faint"]}">levels are my own milestone tiers from the real numbers above — no external rank service</text></g>')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

# ---------- projects ----------
def build_projects(t, name):
    W,H=1200,648
    thumbs={}
    for f in ["bug-fix-case-study-desktop","agency-landing-desktop","dhaka-adda-cafe-desktop","bmi-calculator-desktop"]:
        thumbs[f]=open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "thumbs", f"{f}.b64")).read().strip()
    # newest first (creation dates from portfolio-demos commit history)
    # language + topics are the real portfolio-demos repo data (HTML; css/html/javascript/landing-page/portfolio/responsive-design)
    projs=[
      ("Bug Fix Case Study","Before/after mobile fixes with screenshots","sajidmahmud24k-ai.github.io/portfolio-demos","bug-fix-case-study-desktop","#E34F26","Dec 15, 2026",True,"HTML",["css","responsive-design"]),
      ("Nova Studio Agency","Agency landing page — responsive sections","sajidmahmud24k-ai.github.io/portfolio-demos","agency-landing-desktop","#E34F26","Dec 15, 2026",True,"HTML",["landing-page","responsive-design"]),
      ("Dhaka Adda Café","Café landing page with menu and booking","sajidmahmud24k-ai.github.io/portfolio-demos","dhaka-adda-cafe-desktop","#E34F26","Dec 15, 2026",True,"HTML",["landing-page","portfolio"]),
      ("BMI Calculator","Health calculator with instant results","sajidmahmud24k-ai.github.io/portfolio-demos","bmi-calculator-desktop","#E8C51C","Dec 12, 2026",False,"JavaScript",["javascript","html"]),
    ]
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">', bg(t,W,H)]
    s.append(head(t,36,46,"projects — newest first",num="12"))
    cw,ch,gap=552,262,24; x0,y0=36,72
    import datetime as _dt
    _today=_dt.date.today()
    for k,(nm,desc,url,thumb,col,date,isnew,lang,tags) in enumerate(projs):
        x=x0+(k%2)*(cw+gap); y=y0+(k//2)*(ch+gap); b=0.4+k*0.38
        # NEW badge expires by itself 30 days after the work date (daily rebuild keeps this current)
        try: isnew=(_today-_dt.datetime.strptime(date,"%b %d, %Y").date()).days<=30
        except Exception: pass
        newbadge=(f'<rect x="{x+16}" y="{y+42}" width="52" height="22" rx="11" fill="url(#goldg)"/>'
                  f'<text x="{x+42}" y="{y+57}" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="700" fill="#1A1405">NEW</text>') if isnew else ""
        wipe=""
        if k==0:
            wipe=f'''<defs><clipPath id="wipeclip"><rect x="{x}" y="{y+30}" width="0" height="132"><animate attributeName="width" values="0;{cw};{cw};0" keyTimes="0;0.42;0.58;1" dur="11s" begin="2.5s" repeatCount="indefinite"/></rect></clipPath></defs>
<g clip-path="url(#wipeclip)"><rect x="{x}" y="{y+30}" width="{cw}" height="132" fill="#0B1220" opacity="0.45"/>
<rect x="{x+16}" y="{y+128}" width="74" height="22" rx="11" fill="#000000" opacity="0.55"/>
<text x="{x+53}" y="{y+143}" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="#FFFFFF">BEFORE</text></g>
<rect x="{x-2}" y="{y+30}" width="4" height="132" fill="url(#goldg)"><animate attributeName="x" values="{x-2};{x+cw-2};{x+cw-2};{x-2}" keyTimes="0;0.42;0.58;1" dur="11s" begin="2.5s" repeatCount="indefinite"/></rect>
<circle cx="{x}" cy="{y+96}" r="11" fill="url(#goldg)" stroke="#1A1405" stroke-width="1.5"><animate attributeName="cx" values="{x};{x+cw};{x+cw};{x}" keyTimes="0;0.42;0.58;1" dur="11s" begin="2.5s" repeatCount="indefinite"/></circle>
<path d="M{x-4} {y+92} l-4 4 l4 4 M{x+4} {y+92} l4 4 l-4 4" fill="none" stroke="#1A1405" stroke-width="2" stroke-linecap="round"><animateTransform attributeName="transform" type="translate" values="0 0;{cw} 0;{cw} 0;0 0" keyTimes="0;0.42;0.58;1" dur="11s" begin="2.5s" repeatCount="indefinite"/></path>
<rect x="{x+cw-90}" y="{y+128}" width="74" height="22" rx="11" fill="url(#goldg)"/>
<text x="{x+cw-53}" y="{y+143}" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="#1A1405">AFTER</text>'''
        tagchips=""; tx=x+150
        for tg in tags:
            tw2=22+len(tg)*7.4
            tagchips+=f'<rect x="{tx:.0f}" y="{y+228}" width="{tw2:.0f}" height="24" rx="12" fill="{t["chip"]}" stroke="{t["stroke"]}"/><text x="{tx+tw2/2:.0f}" y="{y+244}" text-anchor="middle" font-family="{MONO}" font-size="11.5" fill="{t["muted"]}">{tg}</text>'
            tx+=tw2+10
        s.append(f'''<defs><clipPath id="pclip{k}"><rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="14"/></clipPath></defs>
<g opacity="0">{rise(b,16,0.55)}
<rect x="{x+3}" y="{y+7}" width="{cw}" height="{ch}" rx="14" fill="#000000" opacity="0.18"/>
<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="14" fill="{t['panel']}" stroke="{t['stroke']}"/>
<g clip-path="url(#pclip{k})">
<image x="{x}" y="{y+30}" width="{cw}" height="132" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{thumbs[thumb]}" xlink:href="data:image/jpeg;base64,{thumbs[thumb]}"><animate attributeName="width" values="{cw};{cw+36};{cw}" dur="15s" begin="{b:.2f}s" repeatCount="indefinite"/><animate attributeName="height" values="132;141;132" dur="15s" begin="{b:.2f}s" repeatCount="indefinite"/><animate attributeName="x" values="{x};{x-18};{x}" dur="15s" begin="{b:.2f}s" repeatCount="indefinite"/><animate attributeName="y" values="{y+30};{y+25};{y+30}" dur="15s" begin="{b:.2f}s" repeatCount="indefinite"/></image>
<rect x="{x-160}" y="{y+30}" width="130" height="132" fill="#FFFFFF" opacity="0.07" transform="skewX(-14)"><animate attributeName="x" values="{x-160};{x+cw+40}" dur="6.5s" begin="{b+2.2:.2f}s" repeatCount="indefinite"/></rect>
</g>
{wipe}
<rect x="{x}" y="{y}" width="{cw}" height="30" rx="14" fill="{t['panel2']}"/>
<circle cx="{x+20}" cy="{y+15}" r="5" fill="#FF5F57"/><circle cx="{x+38}" cy="{y+15}" r="5" fill="#FEBC2E"/><circle cx="{x+56}" cy="{y+15}" r="5" fill="#28C840"/>
<text x="{x+74}" y="{y+20}" font-family="{MONO}" font-size="11.5" fill="{t['faint']}">{url}</text>
{newbadge}
<text x="{x+20}" y="{y+192}" font-family="{MONO}" font-size="18" font-weight="700" fill="{t['gold']}">{nm}</text>
<text x="{x+20+len(nm)*11.4+14:.0f}" y="{y+192}" font-family="{MONO}" font-size="11.5" fill="{t['faint']}">{date}</text>
<rect x="{x+cw-86}" y="{y+174}" width="66" height="24" rx="12" fill="{t['green']}" opacity="0.16"/>
<circle cx="{x+cw-70}" cy="{y+186}" r="4" fill="{t['green']}"><animate attributeName="opacity" values="1;0.3;1" dur="1.6s" repeatCount="indefinite"/></circle>
<text x="{x+cw-60}" y="{y+191}" font-family="{MONO}" font-size="12" font-weight="700" fill="{t['green']}">LIVE</text>
<text x="{x+20}" y="{y+216}" font-family="{SANS}" font-size="14.5" fill="{t['text']}">{esc(desc)}</text>
<circle cx="{x+26}" cy="{y+240}" r="6" fill="{col}"/>
<text x="{x+40}" y="{y+245}" font-family="{MONO}" font-size="13" fill="{t['text']}">{lang}</text>
{tagchips}
</g>''')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

# ---------- footer ----------
def build_footer(t, name):
    W,H=1200,200
    s=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">', bg(t,W,H)]
    s.append(f'''<defs><clipPath id="fclip1"><rect x="36" y="38" width="0" height="28"><animate attributeName="width" values="0;300" dur="1.1s" begin="0.3s" fill="freeze"/></rect></clipPath>
<clipPath id="fclip2"><rect x="36" y="74" width="0" height="24"><animate attributeName="width" values="0;900" dur="1.8s" begin="1.5s" fill="freeze"/></rect></clipPath></defs>
<g clip-path="url(#fclip1)"><text x="36" y="58" font-family="{MONO}" font-size="19" fill="{t['text']}">$ git push origin main</text></g><rect x="302" y="42" width="10" height="20" fill="{t['gold']}" opacity="0"><animate attributeName="opacity" values="0;0;1;0;1;0" keyTimes="0;0.08;0.1;0.55;0.6;1" dur="2.2s" repeatCount="indefinite"/></rect>
<rect x="36" y="42" width="10" height="20" fill="{t['gold']}"><animate attributeName="x" values="36;326" dur="1.1s" begin="0.3s" fill="freeze"/><animate attributeName="opacity" values="1;1;0" keyTimes="0;0.9;1" dur="1.4s" begin="0.3s" fill="freeze"/></rect>
<g clip-path="url(#fclip2)"><text x="36" y="92" font-family="{MONO}" font-size="15" fill="{t['muted']}">Writing objects: 100% — thanks for stopping by. Let's build something clean &amp; fast.</text></g>
<rect x="36" y="76" width="9" height="18" fill="{t['gold']}"><animate attributeName="x" values="36;896" dur="1.8s" begin="1.5s" fill="freeze"/><animate attributeName="opacity" values="1;0;1" dur="0.9s" begin="3.4s" repeatCount="indefinite"/></rect>''')
    for q in range(56):
        s.append(f'<rect x="{36+q*20}" y="118" width="15" height="15" rx="3.5" fill="{t["shades"][3+q%3]}" opacity="0.35"><animate attributeName="opacity" values="0.35;0.85;0.35" dur="4.2s" begin="{q*0.05:.2f}s" repeatCount="indefinite"/></rect>')
    s.append(f'<g opacity="0">{rise(0.9,8,0.5)}<text x="36" y="172" font-family="{MONO}" font-size="13.5" fill="{t["faint"]}">Dhaka, Bangladesh (GMT+6) · I reply within a few hours</text></g>')
    s.append(f'''<g opacity="0">{rise(1.2,8,0.5)}
<text x="1164" y="168" text-anchor="end" font-family="{SANS}" font-size="15" font-weight="600" fill="{t['muted']}">Designed &amp; built by <tspan fill="{t['gold2']}" font-weight="800">Sajid Mahmud</tspan></text>
<path d="M876 178 q70 6 144 0 t144 0" fill="none" stroke="url(#goldg)" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="300" stroke-dashoffset="300"><animate attributeName="stroke-dashoffset" values="300;0;0;300" keyTimes="0;0.35;0.8;1" dur="7s" begin="1.6s" repeatCount="indefinite"/></path></g>''')
    s.append('</svg>')
    open(os.path.join(OUT,name),"w").write("".join(s))

for theme,t in THEMES.items():
    suf = "" if theme=="dark" else "-light"
    build_hero(t, f"hero{suf}.svg")
    build_about(t, f"about{suf}.svg")
    build_stack(t, f"stack{suf}.svg")
    build_stats(t, f"stats{suf}.svg")
    build_milestones(t, f"milestones{suf}.svg")
    build_projects(t, f"projects{suf}.svg")
    build_footer(t, f"footer{suf}.svg")
print("done", sorted(os.listdir(OUT)))
