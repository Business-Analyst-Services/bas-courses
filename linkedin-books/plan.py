# Book posts: 8:30 am Sydney. Tuesdays 5, 12, 19 Jan (January course posts are Mon/Wed/Fri), then every Wednesday 27 Jan to 30 Jun 2027.
# Links go to books.business-analyst.services with UTM tags (campaign books-2027-h1).
# Facts only from the books site. Posts about Volume II link to its page and avoid
# "draft"/"coming soon" wording, because scheduled LinkedIn posts can't be edited.
import json
B="https://books.business-analyst.services"
def L(page,slug,anchor=""):
    return f"{B}/{page}?utm_source=linkedin&utm_medium=social&utm_campaign=books-2027-h1&utm_content={slug}{anchor}"
H1="#BusinessAnalysis #BAPractice"
P=[]
def add(date,pillar,title,img,text=None,brief="",note=""):
    P.append(dict(date=date,pillar=pillar,title=title,img=img,text=text,brief=brief,note=note))

add("2027-01-05","Both volumes","Start with the question you have","b-questions",f"""Most BA practice conversations start with a question, not a framework.

The two volumes of the Business Analyst Practice Leadership Model are built around five of them:

1. Are our analysts involved early enough to matter?
2. How much analysis does this piece of work need?
3. Should we build a centre of excellence?
4. Do we have enough analysts for next quarter?
5. How do we use AI in a way we can stand behind?

Volume I answers the first three. Volume II answers the last two.

The books site works the same way. Pick your question and it takes you to the chapter that answers it.

Start with your question:
{L("","questions")}

{H1} #Leadership""")

add("2027-01-12","Volume I","Shaping decisions or writing them up?","b-return",f"""Are your analysts shaping decisions, or writing them up?

That's the question Chapter 1 of Volume I opens with.

The argument is simple. Analysis is worth most before the money is committed, while it can still change what gets funded. After that, it mostly improves how the chosen thing gets delivered.

The book models an analyst's return at roughly 10 to 20 times before funding and 1 to 3 times after, with a conservative base case of about 7.5 times.

It's a model to test against your own portfolio, not a guarantee. The direction matters more than the exact number: put analysts in the room before the money is spent.

The chapter also sets out six ways a high-leverage BA role differs from a delivery role.

Read about Volume I:
{L("volume-1/","v1-return","#book")}

{H1} #PortfolioManagement""")

add("2027-01-19","Volume I","Forty pages or four?","b-tiers",f"""Why does a small change get forty pages of analysis, and a huge one get four?

Usually because nobody decided how much analysis the work needed. The team did what it always does, or what the template asked for.

Chapter 2 of Volume I sets out a simpler delivery model:
- Two foundations that every initiative gets
- Then Bronze, Silver or Gold to set the depth of analysis

Bronze when the work scores mostly small. Gold when it scores mostly large. Silver in between.

The point isn't less analysis. It's the right amount, decided before the work starts.

See the three tiers:
{L("volume-1/","v1-tiers","#tiers")}

{H1} #DeliveryManagement""")

add("2027-01-27","Volume I","The tier test in one minute","b-tier-test",f"""Here's the tier test from Volume I in one minute.

Score the initiative on five factors as small, medium or large. Then:
- Mostly small: Bronze
- Mostly medium: Silver
- Mostly large, or any two large scores: Gold
- Borderline? Go up a tier.

The "any two large" rule is the one I'd underline. Two large factors in one initiative are enough to need full depth, even when everything else looks simple.

Going up a tier when you're unsure costs less than finding out halfway through delivery that the work was under-analysed.

Each tier has its own delivery pack in the book, so the decision turns straight into a set of templates.

Try the tier test:
{L("volume-1/","v1-tier-test","#tiers")}

{H1} #ProjectManagement""")

add("2027-02-03","Volume II","29 days short","b-gap",f"""Do you have enough analysts for next quarter?

It's a hard question to answer with a number. Chapter 1 of Volume II is about getting one.

The worked example is a practice of eight analysts:
- Demand next quarter: 375 BA days
- Plannable supply: 346 BA days
- Shortfall: 29 days

Once the gap is a number, the conversation changes. It stops being "the BA team is stretched" and becomes "we're 29 days short, so which work moves?"

Without that number, as the chapter puts it, the practice gets staffed by whoever asks loudest.

The figures are illustrative. The method is the point.

See the capacity example:
{L("volume-2/","v2-gap")}

{H1} #CapacityPlanning""")

add("2027-02-10","Volume II","Defer, descale, rebalance","b-moves",f"""You're 29 BA days short next quarter. What do you do?

The worked example in Volume II gives the portfolio forum three moves:
1. Defer: move one piece of shaping work to next quarter (frees 18 days)
2. Descale: check each change request before committing effort (aims to save 10 days)
3. Rebalance: move 11 days from an overloaded analyst to one with capacity

Look at the third one. Rebalancing fixes who is overloaded, but the total gap stays the same. Only deferring and descaling shrink it.

That's why capacity decisions belong in the portfolio forum, not only inside the BA team. The team can rebalance on its own. Deferring work needs the people who own that work.

See the worked example:
{L("volume-2/","v2-moves")}

{H1} #CapacityPlanning""")

add("2027-02-17","Volume I","When your best analyst leaves","b-coe",f"""What happens when your best analyst leaves?

If the honest answer is "their way of working leaves with them", the practice depends on people, not standards.

Chapter 3 of Volume I is about scaling through a Business Analysis Centre of Excellence:
- What it costs and what it returns
- A 24-month build
- When not to build one
- Two composite case studies

"When not to build one" is the section I'd read first. A centre of excellence isn't the right answer for every organisation.

Five playbooks in the chapter take you from a readiness check through to reporting the value.

Read about Chapter 3:
{L("volume-1/","v1-coe","#playbooks")}

{H1} #CentreOfExcellence""")

add("2027-02-24","Volume I","26 templates, each filled in","b-templates",f"""Templates are easy to find. Filled-in examples aren't.

Volume I has 26 templates, and each one is shown twice: empty, and filled in with a worked example from a named industry.

They build up with the tiers:
- 2 foundation templates for every initiative
- 4 for Bronze
- 8 more for Silver
- 12 more for Gold

So a Bronze piece of work needs six documents, not twenty-six. Gold earns the full set.

A filled-in example is what makes a template usable. You can see straight away what good looks like and how much detail is enough.

See the templates:
{L("volume-1/","v1-templates","#templates")}

{H1} #Templates""")

add("2027-03-03","Volume II","Five things every prompt should do","b-prompt-rules",f"""What makes an AI prompt safe enough to use on real BA work?

In the BA Prompt Forge Playbook in Volume II, every prompt is built to do five things:
1. Ask questions before it writes
2. Flag what it can't verify
3. Explain its reasoning and sources
4. Stop if real personal data appears
5. Fix the shape of the output so it can be checked

None of these make the AI smarter. They make its output easier to check, and that's what lets a BA put their name to it.

Pick one prompt you use every week and count how many of the five it does.

See how the prompts are built:
{L("volume-2/","v2-prompt-rules","#prompts")}

{H1} #AI #PromptEngineering""")

add("2027-03-10","Volume I","A project vision on one page","b-vision",f"""Can you fit a project's vision on one page?

The Project Vision template in Volume I does it in five panels:
1. Demand and context
2. Problem framing
3. Solution direction
4. Measures of success
5. Sign-off

The worked example in the book is a retail bank's digital onboarding.

One page forces the hard choices early. If the problem framing and the measures of success don't line up, you find out before anyone writes a requirement.

The Project Vision Builder playbook walks you through filling it in.

See the template:
{L("volume-1/","v1-vision","#templates")}

{H1} #ProjectManagement""")

add("2027-03-17","Both volumes","Read it your way","b-paths",f"""You don't need to read a practice book cover to cover.

Both volumes of the Business Analyst Practice Leadership Model come with reading paths.

Volume I
- Executives: Part I
- Practising analysts: Chapters 1 and 2, then the Chapter 2 playbooks
- Practice leads: Part I with extra time on Chapter 3, then its five playbooks

Volume II
- Practice leads: all six chapters, starting with capacity and allocation
- Practising analysts: Chapters 3, 4 and 5, plus two playbooks in week one
- Executives and sponsors: the Introduction, Chapters 1 and 6, and the Closing

Pick your path and start there.

Find your path:
{L("","paths")}

{H1} #Leadership""")

add("2027-03-24","Volume II","150 prompts and a scorecard","b-library",f"""A prompt library only helps if the team trusts it.

The BA Prompt Forge Playbook in Volume II covers 50 BA services with three prompts each, 150 in all.

It also includes the parts that usually get skipped:
- A ten-point scorecard for judging what a prompt produces
- Guidance on running the library as a shared team asset, not one person's folder

The prompts are licensed CC BY 4.0, so you can adapt them for your own team as long as you credit the source.

See the prompt library:
{L("volume-2/","v2-library","#prompts")}

{H1} #AI #PromptEngineering""")

# April to June: written by the scheduled batch tasks (LinkedIn schedules 3 months ahead).
later=[
("2027-03-31","Volume I","High-leverage vs delivery role","Chapter 1's six ways a high-leverage BA role differs from a delivery role. Volume I #book."),
("2027-04-07","Volume I","When not to build a centre of excellence","Chapter 3: not every organisation needs a BACOE; the BACOE Readiness Diagnostic. Volume I #playbooks."),
("2027-04-14","Volume I","A 24-month CoE build","Chapter 3's 24-month build and the BACOE Business Case Builder / Operating Model Designer. Volume I #playbooks."),
("2027-04-21","Volume II","The Context Pack","Volume II playbook Context Pack (only its name is public: describe it only as far as the page does). Volume II #playbooks."),
("2027-04-28","Volume I","12 playbooks, three workflows","Check your BA roles / Deliver at the right depth / Build a centre of excellence. Volume I #playbooks."),
("2027-05-05","Volume I","What is your practice worth?","Business Analyst Value Generator and BACOE Value Reporting Generator playbooks. Volume I #playbooks."),
("2027-05-12","Volume II","A ten-point prompt scorecard","Judging AI output before it goes in a document. Volume II #prompts."),
("2027-05-19","Volume II","Team types and role boundaries","Team Type Profiler and Role Boundary Negotiator, run in week one. Volume II #playbooks."),
("2027-05-26","Volume I","Reading the return figures honestly","10-20x before funding, 1-3x after, 7.5x base case: a model to test, how to test it on your own portfolio. Volume I #book."),
("2027-06-02","Volume II","Volume II update","If Volume II is published (check the Volume II page and Amazon): launch post with where to buy. If not: one idea from Volume II plus 'Get release news' (#contact)."),
("2027-06-09","Volume I","Gold isn't better than Bronze","The tier is about fit, not quality; over-analysis is a cost too. Volume I #tiers."),
("2027-06-16","Volume II","The portfolio forum","Where capacity decisions get made: defer and descale need the work's owners. Volume II page."),
("2027-06-23","Volume II","One operating rhythm","Twenty one-page playbooks (inputs, steps, outputs) that fit one operating rhythm for a practice lead. Volume II #playbooks."),
("2027-06-30","Both volumes","Set it up, then run it","Half-year wrap: Volume I to set up a practice, Volume II to run it; start with the question you have. Home page."),
]
for d,p,t,b in later: add(d,p,t,None,None,brief=b)
json.dump(P,open("plan.json","w"),indent=1,ensure_ascii=False)
print(len(P),"posts;",sum(1 for x in P if x["text"]),"written")
for x in P:
    if x["text"]: print(x["date"],len(x["text"]),"chars")
