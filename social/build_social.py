# Renders a 4:5 BAS post image with Chale for every written post: social/img/<date>-<course|book>.jpg
# Used for Instagram and for Facebook posts not yet scheduled. Run from social/.
import json,os,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from social import *
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));OUT=f"{R}/social/img";os.makedirs(OUT,exist_ok=True)
COURSE={"leadership":"BA Leadership","agile":"Agile BA","playbooks":"BA Playbooks","horizons":"Agile Horizons","ai":"Practical AI","copilot":"BAs with Copilot","rovo":"BAs with Rovo"}
AI={"ai","copilot","rovo"}
def course_of(t):
    m=set(re.findall(r"courses/(\w+)\.html",t));return m.pop() if len(m)==1 else None
VERBS={"is","isn't","are","aren't","doesn't","don't","get","gets","has","have","needs","starts","only","changes","won't","will","deserves","became","reduce","goes","sets","helps","works","fails","or","before","after","with","than","isn’t","doesn’t","don’t"}
STOP={"a","an","the","of","to","for","and","in","on","at","your","my","our","their","its","get","more","by","from","one","all","every","which"}
def split(h):
    h=h.strip()
    s=re.split(r"(?<=[.?!])\s+",h)
    if len(s)>=2: return s[0]," ".join(s[1:])
    w=h.split()
    if len(w)<4: return "",h
    best=None
    for k in range(2,len(w)-1):
        score=abs(k/len(w)-0.45)
        if w[k].lower().strip(",") in VERBS: score-=0.25
        if w[k-1].endswith(","): score-=0.3
        if w[k-1].lower() in STOP: score+=0.5
        if best is None or score<best[0]: best=(score,k)
    k=best[1];return " ".join(w[:k])," ".join(w[k:])
def first_sentence(t): return re.split(r"(?<=[.?!])\s+",t.strip())[0]
def points(t):
    out=[]
    for l in t.split("\n"):
        l=l.strip()
        m=re.match(r"^(→|-|\d\.|Week \d:)\s*(.+)$",l)
        if not m or "http" in l: continue
        x=re.sub(r"\s*\([^)]*\)","",m.group(2)).strip()
        x=x[0].upper()+x[1:]
        if len(x)>62:  # keep to two lines: cut at a word boundary before a natural break
            cut=max(x.rfind(",",0,62),x.rfind(":",0,62))
            x=x[:cut] if cut>25 else x[:x.rfind(" ",0,60)]+"…"
        out.append(x)
    return out
posts=[]
for p in json.load(open(f"{R}/linkedin2/january-posts.json")): posts.append(dict(date=p["date"],stream="course",title="",pillar="January launch",text=p["text"]))
for p in json.load(open(f"{R}/linkedin2/plan.json")):
    if p.get("text"): posts.append(dict(date=p["date"],stream="course",title=p["title"],pillar=p.get("pillar",""),text=p["text"],points=p.get("img_points"),head=p.get("img_head")))
for p in json.load(open(f"{R}/linkedin-books/plan.json")):
    if p.get("text"): posts.append(dict(date=p["date"],stream="book",title=p["title"],pillar=p.get("pillar",""),text=p["text"],points=p.get("img_points"),head=p.get("img_head")))
posts.sort(key=lambda x:x["date"])
POOL={
 "classroom":["workshop","seminar","glassboard","stickies","meeting","office"],
 "ai":["homeoffice","standingdesk","podcast","cafe","library","stickies"],
 "book":["library","stool","armscrossed","cafe","harbour","gradient","office"],
 "insight":["courtyard","harbour","meeting","cafe","stickies","office","glassboard"],
 "general":["armscrossed","office","stool","seminar","courtyard","gradient"]}
STUDIO={"gradient"}   # plain backdrops: can carry the hero layout
LAYOUTS=["panel","full","side","light","hero"]
last={};made=[];prev_layout=None
for n,p in enumerate(posts):
    t=p["text"];hook=t.split("\n")[0].strip();c=course_of(t)
    h=hook
    if h.endswith(":") and p["title"]: h=p["title"].split(",")[0] if c and "," in p["title"] else p["title"]
    elif len(h)>110: h=first_sentence(h)
    setup,payoff=p.get("head") or split(h);pts=p.get("points") or points(t)  # plan.json can set img_head [light, bold] and img_points
    if p["stream"]=="book":
        kicker=p["pillar"] or "Practice Leadership books"
        ch=re.match(r".*?Chapter (\d) of Volume (I{1,2})",t.replace("\n"," ")[:300])
        if ch and kicker.startswith("Volume"): kicker=f"Volume {ch.group(2)} · Chapter {ch.group(1)}"
        label,url,pool="BAS · Books","books.business-analyst.services","book"
    else:
        label,url="BAS · Courses","guide.business-analyst.services"
        if p["title"] and "," in p["title"] and c: kicker=COURSE.get(c,"")+" · "+p["title"].split(",",1)[1].strip()
        elif p["pillar"] in("Practice insight","AI in practice"): kicker=p["pillar"]
        elif p["pillar"]=="Book": kicker="Volume II · Prompt Forge" if "Volume 2" in p["title"] else "Volume I · Paperback"
        elif c: kicker=COURSE[c]
        else: kicker="BAS courses 2027"
        if p["pillar"]=="Book": label,url="BAS · Books","books.business-analyst.services"
        pool=("ai" if (c in AI or p["pillar"]=="AI in practice") else "insight" if p["pillar"]=="Practice insight"
              else "classroom" if c else "general")
    # portrait: the one in this pool used longest ago (never within the last 6 posts if avoidable)
    cands=sorted(POOL[pool],key=lambda k:last.get(k,-99))
    fresh=[k for k in cands if n-last.get(k,-99)>6] or cands
    portrait=fresh[0]
    # layout: rotate, never the same twice running; side/light need points, hero needs a studio portrait
    order=LAYOUTS[n%5:]+LAYOUTS[:n%5]
    def ok(L):
        if L==prev_layout: return False
        if L in("side","light") and len(pts)<3: return False
        if L=="hero" and portrait not in STUDIO: return False
        return True
    kind=next((L for L in order if ok(L)),"panel")
    if portrait in STUDIO and kind not in("hero","side") and ok("hero"): kind="hero"
    last[portrait]=n;prev_layout=kind
    out=f"{OUT}/{p['date']}-{p['stream']}.jpg"
    if kind=="hero": hero(out,kicker,setup,payoff,None,label,url,portrait)
    elif kind=="side": side(out,portrait,kicker,setup,payoff,pts,label,url)
    elif kind=="light": light(out,portrait,kicker,setup,payoff,pts,label,url)
    elif kind=="full": full(out,portrait,kicker,setup,payoff,None,label,url)
    else: panel(out,portrait,kicker,setup,payoff,None,label,url)
    made.append((p["date"],p["stream"],kind,portrait,kicker))
for m in made: print(*m,sep=" | ")
print(len(made),"images")
