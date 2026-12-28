# 1200x1200 images for the book posts. Same brand as the course images,
# footer points to books.business-analyst.services. Run from this folder.
import cairosvg
from xml.sax.saxutils import escape as E
# BAS design system: navy is the brand, teal the accent, white light surface, teal footer band, Arial
NAVY,TEAL,DEEP,PALE="#1F3A5F","#4DB8B8","#14284A","#F4F6F8"
CORAL=TEAL  # accent rules, bullets and numbers (was coral)
def wrap(t,n):
    out,l=[],""
    for w in t.split():
        if len(l)+len(w)+1>n and l: out.append(l);l=w
        else:l=(l+" "+w).strip()
    out.append(l);return out
def frame(name,kicker,head,body,dark=True,hs=88,hn=20):
    bg=NAVY if dark else "#FFFFFF";fg="#fff" if dark else NAVY;acc=TEAL
    h=wrap(head,hn);y=300
    tl="".join(f'<text x="90" y="{y+i*(hs+12)}" font-size="{hs}" font-weight="700" font-family="Arial" fill="{fg}">{E(t)}</text>' for i,t in enumerate(h))
    top=y+len(h)*(hs+12)+20
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1200"><rect width="1200" height="1200" fill="{bg}"/>
<rect x="90" y="140" width="70" height="10" fill="{CORAL}"/><text x="90" y="210" font-size="34" font-weight="700" font-family="Arial" fill="{acc}">{E(kicker)}</text>{tl}
{body(top,fg,acc,bg)}
<rect x="0" y="1110" width="1200" height="90" fill="{TEAL}"/><text x="90" y="1166" font-size="26" font-weight="700" font-family="Arial" fill="#fff">Business Analyst Practice Leadership Model · books.business-analyst.services</text></svg>'''
    cairosvg.svg2png(bytestring=svg.encode(),write_to=f"img/{name}.png",output_width=1200,output_height=1200)
def lines(items,size=38,gap=70):
    def b(top,fg,acc,bg):
        y=top+30
        return "".join(f'<rect x="90" y="{y+i*gap-26}" width="14" height="14" fill="{CORAL}"/><text x="124" y="{y+i*gap-12}" font-size="{size}" font-family="Arial" fill="{fg}">{E(t)}</text>' for i,t in enumerate(items))
    return b
def numbered(items,size=36,gap=78):
    def b(top,fg,acc,bg):
        y=top+40;o=""
        for i,t in enumerate(items):
            yy=y+i*gap
            o+=f'<circle cx="112" cy="{yy-12}" r="24" fill="{CORAL}"/><text x="112" y="{yy}" font-size="28" font-weight="700" font-family="Arial" fill="#fff" text-anchor="middle">{i+1}</text><text x="156" y="{yy}" font-size="{size}" font-family="Arial" fill="{fg}">{E(t)}</text>'
        return o
    return b

# 1 questions
frame("b-questions","Two volumes, five questions","Start with the question you have",numbered([
 "Are our analysts involved early enough?","How much analysis does this work need?","Should we build a centre of excellence?",
 "Enough analysts for next quarter?","AI we can stand behind?"]))
# 2 return before/after funding
def ret(top,fg,acc,bg):
    base=1010;sc=19  # px per x
    o=f'<line x1="90" y1="{base}" x2="1110" y2="{base}" stroke="{fg}" stroke-width="3"/>'
    for x0,lab,lo,hi in [(170,"Before funding",10,20),(640,"After funding",1,3)]:
        o+=f'<rect x="{x0}" y="{base-hi*sc}" width="360" height="{hi*sc}" fill="{TEAL}" opacity="0.35"/>'
        o+=f'<rect x="{x0}" y="{base-lo*sc}" width="360" height="{lo*sc}" fill="{TEAL}"/>'
        o+=f'<text x="{x0+180}" y="{base-hi*sc-24}" font-size="56" font-weight="700" font-family="Arial" fill="{fg}" text-anchor="middle">{lo}–{hi}×</text>'
        o+=f'<text x="{x0+180}" y="{base+50}" font-size="32" font-family="Arial" fill="{fg}" text-anchor="middle">{lab}</text>'
    o+=f'<text x="90" y="{top+10}" font-size="30" font-family="Arial" fill="{acc}">Modelled return. A model to test, not a guarantee.</text>'
    return o
frame("b-return","Volume I · Chapter 1","Analysis is worth most before funding",ret)
# 3 tiers
def tiers(top,fg,acc,bg):
    base=1010;o=""
    for i,(t,h,c) in enumerate([("Bronze",160,"#b8794a"),("Silver",300,"#a9b4c2"),("Gold",440,"#d9a93e")]):
        x=130+i*330
        o+=f'<rect x="{x}" y="{base-h}" width="270" height="{h}" fill="{c}"/><text x="{x+135}" y="{base-h+60}" font-size="44" font-weight="700" font-family="Arial" fill="{NAVY}" text-anchor="middle">{t}</text>'
    o+=f'<text x="130" y="{base+52}" font-size="30" font-family="Arial" fill="{fg}">Mostly small</text><text x="460" y="{base+52}" font-size="30" font-family="Arial" fill="{fg}">Mostly medium</text><text x="790" y="{base+52}" font-size="30" font-family="Arial" fill="{fg}">Mostly large</text>'
    return o
frame("b-tiers","Volume I · Chapter 2","Forty pages or four?",tiers,dark=True)
# 4 tier test
frame("b-tier-test","Volume I · The tier test","Score five factors. Then:",lines([
 "Mostly small: Bronze","Mostly medium: Silver","Mostly large: Gold","Any two large: Gold","Borderline? Go up a tier"],size=44,gap=84),dark=False)
# 5 gap
def gap(top,fg,acc,bg):
    sc=1.9;o=""
    for i,(lab,v,c) in enumerate([("Demand",375,CORAL),("Plannable supply",346,TEAL)]):
        y=top+150+i*190
        o+=f'<text x="90" y="{y}" font-size="34" font-family="Arial" fill="{fg}">{lab}</text><rect x="90" y="{y+20}" width="{v*sc*1.4:.0f}" height="80" fill="{c}"/><text x="{90+v*sc*1.4-20:.0f}" y="{y+76}" font-size="44" font-weight="700" font-family="Arial" fill="#fff" text-anchor="end">{v} days</text>'
    x1=90+346*sc*1.4;x2=90+375*sc*1.4
    o+=f'<rect x="{x1:.0f}" y="{top+360}" width="{x2-x1:.0f}" height="80" fill="none" stroke="{CORAL}" stroke-width="4" stroke-dasharray="10 8"/>'
    o+=f'<text x="90" y="{top+560}" font-size="34" font-family="Arial" fill="{fg}">A practice of eight, one quarter. Illustrative figures.</text>'
    return o
frame("b-gap","Volume II · Chapter 1","29 BA days short",gap)
# 6 moves
def moves(top,fg,acc,bg):
    o="";y=top+40
    for i,(m,d,v) in enumerate([("Defer","Move shaping work to next quarter","−18 days"),("Descale","Check change requests first","−10 days"),("Rebalance","Move work between analysts","gap unchanged")]):
        yy=y+i*190
        o+=f'<rect x="90" y="{yy}" width="1020" height="160" fill="{DEEP if bg==NAVY else PALE}"/><text x="130" y="{yy+70}" font-size="50" font-weight="700" font-family="Arial" fill="{fg}">{m}</text><text x="130" y="{yy+124}" font-size="32" font-family="Arial" fill="{fg}">{E(d)}</text><text x="1070" y="{yy+70}" font-size="42" font-weight="700" font-family="Arial" fill="{CORAL if i<2 else acc}" text-anchor="end">{v}</text>'
    return o
frame("b-moves","Volume II · The portfolio forum","Two moves shrink the gap. One moves it.",moves,hs=72,hn=22)
# 7 coe
frame("b-coe","Volume I · Chapter 3","When your best analyst leaves",lines([
 "What a centre of excellence costs and returns","A 24-month build","When not to build one","Two composite case studies","Five playbooks"]),dark=False)
# 8 templates
def tmpl(top,fg,acc,bg):
    o="";base=1020;u=16
    groups=[("Foundation",2,"#ffffff"),("Bronze",4,"#b8794a"),("Silver",8,"#a9b4c2"),("Gold",12,"#d9a93e")]
    cols=[("Bronze",2),("Silver",3),("Gold",4)]
    for ci,(name,n) in enumerate(cols):
        x=150+ci*330;y=base;tot=0
        for gname,cnt,c in groups[:n]:
            h=cnt*u;y-=h;tot+=cnt
            o+=f'<rect x="{x}" y="{y}" width="250" height="{h-3}" fill="{c}"/>'
        o+=f'<text x="{x+125}" y="{y-20}" font-size="54" font-weight="700" font-family="Arial" fill="{fg}" text-anchor="middle">{tot}</text><text x="{x+125}" y="{base+50}" font-size="32" font-family="Arial" fill="{fg}" text-anchor="middle">{name}</text>'
    return o
frame("b-templates","Volume I · 26 templates","Each one empty and filled in",tmpl)
# 9 prompt rules
frame("b-prompt-rules","Volume II · BA Prompt Forge","Every prompt should",numbered([
 "Ask questions before it writes","Flag what it can't verify","Explain its reasoning and sources","Stop if real personal data appears","Fix the shape of the output"],size=40,gap=86))
# 10 vision five panels
def vision(top,fg,acc,bg):
    o="";y=top+30
    P=[("Demand and context",90,y,500,190),("Problem framing",610,y,500,190),("Solution direction",90,y+210,500,190),("Measures of success",610,y+210,500,190),("Sign-off",90,y+420,1020,110)]
    for i,(t,x,yy,w,h) in enumerate(P):
        o+=f'<rect x="{x}" y="{yy}" width="{w}" height="{h}" fill="#fff" stroke="{NAVY}" stroke-width="3"/><text x="{x+28}" y="{yy+58}" font-size="34" font-weight="700" font-family="Arial" fill="{NAVY}">{i+1}. {E(t)}</text>'
        for k in range(2 if h>150 else 0): o+=f'<rect x="{x+28}" y="{yy+95+k*36}" width="{w-120-k*80}" height="12" fill="{PALE}"/>'
    return o
frame("b-vision","Volume I · Project Vision template","A project vision on one page",vision,dark=False,hs=80)
# 11 paths
frame("b-paths","Both volumes · Reading paths","Read it your way",lines([
 "Executives: the short path","Practising analysts: the hands-on chapters","Practice leads: the whole model","Start with your question"],size=40,gap=80),dark=False)
# 12 library
def lib(top,fg,acc,bg):
    o="";x0,y0=90,top+30
    for i in range(50):
        r,c=divmod(i,10);x=x0+c*102;y=y0+r*74
        for k in range(3): o+=f'<rect x="{x+k*28}" y="{y}" width="22" height="54" fill="{TEAL if k<2 else CORAL}" opacity="{0.95 if k<2 else 0.9}"/>'
    o+=f'<text x="90" y="{y0+430}" font-size="34" font-family="Arial" fill="{fg}">50 services × 3 prompts · ten-point scorecard · CC BY 4.0</text>'
    return o
frame("b-library","Volume II · BA Prompt Forge","150 prompts, one scorecard",lib)
print("ok")
