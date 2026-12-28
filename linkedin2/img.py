import re,json,sys,cairosvg
sys.path.insert(0,"/home/claude/gen")
g={};exec(open("/home/claude/gen/build.py").read().split("\nfor c in C:")[0],g)
import vis
C={c["slug"]:c for c in g["C"]};E=g["E"]
# BAS design system: navy is the brand, teal the accent, white light surface, teal footer band, Arial
NAVY,TEAL,DEEP="#1F3A5F","#4DB8B8","#14284A"
CORAL=TEAL  # accent rules and bullets (was coral)
def inner(svg):return re.search(r'<svg[^>]*>(.*)</svg>',svg,re.S).group(1)
def fix8(s):return re.sub(r'#([0-9a-fA-F]{6})[0-9a-fA-F]{2}(?=")',r'#\1',s)
def wrap(t,n):
    out,l=[],""
    for w in t.split():
        if len(l)+len(w)+1>n and l: out.append(l);l=w
        else:l=(l+" "+w).strip()
    out.append(l);return out
def square(slug,sub,name,head=None,kick=None):
    c=C[slug];bg=NAVY if c["hero"]=="navy" else TEAL;fg="#fff" if bg==NAVY else NAVY;acc=TEAL if bg==NAVY else "#fff"
    cov=fix8(inner(vis.cover(slug,c["short"],c["corners"])))
    h=wrap(head or c["h1"],24)
    tl="".join(f'<text x="80" y="{215+i*84}" font-size="76" font-weight="700" font-family="Arial" fill="{fg}">{E(t)}</text>' for i,t in enumerate(h))
    y2=215+len(h)*84;sc=min(1.4,(1080-(y2+50))/452)
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1200"><rect width="1200" height="1200" fill="{bg}"/>
<rect x="80" y="70" width="56" height="8" fill="{NAVY if bg==TEAL else TEAL}"/><text x="80" y="128" font-size="32" font-weight="700" font-family="Arial" fill="{acc}">{E(kick or c["name"])}</text>{tl}
<text x="80" y="{y2+10}" font-size="28" font-family="Arial" fill="{fg}">{E(sub)}</text>
<g transform="translate({(1200-352*sc)/2:.0f},{y2+50}) scale({sc:.3f})">{cov}</g>
<rect x="0" y="1110" width="1200" height="90" fill="{TEAL if bg==NAVY else NAVY}"/><text x="80" y="1166" font-size="26" font-weight="700" font-family="Arial" fill="#fff">Business Analyst Services · guide.business-analyst.services</text></svg>'''
    cairosvg.svg2png(bytestring=svg.encode(),write_to=f"img/{name}.png",output_width=1200,output_height=1200)
def card(name,kicker,head,lines=(),dark=True):
    bg=NAVY if dark else "#FFFFFF";fg="#fff" if dark else NAVY;acc=TEAL
    h=wrap(head,18);y=330
    tl="".join(f'<text x="90" y="{y+i*104}" font-size="92" font-weight="700" font-family="Arial" fill="{fg}">{E(t)}</text>' for i,t in enumerate(h))
    y2=y+len(h)*104+40
    ll="".join(f'<rect x="90" y="{y2+i*70-26}" width="14" height="14" fill="{CORAL}"/><text x="124" y="{y2+i*70-12}" font-size="38" font-family="Arial" fill="{fg}">{E(t)}</text>' for i,t in enumerate(lines))
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1200"><rect width="1200" height="1200" fill="{bg}"/>
<rect x="90" y="150" width="70" height="10" fill="{CORAL}"/><text x="90" y="222" font-size="36" font-weight="700" font-family="Arial" fill="{acc}">{E(kicker)}</text>{tl}{ll}
<rect x="0" y="1110" width="1200" height="90" fill="{TEAL}"/><text x="90" y="1166" font-size="26" font-weight="700" font-family="Arial" fill="#fff">Business Analyst Services · guide.business-analyst.services</text></svg>'''
    cairosvg.svg2png(bytestring=svg.encode(),write_to=f"img/{name}.png",output_width=1200,output_height=1200)

square("leadership","2 days · Live online · 9 to 10 February · A$1,995","leadership-feb")
square("agile","2 days · Live online · 11 to 12 February · A$1,995","agile-feb")
square("playbooks","1 day · Live online · 16 February · A$995","playbooks-feb")
square("horizons","Three 1-day sessions · 17 to 19 February · A$995 a day","horizons-feb")
square("copilot","Copilot 23 Feb · Rovo 24 Feb · Live online · A$995 each","copilot-feb",head="Copilot or Rovo: the right AI for your BA work",kick="Business Analysts with Copilot and Rovo")
square("ai","6 weeks · Thursdays from 25 February · A$2,495","ai-feb")
square("ai","6 weeks · Thursdays from 8 April · A$2,495","ai-apr")
card("card-peer-review","AI in practice","Peer review every AI output",["A second pair of human eyes","Check against the source","Sensitive data never goes in"])
card("card-effort","Practice insight","Effort should match the work",["Agree levels of analysis effort","Decide the level first","Then do the work"],dark=False)
card("card-playbook","Practice insight","A playbook on the shelf helps nobody",["Short enough to use","A worked example each","Used on real work together"])
card("card-book","The book, Volume 1","Business Analyst Practice Leadership",["149 pages, paperback","Amazon AU, US and UK","The model behind BA Leadership"],dark=False)
card("card-agents","AI in practice","Every agent needs a job and a checkpoint",["One clear job","A defined handoff","A human where judgement matters"])
card("card-two-weeks","Practice insight","What have you used since?",["The two-week question","Plan where you'll apply it","Before the course starts"],dark=False)
card("card-april","New dates","April dates are open",["Leadership · Agile BA · Playbooks","Horizons · Copilot · Rovo","Practical AI from 8 April"])
card("card-licence","AI in practice","A licence isn't a skill",["One prompt per repeatable task","Tested on real work","Shared with the team"],dark=False)
card("card-line-of-sight","Practice insight","Story, initiative, goal",["Trace any story to a goal","Three steps or fewer","Fix the missing link"])
