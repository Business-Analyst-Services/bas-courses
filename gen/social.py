import re, cairosvg, sys
sys.argv=['x']
import importlib.util
spec=importlib.util.spec_from_file_location("b","build.py"); 
src=open("build.py").read()
# load data without writing files: exec up to the build loop
g={}
exec(src.split("\nfor c in C:")[0] if "\nfor c in C:" in src else src, g)
import vis
C,DATES,E=g["C"],g["DATES"],g["E"]
NAVY,TEAL,CORAL="#17305a","#5cbfa5","#dc6a54"
def inner(svg):
    m=re.search(r'<svg[^>]*>(.*)</svg>',svg,re.S); return m.group(1)
def wrap(text,n):
    out,line=[], ""
    for w in text.split():
        if len(line)+len(w)+1>n and line: out.append(line); line=w
        else: line=(line+" "+w).strip()
    out.append(line); return out
def fix8(s):  # cairosvg lacks 8-digit hex
    def r(m):
        h=m.group(1); a=int(h[6:],16)/255
        return f'{m.group(0)[0:0]}#{h[:6]}" fill-opacity="{a:.2f}'
    return re.sub(r'#([0-9a-fA-F]{8})(?=")',lambda m:"#"+m.group(1)[:6],s)
for c in C:
    bg=NAVY if c["hero"]=="navy" else TEAL
    fg="#fff" if bg==NAVY else NAVY
    acc=TEAL if bg==NAVY else "#fff"
    cov=fix8(inner(vis.cover(c["slug"],c["short"],c["corners"])))
    first=DATES[c["slug"]][0]; price=first[2]
    sub=f'{c["len"]} · Live online · From A${price:,} in January'
    # landscape 1200x630
    h=wrap(c["h1"],18); fs,lh=70,78
    if len(h)>3: h=wrap(c["h1"],23); fs,lh=56,62
    tl="".join(f'<text x="70" y="{220+i*lh}" font-size="{fs}" font-weight="800" font-family="Archivo" fill="{fg}">{E(t)}</text>' for i,t in enumerate(h))
    y2=220+len(h)*lh+10
    subl="".join(f'<text x="70" y="{y2+20+i*34}" font-size="26" font-family="Inter" fill="{fg}">{E(t)}</text>' for i,t in enumerate(wrap(sub,44)))
    land=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="{bg}"/>
<rect x="70" y="80" width="56" height="8" fill="{CORAL}"/><text x="70" y="140" font-size="30" font-weight="700" font-family="Archivo" fill="{acc}">{E(c["name"])}</text>{tl}
{subl}
<text x="70" y="575" font-size="22" font-weight="700" font-family="Archivo" fill="{fg}">Business Analyst Services · guide.business-analyst.services</text>
<g transform="translate(800,95) scale(0.97)">{cov}</g></svg>'''
    cairosvg.svg2png(bytestring=land.encode(),write_to=f"../bas-guide/og/{c['slug']}.png",output_width=1200,output_height=630)
    # square 1200x1200
    h=wrap(c["h1"],24)
    tl="".join(f'<text x="80" y="{215+i*84}" font-size="76" font-weight="800" font-family="Archivo" fill="{fg}">{E(t)}</text>' for i,t in enumerate(h))
    y2=215+len(h)*84
    sc=min(1.4,(1080-(y2+50))/452)
    sq=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1200" viewBox="0 0 1200 1200"><rect width="1200" height="1200" fill="{bg}"/>
<rect x="80" y="70" width="56" height="8" fill="{CORAL}"/><text x="80" y="128" font-size="32" font-weight="700" font-family="Archivo" fill="{acc}">{E(c["name"])}</text>{tl}
<text x="80" y="{y2+10}" font-size="28" font-family="Inter" fill="{fg}">{E(sub)}</text>
<g transform="translate({(1200-352*sc)/2:.0f},{y2+50}) scale({sc:.3f})">{cov}</g>
<rect x="0" y="1110" width="1200" height="90" fill="{NAVY if bg==TEAL else '#0f2343'}"/><text x="80" y="1166" font-size="26" font-weight="700" font-family="Archivo" fill="#fff">Business Analyst Services · Book at guide.business-analyst.services</text></svg>'''
    cairosvg.svg2png(bytestring=sq.encode(),write_to=f"../bas-guide/og/{c['slug']}-square.png",output_width=1200,output_height=1200)
    print(c["slug"],len(h))
