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
    if p.get("text"): posts.append(dict(date=p["date"],stream="course",title=p["title"],pillar=p.get("pillar",""),text=p["text"]))
for p in json.load(open(f"{R}/linkedin-books/plan.json")):
    if p.get("text"): posts.append(dict(date=p["date"],stream="book",title=p["title"],pillar=p.get("pillar",""),text=p["text"]))
posts.sort(key=lambda x:x["date"])
rot={"course":0,"ai":0,"book":0,"insight":0};made=[]
for p in posts:
    t=p["text"];hook=t.split("\n")[0].strip();c=course_of(t)
    h=hook
    if h.endswith(":") and p["title"]: h=p["title"].split(",")[0] if c and "," in p["title"] else p["title"]
    elif len(h)>110: h=first_sentence(h)
    setup,payoff=split(h)
    pts=points(t)
    if p["stream"]=="book":
        kicker=p["pillar"] or "Practice Leadership books"
        ch=re.match(r".*?Chapter (\d) of Volume (I{1,2})",t.replace("\n"," ")[:300])
        if ch and kicker.startswith("Volume"): kicker=f"Volume {ch.group(2)} · Chapter {ch.group(1)}"
        label,url="BAS · Books","books.business-analyst.services"
        kind=["hero","side","panel"][rot["book"]%3];rot["book"]+=1
        portrait={"side":"office","panel":"courtyard"}.get(kind,"gradient")
    else:
        label,url="BAS · Courses","guide.business-analyst.services"
        if p["title"] and "," in p["title"] and c: kicker=COURSE.get(c,"")+" · "+p["title"].split(",",1)[1].strip()
        elif p["pillar"] in("Practice insight","AI in practice"): kicker=p["pillar"]
        elif p["pillar"]=="Book": kicker="Volume I · Paperback"
        elif c: kicker=COURSE[c]
        else: kicker="BAS courses 2027"
        if p["pillar"]=="Book": label,url="BAS · Books","books.business-analyst.services"
        if c in AI or p["pillar"]=="AI in practice":
            kind=["side","panel"][rot["ai"]%2];portrait=["homeoffice","podcast"][rot["ai"]%2];rot["ai"]+=1
        elif p["pillar"]=="Practice insight":
            kind="panel";portrait=["office","courtyard","workshop"][rot["insight"]%3];rot["insight"]+=1
        else:
            kind=["panel","side","panel"][rot["course"]%3];portrait=["workshop","office","office"][rot["course"]%3];rot["course"]+=1
    if kind=="side" and len(pts)<3: kind,portrait=("panel",portrait if portrait!="gradient" else "office")
    out=f"{OUT}/{p['date']}-{p['stream']}.jpg"
    if kind=="hero": hero(out,kicker,setup,payoff,None,label,url)
    elif kind=="side": side(out,portrait,kicker,setup,payoff,pts,label,url)
    else: panel(out,portrait,kicker,setup,payoff,None,label,url)
    made.append((p["date"],p["stream"],kind,portrait,kicker))
for m in made: print(*m,sep=" | ")
print(len(made),"images")
