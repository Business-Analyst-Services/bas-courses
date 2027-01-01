# Builds the content calendar site into content-site/dist from the post plans.
# Sources: linkedin2/january-posts.json, linkedin2/plan.json, linkedin-books/plan.json, content-site/videos.json
# Status overrides: content-site/status.json  {"<platform>|<date>|<stream>": "Scheduled"}
# Analytics: content-site/analytics/*.json (see its README), joined to calendar items by id
# LinkedIn posts with text count as Scheduled (batch tasks commit copy after scheduling it)
import json,os,sys,shutil,datetime
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(R,"meta")); import meta
OUT=os.path.join(R,"content-site","dist"); shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT+"/img")
status=json.load(open(os.path.join(R,"content-site","status.json")))
# who writes the posts that aren't written yet
COURSE_RUNS=[("2027-03-30","2027-04-22","27 Jan"),("2027-04-27","2027-05-25","26 Feb"),("2027-05-27","2027-06-29","1 Apr")]
BOOK_RUNS=[("2027-03-31","2027-04-21","27 Jan"),("2027-04-28","2027-05-19","26 Feb"),("2027-05-26","2027-06-30","1 Apr")]
def run_for(d,runs):
    for a,b,r in runs:
        if a<=d<=b: return r
    return ""
IG_FOR_JAN={"2026-12-30":"ig-guide","2027-01-20":"ig-finder","2027-01-22":"ig-teams","2027-01-29":"ig-feb"}
posts=[]
for i,p in enumerate(json.load(open(f"{R}/linkedin2/january-posts.json"))):
    f=os.path.basename(p["file"])
    posts.append(dict(date=p["date"],stream="course",title=p["text"].split("\n")[0],text=p["text"],
        img=f"linkedin2/january-img/{f}",igimg=f"linkedin2/img/{IG_FOR_JAN[p['date']]}.png" if p["date"] in IG_FOR_JAN else f"linkedin2/january-img/{f}",
        li_default="Scheduled",theme="January launch"))
for p in json.load(open(f"{R}/linkedin2/plan.json")):
    im=f"linkedin2/img/{p['img']}.png" if p.get("img") and os.path.exists(f"{R}/linkedin2/img/{p['img']}.png") else ""
    posts.append(dict(date=p["date"],stream="course",title=p["title"],text=p["text"],img=im,igimg=im,theme=p.get("pillar",""),
        writer=run_for(p["date"],COURSE_RUNS),draft=p.get("draft"),brief=p.get("note","")))
for p in json.load(open(f"{R}/linkedin-books/plan.json")):
    im=f"linkedin-books/img/{p['img']}.png" if p.get("img") and os.path.exists(f"{R}/linkedin-books/img/{p['img']}.png") else ""
    posts.append(dict(date=p["date"],stream="book",title=p["title"],text=p["text"],img=im,igimg=im,theme=p.get("pillar",""),
        writer=run_for(p["date"],BOOK_RUNS),draft=p.get("draft"),brief=p.get("brief","")))
TIMES={"linkedin":"8:30 am","facebook":"8:30 am","instagram":"8:30 am"}
items=[];imgs={}
# Portrait images with Chale (social/img, kept out of git: staged from his private "BAS social posts" folder).
# Instagram always uses them; Facebook unless already scheduled with the earlier image; LinkedIn for posts after 25 Mar 2027
# (posts to 25 Mar were scheduled with the earlier images).
# On with SOCIAL_ON_SITE=1 (Chale asked for the portrait posts on the site on 28 Dec 2026). The weekly task stages social/img from his private folder first.
def pick(p,pl,st):
    sp=f"social/img/{p['date']}-{p['stream']}.jpg"
    if os.environ.get("SOCIAL_ON_SITE")=="1" and os.path.exists(f"{R}/{sp}") and (pl=="instagram" or pl=="facebook" or pl=="linkedin"): return sp
    return p["igimg"] if pl=="instagram" else p["img"]
def thumb(path):
    if not path: return ""
    if path not in imgs:
        name=f"img/{len(imgs):03d}.jpg";im=Image.open(f"{R}/{path}").convert("RGB");im.thumbnail((900,900));im.save(f"{OUT}/{name}",quality=84);imgs[path]=name
    return imgs[path]
for p in posts:
    for pl in ["linkedin","facebook","instagram"]:
        t=p["text"]
        if t: t={"linkedin":t,"facebook":meta.facebook(t),"instagram":meta.instagram(t,p["stream"])}[pl]
        key=f"{pl}|{p['date']}|{p['stream']}"
        # LinkedIn copy is only committed to the plans once it has been scheduled, so written LinkedIn posts count as Scheduled
        # posts written ahead carry "draft": true in the plan until Chale approves them
        st=status.get(key) or ("Draft to review" if p.get("draft") and t else "Scheduled" if pl=="linkedin" and t else ("Ready to schedule" if t else "To be written"))
        items.append(dict(id=key,platform=pl,date=p["date"],time=TIMES[pl],stream=p["stream"],theme=p["theme"],title=p["title"],
            text=t or "",status=st,img=thumb(pick(p,pl,st)),
            writer=p.get("writer",""),brief=p.get("brief",""),kind="free"))
# weekly videos (scripts from the "BAS video scripts, January to June 2027" doc), one item each
vcaps=json.load(open(f"{R}/content-site/video-captions.json"))  # YouTube and TikTok captions, by "<date>|<stream>"
for v in json.load(open(f"{R}/content-site/videos.json")):
    key=f"video|{v['date']}|{v['stream']}"
    items.append(dict(id=key,platform="video",date=v["date"],time="8:30 am",stream=v["stream"],theme=f"Video script {v['number']}",
        title=v["title"],text=v["text"],status=status.get(key) or "To record",img="",writer="",
        brief="Record in that month's session. Then post it as a YouTube Short and a TikTok (their own rows on this calendar), and cross-post as an Instagram Reel and a LinkedIn video.",kind="free"))
    # each recording becomes one post on YouTube and one on TikTok
    for pl,acct in [("youtube","YouTube Short on @BusinessAnalystServices"),("tiktok","TikTok on the Business Analyst Services account")]:
        k2=f"{pl}|{v['date']}|{v['stream']}"
        items.append(dict(id=k2,platform=pl,date=v["date"],time="5:30 pm",stream=v["stream"],theme=f"Video script {v['number']}",
            title=v["title"],text=vcaps.get(f"{v['date']}|{v['stream']}",{}).get(pl,""),status=status.get(k2) or ("Awaiting video" if (status.get(key) or "To record")=="To record" else "Ready to schedule"),img="",writer="",
            brief=f"{acct}. Uses the recording of video script {v['number']}; upload it once recorded, with the course link in the description.",kind="free"))
# paid ads (boosts and ad campaigns), one item per ad on its start date; Chale approves and launches these in Ads Manager or Campaign Manager
# one-off posts outside the plans (e.g. the BAS Theme Song on 29 Dec); these replace any generated item with the same platform and date
for e in json.load(open(f"{R}/content-site/extras.json")):
    items[:]=[i for i in items if not (i["platform"]==e["platform"] and i["date"]==e["date"])]
    items.append(dict(id=f"{e['platform']}|{e['date']}|extra",platform=e["platform"],date=e["date"],time=e["time"],stream=e["stream"],theme=e["theme"],
        title=e["title"],text=e["text"],status=status.get(f"{e['platform']}|{e['date']}|extra",e["status"]),
        img=thumb(e["img"]) if e.get("img") and os.path.exists(f"{R}/{e['img']}") and os.environ.get("SOCIAL_ON_SITE")=="1" else "",
        writer="",brief=e.get("brief",""),kind="free"))
for a in json.load(open(f"{R}/content-site/ads.json")):
    key=f"ad|{a['platform']}|{a['start']}|{a['name']}"
    items.append(dict(id=key,platform=a["platform"],date=a["start"],time=a.get("time","9:00 am"),stream=a.get("stream","course"),theme="Paid ad",
        title=a["name"],text=a.get("text",""),status=a.get("status","Ad planned"),img=thumb(a.get("img","")),writer="",
        brief=f"Budget A${a.get('budget','?')} from {a['start']} to {a.get('end','?')}. Objective: {a.get('objective','?')}. Audience: {a.get('audience','?')}. Links use utm_medium=paid_social.",
        kind="paid",budget=a.get("budget"),end=a.get("end","")))
items.sort(key=lambda x:(x["date"],["linkedin","facebook","instagram","video","youtube","tiktok"].index(x["platform"]),x["stream"]))
built=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=11))).strftime("%-d %b %Y, %-I:%M %p")
hub=json.load(open(f"{R}/content-site/hub.json"))
paidplan=json.load(open(f"{R}/content-site/paidplan.json"))  # Paid plan tab: options for the A$1,000 budget (nothing here launches ads)
# analytics: only calendar items that have gone out (platforms that post, status Scheduled, date up to today)
A=f"{R}/content-site/analytics"
met=json.load(open(f"{A}/metrics.json")); TODAY=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=11))).strftime("%Y-%m-%d")
out_items={i["id"]:i for i in items if i["platform"] in ("linkedin","facebook","instagram","youtube","tiktok") and i["status"]=="Scheduled" and i["date"]<=TODAY}
aposts=[dict(calendar_id=cid,date=out_items[cid]["date"],time=out_items[cid]["time"],platform=out_items[cid]["platform"],title=out_items[cid]["title"],uploads=met["posts"].get(cid,[])) for cid in sorted(out_items,key=lambda c:(out_items[c]["date"],out_items[c]["time"]),reverse=True)]
acomments=[c for c in json.load(open(f"{A}/comments.json")) if c.get("calendar_id") in out_items]
analytics=dict(read_at=met.get("read_at",""),posts=aposts,comments=acomments,channels=json.load(open(f"{A}/channels.json")),history=json.load(open(f"{A}/history.json")))
data=json.dumps(dict(built=built,items=items,hub=hub,analytics=analytics,paidplan=paidplan),ensure_ascii=False).replace("</","<\\/")
html=open(f"{R}/content-site/template.html").read().replace("/*DATA*/null",data)
open(f"{OUT}/index.html","w").write(html)
open(f"{OUT}/robots.txt","w").write("User-agent: *\nDisallow: /\n")
json.dump({"headers":[{"source":"/(.*)","headers":[{"key":"X-Robots-Tag","value":"noindex, nofollow"}]}]},open(f"{OUT}/vercel.json","w"))
from collections import Counter
print(len(items),"items,",len(imgs),"images")
print(Counter((i["platform"],i["status"]) for i in items))
