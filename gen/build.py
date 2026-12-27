import math, html, os, vis
OUT="/home/claude/bas-guide/courses"; os.makedirs(OUT,exist_ok=True)
E=html.escape
PAL=["#17305a","#5cbfa5","#7a5bb5","#5fa36a","#dc6a54","#e3a13c"]
BOOK="https://courses.business-analyst.services/"
SITE="https://guide.business-analyst.services"
C=[
dict(slug="leadership",name="BA Leadership",short="BA Leadership",len="2 days",fmt="Live online, Sydney time",hero="teal",
 h1="Lead a practice, not just a team of analysts",
 intro="BA Leadership shows practice leads how to place analysts where they shape decisions, match the depth of analysis to the work, plan capacity, and show the business what the practice is worth.",
 corners=["2 DAYS LIVE","PRACTICE PLAN","4 SESSIONS","BUILT ON THE BOOKS"],
 band=("Same analysts, different practice","The difference between a team of analysts and a practice is how the work is set up, not how good the people are.",
  ("Without a practice","Every analyst works differently, effort isn't matched to the work, and the business can't see the value."),
  ("With a practice","Shared standards, analysis sized to the work, capacity you can plan, and value the business recognises.")),
 modules=[("Day 1, morning","Where should our analysts sit?","Positioning the practice so analysts are involved before the money is spent, not after."),
  ("Day 1, afternoon","How much analysis does this work need?","Sizing analysis to the work with Bronze, Silver and Gold tiers, so small changes stay light and big ones get rigour."),
  ("Day 2, morning","Do we have enough analysts for next quarter?","Capacity, allocation and team types, so demand and supply meet before projects start."),
  ("Day 2, afternoon","How do we show what the practice is worth?","Value reporting and the case for a centre of excellence, in terms the business already uses.")],
 who=[("New practice leads","Set up the operating model with a plan you can take straight to your manager."),("BA managers","Move from managing people to running a practice that scales."),("Senior BAs stepping up","Learn the leadership side of the role before you're in it.")],
 takeaway="A practice plan for your own team, built on the Business Analyst Practice Leadership Model.",
 related=("Volume I and II","https://books.business-analyst.services/")),
dict(slug="playbooks",name="BA Playbooks",short="BA Playbooks",len="1 day",fmt="Live online, Sydney time",hero="navy",
 h1="Turn playbooks into habits",
 intro="One day, six playbooks and 12 templates that become 24 worked examples. You run each playbook with an AI assistant on a realistic scenario, with peer review and data privacy built in from the start.",
 corners=["1 DAY LIVE","6 PLAYBOOKS","12 TEMPLATES","24 WORKED EXAMPLES"],
 band=("A playbook on a shelf, or a playbook in use","Standards only reduce rework if people reach for them on a busy Tuesday.",
  ("On the shelf","Templates filled in to tick a box, each analyst with their own version, and the same mistakes repeated."),
  ("In use","A playbook run step by step with an AI assistant, checked by a colleague, and turned into a real artefact.")),
 modules=[("Morning","Set up safely","How playbooks turn AI into a structured method, why every AI output gets a peer review, and what data never goes in."),
  ("Morning","Map the process","As-Is and To-Be process maps and KPI trees, built with iterative prompting and scoped to the right level."),
  ("Midday","Pin down stakeholders and requirements","A stakeholder register and requirements you can trace back to the process."),
  ("Afternoon","Design the solution and make the case","Solution options, a cost-benefit view and the change it needs, ready to play back to the business."),
  ("Afternoon","Build your own agent","Live builds of playbook agents in ChatGPT, Gemini Gems, Microsoft Copilot and Claude.")],
 who=[("Practising analysts","Leave with worked examples from your own scenario, not just notes."),("Practice leads","See how playbooks give a whole team one way of working."),("Analysts new to AI","Learn a structured, safe way to use the AI tools you already have.")],
 takeaway="Six playbooks, 12 templates and your own worked examples, plus a follow-up two weeks later to check you've put them to work.",
 related=("Volume I","https://books.business-analyst.services/volume-1/")),
dict(slug="agile",name="Agile BA",short="Agile BA",len="2 days",fmt="Live online, Sydney time",hero="teal",
 h1="Good analysis, in smaller pieces, at the right time",
 intro="Agile BA makes analysts effective inside agile and product teams: shaping the backlog, writing stories that carry real requirements, and keeping quality high at pace.",
 corners=["2 DAYS LIVE","BACKLOG TO DONE","STORIES THAT HOLD","QUALITY AT PACE"],
 band=("Fast isn't the same as right","Agile teams still need analysis. The skill is doing it in smaller pieces, just in time.",
  ("Building the wrong thing quickly","Thin stories, missing rules, and rework discovered in the sprint review."),
  ("Building the right thing at pace","A healthy backlog, clear acceptance criteria, and analysis that's ready just before it's needed.")),
 modules=[("Day 1, morning","What does a BA do in an agile team?","Working with product owners and developers without duplicating roles or slowing the team down."),
  ("Day 1, afternoon","From need to backlog","Discovery, story mapping and prioritising, so the backlog reflects what the business actually needs."),
  ("Day 2, morning","Stories that hold up","Stories, acceptance criteria and examples that survive contact with delivery."),
  ("Day 2, afternoon","Quality at pace","Refinement rhythm, readiness and done, and how to know the analysis is working.")],
 who=[("BAs moving into agile","Make the shift from documents to a living backlog."),("BAs already in agile teams","Sharpen your stories and your refinement."),("Product owners","See what good analysis adds to your team.")],
 takeaway="A practical way of working you can use in your next sprint.",
 related=None),
dict(slug="horizons",name="Agile Horizons",short="Agile Horizons",len="3 one-day sessions",fmt="Strategy, Initiative, Delivery",hero="navy",
 h1="Connect strategy to the sprint",
 intro="Agile Horizons is three one-day sessions, one for each level where value is created: Strategy, Initiative and Delivery. Take the one you need, or all three for the full line of sight.",
 corners=["3 HORIZONS","1 DAY EACH","TAKE ONE OR ALL","STRATEGY TO SPRINT"],
 band=("Value leaks between levels","Most programs don't fail at one level. They fail in the gaps between them.",
  ("Disconnected levels","Strategy that never reaches the backlog, initiatives with no clear outcome, delivery drifting from intent."),
  ("Connected levels","Goals that become a portfolio, initiatives framed around outcomes, delivery that stays aligned and measured.")),
 modules=[("Horizon 1, one day","Strategy","Connect business goals to a portfolio of change, so the right work gets funded."),
  ("Horizon 2, one day","Initiative","Frame initiatives with clear outcomes and scope, so teams know what success looks like."),
  ("Horizon 3, one day","Delivery","Keep delivery aligned, measured and moving, with evidence the outcome is being reached.")],
 who=[("Strategy and portfolio BAs","Start with Strategy, then Initiative."),("Project and initiative BAs","Start with Initiative, then Delivery."),("Delivery team BAs","Start with Delivery, and add Initiative to see the bigger picture.")],
 takeaway="A line of sight from strategy to the work in front of your team.",
 related=None),
dict(slug="ai",name="Practical AI for End-to-End Business Analysis",short="Practical AI",len="6 weeks",fmt="One live session every Thursday",hero="teal",
 h1="Make AI part of how you do business analysis",
 intro="A six-week program that applies generative and agentic AI to every stage of business analysis, on your own work, week by week, with the governance to stand behind what it produces.",
 corners=["6 WEEKS","EVERY THURSDAY","YOUR OWN WORK","GOVERNED AI"],
 band=("Trying AI once doesn't change how you work","Six weeks of applying it to real tasks, with time to fix what doesn't work, does.",
  ("Tried it once","A few prompts, mixed results, and no confidence in when to trust the output."),
  ("Works with it every week","AI at every stage of the lifecycle, repeatable workflows, and clear rules for what stays human.")),
 modules=[("Week 1","Foundations and guardrails","How the tools work, where they fail, and the governance that lets you use them at work."),
  ("Week 2","Discovery and elicitation","Preparing for and making sense of stakeholder conversations."),
  ("Week 3","Analysis and modelling","Processes, data and options, with AI as a thinking partner."),
  ("Week 4","Requirements and stories","Drafting, checking and improving requirements you can trace."),
  ("Week 5","Testing and validation","Scenarios, test cases and checking the solution meets the need."),
  ("Week 6","Communicating and your toolkit","Stakeholder communication, and packaging your own AI-assisted BA toolkit.")],
 who=[("Any working BA","Build AI into the work you already do."),("Senior BAs and leads","Set the standard for how your team uses AI."),("Consultants","Deliver faster without lowering the bar.")],
 takeaway="Your own AI-assisted BA toolkit, tested on real work over six weeks.",
 related=("Volume II, Chapter 5 and the prompt library","https://books.business-analyst.services/volume-2/")),
dict(slug="copilot",name="Business Analysts with Copilot",short="BAs with Copilot",len="1 day",fmt="Live online, Sydney time",hero="navy",
 h1="You already have Copilot. Make it work like a BA.",
 intro="Follow one case study through a business analyst's work, using Copilot naturally at each step. Build your own prompt collection as you go, and finish by building an agent.",
 corners=["1 DAY LIVE","ONE CASE STUDY","PROMPT COLLECTION","AGENT BUILDER"],
 band=("A licence isn't the same as a skill","Most organisations already pay for Copilot. Few analysts use it for more than summaries.",
  ("Copilot as a summariser","Meeting notes and the odd email draft, while the real analysis work stays manual."),
  ("Copilot as a BA tool","Used across documents, data, meetings and communication, with prompts you keep and reuse.")),
 modules=[("Morning","Meet the case study","One realistic piece of work that runs through the whole day."),
  ("Morning","Copilot through the BA day","Word, Excel, Teams and Outlook, each used where it helps the analysis."),
  ("Afternoon","Build your prompt collection","Capture the prompts that work in a collection you keep, drawing on BAS Prompt Forge."),
  ("Afternoon","Build your first agent","Use Agent Builder to turn a repeatable task into an agent of your own.")],
 who=[("BAs in Microsoft 365 organisations","Get value from a tool you already have."),("Practice leads","See what good Copilot use looks like before you roll it out."),("Teams starting with Copilot","Learn it together on one shared case study.")],
 takeaway="A personal prompt collection and a working agent of your own.",
 related=None),
dict(slug="rovo",name="Business Analysts with Rovo",short="BAs with Rovo",len="1 day",fmt="Live online, Sydney time",hero="teal",
 h1="From one agent to a team of agents, with a human in the loop",
 intro="In the morning, create a Rovo agent and learn to work alongside it. In the afternoon, build a multi-agent workflow across Jira and Confluence, with clear handoffs and human checkpoints.",
 corners=["1 DAY LIVE","JIRA AND CONFLUENCE","MULTI-AGENT","HUMAN IN THE LOOP"],
 band=("Agents change how a team works","Not just how one person works. That's why the design matters.",
  ("Agents bolted on","A chatbot nobody trusts, outputs nobody checks, and work that falls between tools."),
  ("Agents designed in","Each agent with a clear job, handoffs between them, and people where judgement matters.")),
 modules=[("Morning","Create an agent","Build and refine a Rovo agent for a real BA task."),
  ("Morning","Work alongside it","Human-agent collaboration, using a real public-sector engagement as the example."),
  ("Afternoon","Build the ecosystem","Several agents working across Jira and Confluence, each with a defined role."),
  ("Afternoon","Handoffs and checkpoints","Where work passes between agents, and where a person reviews before it moves on.")],
 who=[("BAs in Atlassian organisations","Put Rovo to work on your Jira and Confluence content."),("Practice leads","Design how agents fit your delivery model."),("Delivery leads","See where agents save time and where people must stay.")],
 takeaway="A working agent and a blueprint for a multi-agent BA workflow.",
 related=None),
]


DATES={
"leadership":[('2027-01-12', '12 to 13 Jan', 1195), ('2027-02-09', '9 to 10 Feb', 1995), ('2027-04-13', '13 to 14 Apr', 1995), ('2027-06-08', '8 to 9 Jun', 1995)],
"playbooks":[('2027-01-19', '19 Jan', 595), ('2027-02-16', '16 Feb', 995), ('2027-04-20', '20 Apr', 995), ('2027-06-15', '15 Jun', 995)],
"agile":[('2027-01-14', '14 to 15 Jan', 1195), ('2027-02-11', '11 to 12 Feb', 1995), ('2027-04-15', '15 to 16 Apr', 1995), ('2027-06-10', '10 to 11 Jun', 1995)],
"horizons":[('2027-01-20', 'Strategy, 20 Jan', 595), ('2027-01-21', 'Initiative, 21 Jan', 595), ('2027-01-22', 'Delivery, 22 Jan', 595), ('2027-02-17', 'Strategy, 17 Feb', 995), ('2027-02-18', 'Initiative, 18 Feb', 995), ('2027-02-19', 'Delivery, 19 Feb', 995), ('2027-04-21', 'Strategy, 21 Apr', 995), ('2027-04-22', 'Initiative, 22 Apr', 995), ('2027-04-23', 'Delivery, 23 Apr', 995), ('2027-06-16', 'Strategy, 16 Jun', 995), ('2027-06-17', 'Initiative, 17 Jun', 995), ('2027-06-18', 'Delivery, 18 Jun', 995)],
"ai":[('2027-01-14', 'Thursdays 14 Jan to 18 Feb', 1495), ('2027-02-25', 'Thursdays 25 Feb to 1 Apr', 2495), ('2027-04-08', 'Thursdays 8 Apr to 13 May', 2495), ('2027-05-20', 'Thursdays 20 May to 24 Jun', 2495)],
"copilot":[('2027-01-27', '27 Jan', 595), ('2027-02-23', '23 Feb', 995), ('2027-04-27', '27 Apr', 995), ('2027-06-22', '22 Jun', 995)],
"rovo":[('2027-01-28', '28 Jan', 595), ('2027-02-24', '24 Feb', 995), ('2027-04-28', '28 Apr', 995), ('2027-06-23', '23 Jun', 995)],
}
def dates_block(c):
    rows="".join(f'<li data-d="{d}"><span>{E(l)}</span><b>A${p:,}</b>{"<em>Founding price</em>" if d<"2027-02" else "<em></em>"}<a href="{BOOK}">Book</a></li>' for d,l,p in DATES[c["slug"]])
    return f'<ul class="dl" id="dl">{rows}</ul><p class="dl-none" id="dl-none" hidden>No upcoming dates listed. Email gday@business-analyst.services to hear about the next cohort.</p><script>{{const n=new Date(),t=n.getFullYear()+"-"+String(n.getMonth()+1).padStart(2,"0")+"-"+String(n.getDate()).padStart(2,"0");let k=0;document.querySelectorAll("#dl li").forEach(l=>{{if(l.dataset.d<t)l.remove();else k++}});if(!k)document.getElementById("dl-none").hidden=false}}</script>'

def enquiry(course):
    return f"""<section class="enq" id="enquire"><div class="wrap"><div class="eg"><div><h2>Not ready to book?</h2><p>Tell us what you need and we'll reply within one business day. Ask to hear about the next dates, or ask about group pricing and in-house delivery for teams of three or more.</p></div>
<form class="ef" data-course="{E(course)}" novalidate>
<label>Name<input name="name" id="en-name" autocomplete="name" required></label>
<label>Work email<input name="email" id="en-email" type="email" autocomplete="email" required></label>
<label>Organisation <span>(optional)</span><input name="org" id="en-org" autocomplete="organization"></label>
<label>I'd like to<select name="want" id="en-want"><option>Hear about the next dates</option><option>Ask about team pricing</option><option>Talk about in-house delivery</option><option>Ask a question</option></select></label>
<label>Message <span>(optional)</span><textarea name="msg" id="en-msg" rows="3"></textarea></label>
<input name="company_url" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
<button type="submit">Send</button><p class="es" role="status"></p></form></div></div></section>"""
ENQ_CSS=""".enq{padding:72px 0;background:var(--soft)}.eg{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:40px}
.enq h2{font-size:clamp(30px,4vw,44px);color:var(--ink)}.enq p{max-width:50ch}
.ef{display:grid;gap:14px;background:#fff;padding:26px}.ef label{display:grid;gap:6px;font-weight:600;color:var(--ink);font-size:15px}.ef label span{font-weight:400;color:var(--mut)}
.ef input,.ef select,.ef textarea{font:16px Inter,sans-serif;padding:11px 12px;border:2px solid var(--line);min-height:46px;width:100%}
.ef input:focus,.ef select:focus,.ef textarea:focus{outline:3px solid var(--coral);outline-offset:1px;border-color:var(--navy)}
.ef button{justify-self:start;background:var(--coral);color:#fff;border:0;font:700 16px Archivo,sans-serif;min-height:48px;padding:0 26px;cursor:pointer}
.hp{position:absolute;left:-9999px}.es{margin:0;font-weight:600;color:var(--ink)}
@media(max-width:860px){.eg{grid-template-columns:minmax(0,1fr)}}"""
ENQ_JS=r"""<script>{
const q=location.search;if(q){document.querySelectorAll('a[href^="https://courses.business-analyst.services"],a[href^="https://events.humanitix.com"]').forEach(a=>{const u=new URL(a.href);new URLSearchParams(q).forEach((v,k)=>{if(k.startsWith("utm_"))u.searchParams.set(k,v)});a.href=u})}
document.querySelectorAll("form.ef").forEach(f=>f.addEventListener("submit",async e=>{e.preventDefault();const st=f.querySelector(".es");
 const d=Object.fromEntries(new FormData(f));d.course=f.dataset.course;d.page=location.pathname;d.utm=q;
 if(!d.name||!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.email)){st.textContent="Please add your name and a valid email.";return}
 st.textContent="Sending…";
 try{const r=await fetch("/api/enquire",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(d)});if(!r.ok)throw 0;st.textContent="Thanks, we'll be in touch within one business day.";f.reset()}
 catch(_){const b=encodeURIComponent(`${d.want}\nCourse: ${d.course}\nName: ${d.name}\nOrganisation: ${d.org||""}\n\n${d.msg||""}`);st.innerHTML='We couldn\'t send that here. <a href="mailto:gday@business-analyst.services?subject='+encodeURIComponent("Course enquiry: "+d.course)+'&body='+b+'">Email it to us instead</a>, or write to gday@business-analyst.services.'}
}))}</script>"""

def arc(cx,cy,R,r,a0,a1):
    p=lambda rad,a:(cx+rad*math.cos(math.radians(a)),cy+rad*math.sin(math.radians(a)))
    x1,y1=p(R,a0);x2,y2=p(R,a1);x3,y3=p(r,a1);x4,y4=p(r,a0)
    lg=1 if a1-a0>180 else 0
    return f"M{x1:.1f},{y1:.1f} A{R},{R} 0 {lg} 1 {x2:.1f},{y2:.1f} L{x3:.1f},{y3:.1f} A{r},{r} 0 {lg} 0 {x4:.1f},{y4:.1f}Z"

def cover(c,big=True):
    n=len(c["modules"]);cx,cy,R,r=170,200,118,70;g=4;s=360/n;out=[]
    for i,m in enumerate(c["modules"]):
        a0=-90+i*s+g/2;a1=-90+(i+1)*s-g/2;col=PAL[i%len(PAL)]
        out.append(f'<path d="{arc(cx,cy,R,r,a0,a1)}" fill="{col}"/>')
        am=math.radians((a0+a1)/2);tx=cx+(R+r)/2*math.cos(am);ty=cy+(R+r)/2*math.sin(am)
        out.append(f'<text x="{tx:.1f}" y="{ty+6:.1f}" text-anchor="middle" font-size="17" font-weight="800" fill="#fff">{i+1:02d}</text>')
    words=c["short"].split();lines=[];cur=""
    for w in words:
        if len(cur+" "+w)>11 and cur: lines.append(cur);cur=w
        else: cur=(cur+" "+w).strip()
    lines.append(cur)
    t0=cy-(len(lines)-1)*10
    title="".join(f'<text x="{cx}" y="{t0+i*20+5:.0f}" text-anchor="middle" font-size="17" font-weight="800" fill="#17305a">{E(l)}</text>' for i,l in enumerate(lines))
    k=c["corners"]
    corner=f'''<text x="24" y="40" font-size="11" font-weight="800" fill="#17305a">{E(k[0])}</text><text x="316" y="40" text-anchor="end" font-size="11" font-weight="800" fill="#17305a">{E(k[1])}</text>
<text x="24" y="352" font-size="11" font-weight="800" fill="#17305a">{E(k[2])}</text><text x="316" y="352" text-anchor="end" font-size="11" font-weight="800" fill="#17305a">{E(k[3])}</text>'''
    return f'''<svg viewBox="0 0 352 452" role="img" aria-label="{E(c['name'])} course cover, a wheel of {n} numbered parts">
<rect x="12" y="12" width="340" height="440" fill="#dfe6ec"/><rect x="6" y="6" width="340" height="440" fill="#eef3f6"/>
<rect width="340" height="440" fill="#f8fafb" stroke="#d5dde4"/>
<g font-family="Archivo,Inter,sans-serif">{''.join(out)}<circle cx="{cx}" cy="{cy}" r="{r-6}" fill="#fff"/>{title}{corner}
<circle cx="170" cy="382" r="16" fill="#17305a"/><text x="170" y="387" text-anchor="middle" font-size="11" font-weight="800" fill="#fff">BAS</text>
<text x="170" y="420" text-anchor="middle" font-size="15" fill="#17305a" font-family="Inter,sans-serif">Business Analyst Services</text></g></svg>'''

def strip(c):
    items="".join(f'<li style="--c:{PAL[i%len(PAL)]}"><span class="sl">{E(m[0])}</span><b>{E(m[1])}</b></li>' for i,m in enumerate(c["modules"]))
    return f'<ol class="strip">{items}</ol>'

CSS='''<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light;--navy:#17305a;--teal:#5cbfa5;--coral:#dc6a54;--ink:#17305a;--body:#2b3a52;--mut:#5a6880;--line:#dbe3ea;--soft:#f3f7f9}
*{box-sizing:border-box;min-width:0}body{margin:0;background:#fff;color:var(--body);font:17px/1.6 Inter,system-ui,sans-serif;overflow-x:clip}
h1,h2,h3{font-family:Archivo,Inter,sans-serif;margin:0;line-height:1.05;color:inherit}
.wrap{max-width:1180px;margin:0 auto;padding:0 24px}a{color:inherit}
.btn{display:inline-flex;align-items:center;min-height:48px;padding:0 22px;font:700 16px Archivo,sans-serif;text-decoration:none;border:2px solid currentColor}
.btn.solid{background:var(--navy);color:#fff;border-color:var(--navy)}.btn.coral{background:var(--coral);color:#fff;border-color:var(--coral)}
a:focus-visible{outline:3px solid var(--coral);outline-offset:3px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
.hero{padding:22px 0 64px}.hero.teal{background:var(--teal);color:var(--navy)}.hero.navy{background:var(--navy);color:#fff}
.top{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;align-items:center;padding-bottom:40px;font-size:16px}
.top b{font-family:Archivo,sans-serif}.top nav{display:flex;gap:22px;flex-wrap:wrap}.top a{text-decoration:none}
.hg{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:48px;align-items:center}
.hero h1{font-size:clamp(38px,5.4vw,60px);font-weight:800}
.hero p{font-size:18px;max-width:56ch;margin:22px 0 26px}.hero .row{display:flex;flex-wrap:wrap;gap:12px}
.hero.navy .btn:not(.coral){color:#fff}.facts{font-size:15px;margin-top:22px !important;opacity:.9}
.cov{max-width:380px;justify-self:center;width:100%;filter:drop-shadow(0 18px 30px #0b1a3340);transform:rotate(-2deg)}
@media(max-width:860px){.hg{grid-template-columns:minmax(0,1fr)}.cov{max-width:300px}}
.band{background:var(--navy);color:#fff;padding:72px 0}.hero.navy+.band{background:var(--soft);color:var(--ink)}
.band h2{font-size:clamp(30px,4vw,44px);max-width:20ch}.band>.wrap>p{max-width:60ch;margin:16px 0 32px}
.vs{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0}
.vs div{padding:26px}.vs .a{background:#ffffff14;border:1px solid #ffffff2e}.hero.navy+.band .vs .a{background:#fff;border-color:var(--line)}
.vs .b{background:var(--teal);color:#0f2a2a}.vs h3{font-size:22px;margin-bottom:8px}.vs p{margin:0}
@media(max-width:700px){.vs{grid-template-columns:minmax(0,1fr)}}
.mods{padding:72px 0}.mods h2,.who h2{font-size:clamp(30px,4vw,44px);color:var(--ink)}
.mods>.wrap>p{max-width:60ch;color:var(--mut);margin:14px 0 0}
.strip{list-style:none;padding:0;margin:32px 0 8px;display:flex;flex-wrap:wrap;gap:4px}
.strip li{flex:1 1 150px;background:var(--c);color:#fff;padding:14px 16px;min-height:96px;display:flex;flex-direction:column;gap:6px}
.strip .sl{font-size:12px;font-weight:600;opacity:.9}.strip b{font:700 16px/1.2 Archivo,sans-serif}
.fig{margin:8px 0 28px}.fig svg{display:block;width:100%;height:auto;max-width:980px}
.cards{display:grid;gap:0;margin-top:28px}
.card{display:grid;grid-template-columns:80px minmax(0,1fr);gap:20px;padding:26px 0;border-top:1px solid var(--line)}
.num{width:56px;height:56px;display:grid;place-items:center;font:800 24px Archivo,sans-serif;color:#fff}
.card h3{font-size:24px;color:var(--ink)}.card .sl{display:block;font-weight:600;color:var(--mut);font-size:14px;margin:6px 0}.card p{margin:0}
.who{background:var(--soft);padding:72px 0}
.ws{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:20px;margin-top:28px}
.ws div{background:#fff;padding:24px;border-top:4px solid var(--teal)}.ws h3{font-size:20px;color:var(--ink);margin-bottom:8px}.ws p{margin:0}
.take{margin-top:32px;background:var(--navy);color:#fff;padding:26px 28px;display:flex;flex-wrap:wrap;gap:12px 28px;align-items:center;justify-content:space-between}
.take p{margin:0;max-width:60ch;font-size:18px}.take b{font-family:Archivo,sans-serif;color:var(--teal);display:block;font-size:14px}
.cta{background:var(--teal);color:var(--navy);padding:72px 0}.cta h2{font-size:clamp(30px,4vw,44px)}.cta p{max-width:56ch;margin:14px 0 24px}
.dl{list-style:none;padding:0;margin:8px 0 0;display:grid;gap:8px;max-width:760px}
.dl li{display:grid;grid-template-columns:minmax(0,1fr) auto auto auto;gap:14px;align-items:center;background:#fff;padding:10px 10px 10px 18px}
.dl b{font:800 18px Archivo,sans-serif}.dl em{font-style:normal;font-size:13px;font-weight:600;color:var(--coral)}
.dl a{background:var(--navy);color:#fff;text-decoration:none;font:700 15px Archivo,sans-serif;padding:0 18px;min-height:44px;display:inline-flex;align-items:center}
@media(max-width:560px){.dl li{grid-template-columns:minmax(0,1fr) auto;}.dl em{grid-column:1}}
.more{padding:56px 0}.more h2{font-size:24px;color:var(--ink);margin-bottom:18px}
.ml{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:12px}
.ml a{display:flex;gap:14px;align-items:center;padding:12px;border:1px solid var(--line);text-decoration:none;font:700 16px Archivo,sans-serif;color:var(--ink)}
.ml a:hover{border-color:var(--navy)}.ml svg{width:46px;flex:none}
footer{border-top:1px solid var(--line);padding:24px 0;font-size:14px;color:var(--mut)}footer .wrap{display:flex;flex-wrap:wrap;gap:16px;justify-content:space-between}
</style>'''
CSS=CSS.replace('</style>',ENQ_CSS+'\n</style>')

def cover(c,big=True): return vis.cover(c['slug'],c['short'],c['corners'])
def page(c):
    nav='<nav><a href="../index.html">Course guide</a><a href="#inside">What\'s inside</a><a href="#who">Who it\'s for</a><a href="#book">Book</a></nav>'
    cards="".join(f'<article class="card"><div class="num" style="background:{PAL[i%len(PAL)]}">{i+1}</div><div><h3>{E(m[1])}</h3><span class="sl">{E(m[0])}</span><p>{E(m[2])}</p></div></article>' for i,m in enumerate(c["modules"]))
    who="".join(f'<div><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a,b in c["who"])
    b=c["band"]
    rel=f'<a class="btn" href="{c["related"][1]}">From the books: {E(c["related"][0])}</a>' if c["related"] else ""
    others="".join(f'<a href="{o["slug"]}.html">{cover(o)}<span>{E(o["name"])}</span></a>' for o in C if o is not c)
    mid=f'{len(c["modules"])} parts, built in order' if c["slug"]!="horizons" else "Three horizons, one line of sight"
    return f'''<!DOCTYPE html><html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(c["name"])} | BAS courses</title>
<meta name="description" content="{E(c["intro"])}"><meta property="og:title" content="{E(c["name"])} | Business Analyst Services"><meta property="og:description" content="{E(c["intro"])}"><meta property="og:image" content="{SITE}/og/{c["slug"]}.png"><meta property="og:url" content="{SITE}/courses/{c["slug"]}.html"><meta name="twitter:card" content="summary_large_image"><link rel="canonical" href="{SITE}/courses/{c["slug"]}.html">
<meta name="claude:search" content="Course page for {E(c['name'])} from Business Analyst Services: what it covers, how it is structured, who it is for and what you leave with. Shows upcoming dates with prices and booking links. Styled like the BAS books site with a unique course cover and diagrams.">
{CSS}</head><body>
<header class="hero {c["hero"]}"><div class="wrap">
<div class="top"><b>Business Analyst Services · Courses</b>{nav}</div>
<div class="hg"><div><h1>{E(c["h1"])}</h1><p>{E(c["intro"])}</p>
<div class="row"><a class="btn {'solid' if c['hero']=='teal' else 'coral'}" href="{BOOK}">See dates and book</a><a class="btn" href="#inside">See what's inside</a></div>
<p class="facts">{E(c["name"])}. {E(c["len"])}. {E(c["fmt"])}.</p></div>
<div class="cov">{cover(c)}</div></div></div></header>
<section class="band"><div class="wrap"><h2>{E(b[0])}</h2><p>{E(b[1])}</p>
{vis.BAND[c["slug"]]()}<div class="vs"><div class="a"><h3>{E(b[2][0])}</h3><p>{E(b[2][1])}</p></div><div class="b"><h3>{E(b[3][0])}</h3><p>{E(b[3][1])}</p></div></div></div></section>
<section class="mods" id="inside"><div class="wrap"><h2>{mid}</h2><p>Each part answers a question you'll recognise from your own work.</p>{vis.STRUCT[c["slug"]]()}<div class="cards">{cards}</div></div></section>
<section class="who" id="who"><div class="wrap"><h2>Who it's for</h2><div class="ws">{who}</div>
<div class="take"><p><b>You leave with</b>{E(c["takeaway"])}</p>{rel.replace('class="btn"','class="btn" style="color:#fff"')}</div></div></section>
<section class="cta" id="book"><div class="wrap"><h2>Book {E(c["name"])}</h2><p>Upcoming dates. Prices in AUD; January cohorts are at founding prices. Teams of three or more can ask about group pricing or in-house delivery.</p>{dates_block(c)}</div></section>
{enquiry(c["name"])}
<section class="more"><div class="wrap"><h2>Other courses</h2><div class="ml">{others}</div></div></section>
<footer><div class="wrap"><span>© 2026 Business Analyst Services. All rights reserved.</span><span>gday@business-analyst.services · <a href="../index.html">Course guide</a> · <a href="https://books.business-analyst.services/">The books</a></span></div></footer>
{ENQ_JS}</body></html>'''

for c in C:
    open(f"{OUT}/{c['slug']}.html","w").write(page(c))
# covers strip for guide
open("/home/claude/gen/covers.js","w").write("const COVERS="+__import__("json").dumps({c["slug"]:cover(c) for c in C})+";")
print("ok")
