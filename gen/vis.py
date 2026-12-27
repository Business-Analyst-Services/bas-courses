# Unique SVG visuals per course
N,T,P,G,C,A="#17305a","#5cbfa5","#7a5bb5","#5fa36a","#dc6a54","#e3a13c"
S="#eef3f6";F='font-family="Archivo,Inter,sans-serif"'
def t(x,y,s,size=14,fill=N,anchor="middle",w=800):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{s}</text>'
def arrow_defs(id,col):
    return f'<defs><marker id="{id}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="14" markerHeight="14" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" fill="{col}"/></marker></defs>'
def person(x,y,col=N,s=1):
    return f'<g transform="translate({x},{y}) scale({s})"><circle cx="0" cy="-10" r="7" fill="{col}"/><path d="M-12,12 Q-12,-1 0,-1 Q12,-1 12,12Z" fill="{col}"/></g>'
def hexa(x,y,r,col):
    import math
    pts=" ".join(f"{x+r*math.cos(math.radians(60*i-30)):.1f},{y+r*math.sin(math.radians(60*i-30)):.1f}" for i in range(6))
    return f'<polygon points="{pts}" fill="{col}"/>'

# ---------- COVER MOTIFS (drawn in 340 x 300 area) ----------
def m_leadership():
    s=f'<circle cx="170" cy="160" r="122" fill="{T}" opacity=".35"/><circle cx="170" cy="160" r="88" fill="{P}" opacity=".85"/><circle cx="170" cy="160" r="52" fill="{N}"/>'
    import math
    for i in range(10):
        a=math.radians(i*36-90);s+=f'<circle cx="{170+122*math.cos(a):.1f}" cy="{160+122*math.sin(a):.1f}" r="9" fill="#fff" stroke="{N}" stroke-width="3"/>'
    for i in range(6):
        a=math.radians(i*60-60);s+=f'<circle cx="{170+88*math.cos(a):.1f}" cy="{160+88*math.sin(a):.1f}" r="7" fill="{A}"/>'
    s+=t(170,156,"THE",11,"#fff")+t(170,172,"PRACTICE",13,"#fff")
    return s
def m_playbooks():
    def pg(x,y,rot,col,head):
        st="".join(f'<circle cx="26" cy="{62+i*30}" r="9" fill="{col}"/><text x="26" y="{66+i*30}" font-size="10" font-weight="800" fill="#fff" text-anchor="middle">{i+1}</text><rect x="42" y="{57+i*30}" width="{90-(i%2)*24}" height="5" fill="#c9d3dc"/><rect x="42" y="{66+i*30}" width="{60+(i%3)*12}" height="4" fill="#dde4ea"/>' for i in range(5))
        return f'<g transform="translate({x},{y}) rotate({rot})"><rect width="160" height="220" fill="#fff" stroke="#d5dde4"/><rect width="160" height="34" fill="{N}"/><text x="12" y="22" font-size="11" font-weight="800" fill="#fff">{head}</text>{st}</g>'
    return pg(40,70,-12,P,"PLAYBOOK 01")+pg(150,50,10,G,"PLAYBOOK 07")+pg(92,60,-1,T,"TIER CLASSIFIER")
def m_agile():
    s=arrow_defs("ag",C)+f'<path d="M80,95 A105,105 0 1 1 72,200" fill="none" stroke="{C}" stroke-width="10" marker-end="url(#ag)"/>'
    for i,(col,lab) in enumerate([(A,"STORY"),(T,"STORY"),(N,"STORY")]):
        x,y=112+i*10,100+i*22
        s+=f'<rect x="{x}" y="{y}" width="118" height="78" rx="4" fill="{col}"/>{t(x+12,y+22,lab,11,"#fff","start")}<rect x="{x+12}" y="{y+34}" width="80" height="5" fill="#ffffff99"/><rect x="{x+12}" y="{y+46}" width="60" height="5" fill="#ffffff99"/>'
    s+=t(170,296,"REFINE · PLAN · BUILD · REVIEW",11,N)
    return s
def m_horizons():
    s=""
    for i,(col,lab) in enumerate([(N,"STRATEGY"),(P,"INITIATIVE"),(T,"DELIVERY")]):
        y=40+i*86
        s+=f'<path d="M0,{y+30} Q85,{y} 170,{y+26} T340,{y+18} V{y+96} H0Z" fill="{col}"/>'+t(24,y+66,lab,14,"#fff","start")
    s+=f'<line x1="262" y1="50" x2="262" y2="296" stroke="{C}" stroke-width="5" stroke-dasharray="2 9" stroke-linecap="round"/>'
    for y in (70,156,242): s+=f'<circle cx="262" cy="{y}" r="10" fill="#fff" stroke="{C}" stroke-width="5"/>'
    return f'<clipPath id="hz"><rect width="340" height="300"/></clipPath><g clip-path="url(#hz)">{s}</g>'
def m_ai():
    pts=[(56,250),(128,222),(84,160),(170,128),(250,150),(286,78)]
    s=f'<path d="M56,250 C110,250 140,230 128,222 S60,180 84,160 S150,120 170,128 S240,170 250,150 S270,100 286,78" fill="none" stroke="{N}" stroke-width="3" stroke-dasharray="6 7"/>'
    cols=[N,T,P,G,C,A]
    for i,(x,y) in enumerate(pts):
        s+=f'<ellipse cx="{x}" cy="{y}" rx="28" ry="20" fill="{cols[i]}"/>'+t(x,y+5,f"W{i+1}",13,"#fff")
    s+=f'<path d="M296,30 L302,48 L320,54 L302,60 L296,78 L290,60 L272,54 L290,48Z" fill="{A}"/>'
    return s
def m_copilot():
    s=arrow_defs("cp",N)
    tiles=[(40,40,T,"DOCS"),(130,40,P,"DATA"),(40,130,G,"MEETINGS"),(130,130,C,"EMAIL")]
    for x,y,col,lab in tiles:
        s+=f'<rect x="{x}" y="{y}" width="80" height="80" rx="8" fill="{col}"/>'+t(x+40,y+76-10,lab,10,"#fff")
    # icons
    s+=f'<rect x="64" y="54" width="32" height="38" fill="#fff"/><rect x="70" y="62" width="20" height="3" fill="{T}"/><rect x="70" y="70" width="20" height="3" fill="{T}"/>'
    s+="".join(f'<rect x="{146+i*14}" y="{90-h}" width="10" height="{h}" fill="#fff"/>' for i,h in enumerate((16,30,22)))
    s+=f'<circle cx="70" cy="164" r="8" fill="#fff"/><circle cx="90" cy="164" r="8" fill="#fff"/><path d="M144,148 h52 v34 h-52z M144,148 l26,20 l26,-20" fill="none" stroke="#fff" stroke-width="4"/>'
    s+=f'<path d="M218,120 H250" stroke="{N}" stroke-width="4" marker-end="url(#cp)"/>'
    s+=f'<rect x="256" y="60" width="64" height="120" rx="6" fill="{N}"/>'+"".join(f'<rect x="266" y="{72+i*20}" width="44" height="12" rx="2" fill="{["#5cbfa5","#e3a13c","#7a5bb5","#dc6a54","#5fa36a"][i]}"/>' for i in range(5))
    s+=hexa(170,262,30,A)+t(170,267,"AGENT",11,N)+f'<path d="M288,186 Q288,262 212,262" fill="none" stroke="{N}" stroke-width="4" marker-end="url(#cp)"/>'
    return s
def m_rovo():
    import math
    s=arrow_defs("rv",N);c=(170,160);R=108;pts=[]
    cols=[T,P,G,C,A]
    for i in range(5):
        a=math.radians(i*72-90);pts.append((c[0]+R*math.cos(a),c[1]+R*math.sin(a)))
    for i in range(5):
        x1,y1=pts[i];x2,y2=pts[(i+1)%5];mx,my=(x1+x2)/2,(y1+y2)/2
        s+=f'<path d="M{x1+(x2-x1)*.22:.0f},{y1+(y2-y1)*.22:.0f} L{x1+(x2-x1)*.78:.0f},{y1+(y2-y1)*.78:.0f}" stroke="{N}" stroke-width="3" marker-end="url(#rv)"/>'
        s+=f'<line x1="{c[0]}" y1="{c[1]}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="{N}" stroke-width="2" stroke-dasharray="3 5" opacity=".5"/>'
    for i,(x,y) in enumerate(pts): s+=hexa(x,y,28,cols[i])+t(x,y+5,f"A{i+1}",12,"#fff")
    s+=f'<circle cx="170" cy="160" r="34" fill="#fff" stroke="{N}" stroke-width="3"/>'+person(170,164,N,1.3)
    return s

def cover(slug,name,corners):
    m={"leadership":m_leadership,"playbooks":m_playbooks,"agile":m_agile,"horizons":m_horizons,"ai":m_ai,"copilot":m_copilot,"rovo":m_rovo}[slug]()
    words=name.split();lines=[];cur=""
    for w in words:
        if len(cur+" "+w)>18 and cur: lines.append(cur);cur=w
        else: cur=(cur+" "+w).strip()
    lines.append(cur)
    title="".join(t(170,346+i*22,l,20,N) for i,l in enumerate(lines[:2]))
    k=corners
    return f'''<svg viewBox="0 0 352 452" role="img" aria-label="{name} course cover"><rect x="12" y="12" width="340" height="440" fill="#dfe6ec"/><rect x="6" y="6" width="340" height="440" fill="#eef3f6"/><rect width="340" height="440" fill="#f8fafb" stroke="#d5dde4"/>
<g {F}><g transform="translate(0,22)">{m}</g>{t(20,24,k[0],10,N,"start")}{t(320,24,k[1],10,N,"end")}{title}
<circle cx="40" cy="410" r="15" fill="{N}"/>{t(40,414,"BAS",10,"#fff")}{t(64,414,"Business Analyst Services",13,N,"start",500)}</g></svg>'''

def fig(vb,body,label):
    return f'<figure class="fig"><svg viewBox="0 0 {vb}" role="img" aria-label="{label}"><g {F}>{body}</g></svg></figure>'

# ---------- BAND FIGURES ----------
def b_leadership():
    s=arrow_defs("bl",N)+f'<line x1="40" y1="170" x2="860" y2="170" stroke="{N}" stroke-width="4" marker-end="url(#bl)"/>'
    s+=f'<rect x="436" y="40" width="28" height="260" fill="{C}"/>'+t(450,30,"FUNDING DECISION",13,C)
    s+=f'<rect x="60" y="70" width="350" height="80" fill="{T}"/>'+t(235,102,"BEFORE: SHAPE THE INVESTMENT",15,N)+t(235,126,"Options, outcomes, the case for spending",13,N,w=500)
    s+=f'<rect x="490" y="190" width="350" height="80" fill="#ffffff22" stroke="#fff"/>'+t(665,222,"AFTER: SUPPORT DELIVERY",15,"#fff")+t(665,246,"Requirements for a decision already made",13,"#fff",w=500)
    s+="".join(person(120+i*70,170,"#fff",1.1) for i in range(4))+"".join(person(540+i*70,170,"#ffffff88",1.1) for i in range(4))
    return fig("900 320",s,"Analysts placed before the funding decision shape the investment; after it they support delivery")
def b_playbooks():
    s=f'<rect x="40" y="250" width="360" height="14" fill="#8a96a6"/>'
    for i,h in enumerate((150,170,140,165,150,160)):
        s+=f'<rect x="{60+i*54}" y="{250-h}" width="44" height="{h}" fill="{["#9aa6b2","#b3bcc6","#a3adb8"][i%3]}"/><rect x="{66+i*54}" y="{262-h}" width="32" height="8" fill="#fff" opacity=".5"/>'
    s+=t(220,296,"ON THE SHELF",15,N)
    s+=f'<path d="M500,90 L680,70 L680,250 L500,270Z" fill="#fff" stroke="{N}" stroke-width="2"/><path d="M680,70 L860,90 L860,270 L680,250Z" fill="#fff" stroke="{N}" stroke-width="2"/>'
    for i in range(4):
        s+=f'<path d="M{525},{118+i*36} l8,8 l16,-16" fill="none" stroke="{G}" stroke-width="5"/><rect x="560" y="{116+i*36}" width="{90-i*8}" height="7" fill="#c9d3dc"/>'
        s+=f'<rect x="705" y="{110+i*36}" width="{120-i*12}" height="7" fill="#c9d3dc"/>'
    s+=t(680,306,"IN USE",15,N)
    return fig("900 320",s,"Playbooks on a shelf compared with an open playbook being used, steps ticked off")
def b_agile():
    s=arrow_defs("ba",C)+arrow_defs("bb",G)
    for cx in (230,670):
        for r,col in ((90,"#fff"),(62,T),(34,"#fff"),(14,C)): s+=f'<circle cx="{cx}" cy="160" r="{r}" fill="{col}" stroke="{N}" stroke-width="2"/>'
    s+=f'<path d="M40,290 C120,280 150,120 300,40" fill="none" stroke="{C}" stroke-width="6" marker-end="url(#ba)"/>'+t(230,300,"WRONG THING, QUICKLY",14,"#fff")
    s+=f'<path d="M480,290 C560,250 600,200 655,170" fill="none" stroke="{G}" stroke-width="6" marker-end="url(#bb)"/>'+t(670,300,"RIGHT THING, AT PACE",14,"#fff")
    return fig("900 320",s,"One arrow misses the target, the other hits the centre")
def b_horizons():
    s=""
    for i,(col,lab) in enumerate([(N,"STRATEGY"),(P,"INITIATIVE"),(T,"DELIVERY")]):
        y=20+i*104
        s+=f'<rect x="120" y="{y}" width="660" height="70" fill="{col}" stroke="#fff" stroke-width="2"/>'+t(450,y+43,lab,18,"#fff")
        if i<2:
            for x in (260,450,640):
                s+=f'<path d="M{x},{y+74} q-10,14 0,26 q10,-12 0,-26z" fill="{C}"/>'
    s+=t(830,128,"VALUE",12,C,"middle")+t(830,144,"LEAKS",12,C,"middle")+t(830,160,"HERE",12,C,"middle")
    return fig("900 320",s,"Three levels with value dripping away through the gaps between them")
def b_ai():
    s=f'<line x1="70" y1="270" x2="860" y2="270" stroke="#ffffff66" stroke-width="2"/><line x1="70" y1="40" x2="70" y2="270" stroke="#ffffff66" stroke-width="2"/>'
    s+=f'<path d="M80,262 L180,120 L260,240 L860,246" fill="none" stroke="{C}" stroke-width="6"/>'+t(300,226,"Tried it once",14,C,"start")
    s+="".join(f'<line x1="{140+i*120}" y1="272" x2="{140+i*120}" y2="282" stroke="#fff"/>'+t(140+i*120,300,f"Week {i+1}",12,"#fff",w=600) for i in range(6))
    s+=f'<path d="M80,250 H140 V214 H260 V178 H380 V146 H500 V112 H620 V82 H740 V56 H860" fill="none" stroke="{T}" stroke-width="6"/>'+t(860,44,"Works with it every week",14,T,"end")
    s+=t(80,30,"HOW MUCH OF YOUR WORK USES AI WELL (ILLUSTRATIVE)",12,"#fff","start",600)
    return fig("900 320",s,"Illustration: one-off use spikes and fades; weekly practice builds step by step over six weeks")
def b_copilot():
    def desk(x0,lit,lab):
        r=""
        for i,(nm,col) in enumerate([("DOCS",T),("DATA",P),("MEETINGS",G),("EMAIL",C)]):
            x=x0+(i%2)*120;y=40+(i//2)*110;on=i in lit
            r+=f'<rect x="{x}" y="{y}" width="100" height="90" rx="8" fill="{col if on else "#c9d3dc"}"/>'+t(x+50,y+52,nm,12,"#fff" if on else "#8a96a6")
        return r+t(x0+110,290,lab,14,N)
    s=desk(80,[2],"SUMMARIES ONLY")+desk(560,[0,1,2,3],"A TOOL FOR THE WHOLE BA DAY")
    return fig("900 320",s,"One app lit for summaries only, compared with all four work areas in use")
def b_rovo():
    s=arrow_defs("br",N)+'<rect x="0" y="0" width="900" height="330" rx="10" fill="#f3f7f9"/>'
    for x,y,col in ((90,80,T),(220,210,P),(330,90,G),(150,260,C),(300,250,A)): s+=hexa(x,y,30,col)
    s+=f'<line x1="120" y1="95" x2="190" y2="190" stroke="{C}" stroke-width="3" stroke-dasharray="8 8"/><line x1="250" y1="200" x2="300" y2="110" stroke="{C}" stroke-width="3" stroke-dasharray="8 8"/>'+t(220,310,"BOLTED ON",14,N)
    xs=[500,610,720,830];cols=[T,P,G,C]
    for i,x in enumerate(xs):
        s+=hexa(x,160,32,cols[i])+t(x,165,f"A{i+1}",12,"#fff")
        if i<3: s+=f'<path d="M{x+36},160 H{x+72}" stroke="{N}" stroke-width="3" marker-end="url(#br)"/>'
    s+=f'<circle cx="665" cy="70" r="22" fill="#fff" stroke="{N}" stroke-width="2"/>'+person(665,73,N)+f'<path d="M665,94 V125" stroke="{N}" stroke-width="2" stroke-dasharray="4 4"/>'+t(665,36,"HUMAN CHECKPOINT",12,N)
    s+=t(665,310,"DESIGNED IN",14,N)
    return fig("900 330",s,"Scattered agents with broken links, compared with agents in a pipeline with a human checkpoint")

# ---------- STRUCTURE FIGURES ----------
def s_leadership():
    s=""
    for i,(lab,job,col) in enumerate([("BRONZE","Light and fast","#c58b52"),("SILVER","Rigour without ceremony","#9aa6b2"),("GOLD","Full depth","#d4a83a")]):
        h=90+i*70;x=120+i*230
        s+=f'<rect x="{x}" y="{300-h}" width="210" height="{h}" fill="{col}"/>'+t(x+105,300-h+34,lab,20,"#fff")+t(x+105,300-h+58,job,13,"#fff",w=600)
    s+=t(450,30,"SESSION 2: MATCH THE DEPTH OF ANALYSIS TO THE WORK",13,N)
    return fig("900 310",s,"Three steps, Bronze, Silver and Gold, rising in depth of analysis")
def s_playbooks():
    s=arrow_defs("sp",N)
    box=lambda x,y,w,lab,col:f'<rect x="{x}" y="{y}" width="{w}" height="56" rx="6" fill="{col}"/>'+t(x+w/2,y+33,lab,13,"#fff")
    s+=box(20,127,170,"Project Vision Builder",T)+box(230,127,170,"As-Is To-Be Analyser",P)+box(440,127,150,"Tier Classifier",N)
    s+=box(690,30,190,"Bronze Delivery Pack","#c58b52")+box(690,127,190,"Silver Delivery Pack","#9aa6b2")+box(690,224,190,"Gold Delivery Pack","#d4a83a")
    s+=f'<path d="M192,155 H226" stroke="{N}" stroke-width="3" marker-end="url(#sp)"/><path d="M402,155 H436" stroke="{N}" stroke-width="3" marker-end="url(#sp)"/>'
    for y in (58,155,252): s+=f'<path d="M592,155 C640,155 640,{y} 686,{y}" fill="none" stroke="{N}" stroke-width="3" marker-end="url(#sp)"/>'
    s+=t(110,110,"FOUNDATIONS",11,N)+t(515,110,"CHOOSE THE DEPTH",11,N)
    return fig("900 310",s,"Flow from Project Vision Builder to As-Is To-Be Analyser to Tier Classifier, branching to Bronze, Silver and Gold packs")
def s_agile():
    s=arrow_defs("sa",C)
    s+=f'<rect x="30" y="30" width="400" height="250" rx="8" fill="#fff" stroke="{N}" stroke-width="2"/><rect x="30" y="30" width="400" height="40" rx="8" fill="{A}"/>'+t(50,56,"STORY CARD",13,N,"start")
    for i,(a,b) in enumerate([("As a","claims officer"),("I want","to see open claims by risk"),("so that","I act on urgent ones first")]):
        s+=t(50,100+i*28,a,13,N,"start")+t(130,100+i*28,b,13,"#2b3a52","start",500)
    s+=t(50,200,"ACCEPTANCE CRITERIA",11,C,"start")
    for i in range(2): s+=f'<path d="M50,{216+i*26} l6,6 l12,-12" fill="none" stroke="{G}" stroke-width="4"/><rect x="78" y="{212+i*26}" width="{260-i*60}" height="7" fill="#c9d3dc"/>'
    import math
    cx,cy,R=680,155,100
    s+=f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{C}" stroke-width="3" stroke-dasharray="6 8"/>'
    for i,(lab,col) in enumerate([("REFINE",T),("PLAN",P),("BUILD",G),("REVIEW",C)]):
        a=math.radians(i*90-90);x=cx+R*math.cos(a);y=cy+R*math.sin(a)
        s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="40" fill="{col}"/>'+t(x,y+5,lab,12,"#fff")
    s+=t(cx,cy+5,"SPRINT",14,N)
    s+=t(230,300,"Example story (fictional)",11,"#5a6880",w=500)
    return fig("900 310",s,"An example story card with acceptance criteria next to a sprint loop of refine, plan, build and review")
def s_horizons():
    s=""
    steps=[("Goals",N),("Portfolio",N),("Initiatives",P),("Backlog",T),("Increment",T)]
    for i,(lab,col) in enumerate(steps):
        x=20+i*176;h=240-i*36;y=155-h/2
        s+=f'<path d="M{x},{y} L{x+166},{y+18} L{x+166},{y+h-18} L{x},{y+h}Z" fill="{col}"/>'+t(x+80,160,lab,15,"#fff")
    s+=t(195,295,"STRATEGY",12,N)+t(400,295,"INITIATIVE",12,P)+t(700,295,"DELIVERY",12,"#2f8f76")
    return fig("900 310",s,"Goals narrowing to portfolio, initiatives, backlog and increment, across the three horizons")
def s_ai():
    s=arrow_defs("si",N)
    nodes=[(170,155,"AI DRAFTS",T),(450,60,"YOU CHECK",C),(730,155,"YOU REFINE",P),(450,250,"YOU USE IT",G)]
    for x,y,lab,col in nodes: s+=f'<rect x="{x-95}" y="{y-30}" width="190" height="60" rx="30" fill="{col}"/>'+t(x,y+5,lab,15,"#fff")
    for (x1,y1),(x2,y2) in [((265,135),(355,75)),((545,75),(635,135)),((635,175),(545,235)),((355,235),(265,175))]:
        s+=f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{N}" stroke-width="3" marker-end="url(#si)"/>'
    s+=t(450,160,"EVERY WEEK,",14,N)+t(450,178,"EVERY STAGE",14,N)
    return fig("900 310",s,"Cycle: AI drafts, you check, you refine, you use it, repeated each week")
def s_copilot():
    s=arrow_defs("sc",N)
    names=["Meeting to actions","Draft requirements","Compare options","Stakeholder update","Test scenarios","Process summary"]
    cols=[T,P,G,C,A,N]
    for i,n in enumerate(names):
        x=30+(i%3)*190;y=40+(i//3)*120
        s+=f'<rect x="{x}" y="{y}" width="170" height="96" rx="6" fill="#fff" stroke="{cols[i]}" stroke-width="3"/><rect x="{x}" y="{y}" width="170" height="10" fill="{cols[i]}"/>'+t(x+85,y+46,n,13,N)+t(x+85,y+72,"saved prompt",11,"#5a6880",w=500)
    s+=f'<path d="M610,155 H690" stroke="{N}" stroke-width="4" marker-end="url(#sc)"/>'+hexa(780,155,70,A)+t(780,150,"YOUR",14,N)+t(780,170,"AGENT",14,N)
    s+=t(300,290,"Example prompt collection (illustrative)",11,"#5a6880",w=500)
    return fig("900 310",s,"A collection of six saved prompts feeding into an agent you build")
def s_rovo():
    s=arrow_defs("sr",N)
    s+=f'<rect x="20" y="30" width="860" height="110" fill="#e6eef5"/><rect x="20" y="170" width="860" height="110" fill="#e9f6f1"/>'
    s+=t(40,56,"JIRA",13,N,"start")+t(40,196,"CONFLUENCE",13,N,"start")
    ag=[(160,95,"Intake",T),(380,225,"Analysis",P),(600,95,"Stories",G),(800,225,"Quality",C)]
    for x,y,lab,col in ag: s+=hexa(x,y,40,col)+t(x,y+5,lab,12,"#fff")
    for (x1,y1),(x2,y2) in zip([(a[0],a[1]) for a in ag[:-1]],[(a[0],a[1]) for a in ag[1:]]):
        mx=(x1+x2)/2
        s+=f'<path d="M{x1+42},{y1} C{mx},{y1} {mx},{y2} {x2-44},{y2}" fill="none" stroke="{N}" stroke-width="3" marker-end="url(#sr)"/>'
        s+=f'<circle cx="{mx}" cy="{(y1+y2)/2}" r="18" fill="#fff" stroke="{N}" stroke-width="2"/>'+person(mx,(y1+y2)/2+3,N,.7)
    s+=t(450,302,"Example agent roles (illustrative). Each handoff has a person who reviews it.",11,"#5a6880",w=500)
    return fig("900 310",s,"Agents passing work between Jira and Confluence, with a person reviewing each handoff")

BAND={"leadership":b_leadership,"playbooks":b_playbooks,"agile":b_agile,"horizons":b_horizons,"ai":b_ai,"copilot":b_copilot,"rovo":b_rovo}
STRUCT={"leadership":s_leadership,"playbooks":s_playbooks,"agile":s_agile,"horizons":s_horizons,"ai":s_ai,"copilot":s_copilot,"rovo":s_rovo}

def hero_map():
    s=arrow_defs("hm",N)
    s+=f'<circle cx="90" cy="200" r="46" fill="{C}"/>'+t(90,206,"YOU",16,"#fff")
    paths=[(60,T,"LEAD THE PRACTICE",["Leadership","Playbooks"]),(200,N,"DELIVER WITH AGILITY",["Agile BA","Horizons"]),(340,P,"WORK WITH AI",["Practical AI","Copilot","Rovo"])]
    for y,col,lab,stops in paths:
        s+=f'<path d="M136,200 C220,200 220,{y} 300,{y} H860" fill="none" stroke="{col}" stroke-width="8"/>'+t(310,y-22,lab,14,col if col!=T else "#2f8f76","start")
        for i,st in enumerate(stops):
            x=380+i*170
            s+=f'<circle cx="{x}" cy="{y}" r="16" fill="#fff" stroke="{col}" stroke-width="6"/>'+t(x,y+40,st,13,N,w=700)
    return f'<svg viewBox="0 0 900 400" role="img" aria-label="Map of three learning paths from you to the courses"><g {F}>{s}</g></svg>'
