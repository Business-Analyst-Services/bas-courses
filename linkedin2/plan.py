import json
U=lambda p,k:f"https://guide.business-analyst.services/{p}?utm_source=linkedin&utm_medium=social&utm_campaign=courses-2027-h1&utm_content={k}"
G=lambda k:U("",k)
C=lambda s,k=None:U(f"courses/{s}.html",k or s)
P=[]  # date, pillar, title, image, text (None = written later)
def add(date,pillar,title,img,text=None,note=""):P.append(dict(date=date,pillar=pillar,title=title,img=img,text=text,note=note))

add("2027-02-02","Course","BA Leadership, 9 to 10 Feb","leadership-feb",f"""Most BA practice problems aren't people problems. They're setup problems.

Analysts sitting in the wrong place. Every piece of work getting the same effort. No way to plan capacity. No clear story about what the practice is worth.

BA Leadership is two days on fixing the setup:
1. Where should our analysts sit?
2. How much analysis does this work need?
3. Do we have enough analysts for next quarter?
4. How do we show what the practice is worth?

You leave with a practice plan for your own team, built on the Business Analyst Practice Leadership Model from Volume 1.

Live online, 9 to 10 February. A$1,995.

Dates and booking: {C('leadership','leadership-feb')}

#BusinessAnalysis #BAPractice #Leadership""")

add("2027-02-04","Course","Agile BA, 11 to 12 Feb","agile-feb",f"""A user story is a promise to have a conversation. Too often the conversation never happens.

That's where the rework comes from: missing business rules, vague acceptance criteria, and surprises in the sprint review.

Agile BA is two days on doing analysis in smaller pieces, just in time:
→ What a BA actually does in an agile team
→ Getting from a need to a healthy backlog
→ Stories that hold up, with clear acceptance criteria
→ Keeping quality high at pace

For BAs moving into agile, BAs already in agile teams, and product owners who want stronger stories.

Live online, 11 to 12 February. A$1,995.

Dates and booking: {C('agile','agile-feb')}

#AgileBA #BusinessAnalysis #ProductOwner""")

add("2027-02-09","Course","BA Playbooks, 16 Feb","playbooks-feb",f"""Templates don't change how a team works. Using them does.

BA Playbooks is one day where you run six playbooks on a realistic scenario with an AI assistant, and turn 12 templates into your own worked examples:
→ As-Is and To-Be process maps and KPI trees
→ A stakeholder register and traceable requirements
→ Solution options, a cost-benefit view and the change it needs
→ Your own playbook agent, built live in ChatGPT, Gemini, Copilot or Claude

Two rules from the start: every AI output gets a peer review, and sensitive data never goes in.

Two weeks later, I check in to see what you've put to work.

Live online, 16 February. A$995.

Dates and booking: {C('playbooks','playbooks-feb')}

#BusinessAnalysis #Playbooks #AIforBA""")

add("2027-02-11","Course","Agile Horizons, 17 to 19 Feb","horizons-feb",f"""Ask a delivery team which strategic goal their sprint supports. If the answer takes a while, the line of sight is broken.

Agile Horizons is three one-day sessions, one for each level where value is created:
→ Strategy (17 February): goals that become a portfolio
→ Initiative (18 February): initiatives framed around outcomes
→ Delivery (19 February): delivery that stays aligned and measured

Take the one that matches your role, or all three to connect strategy to the sprint.

Live online. A$995 a day.

Dates and booking: {C('horizons','horizons-feb')}

#AgileBA #BusinessAnalysis #Strategy #Portfolio""")

add("2027-02-16","Course","Copilot (23 Feb) and Rovo (24 Feb)","copilot-feb",f"""Two tools, two different jobs for a BA.

Microsoft Copilot works where your documents, data, meetings and email live. Atlassian Rovo works where your backlog and team knowledge live.

→ Business Analysts with Copilot, Tuesday 23 February
Follow one case study through a BA's work, build your own prompt collection, and finish with a working agent.
{C('copilot','copilot-feb')}

→ Business Analysts with Rovo, Wednesday 24 February
Build a Rovo agent in the morning, then a multi-agent workflow across Jira and Confluence with human checkpoints in the afternoon.
{C('rovo','rovo-feb')}

Live online. A$995 each. If your organisation uses both, the two days work as a pair.

#Copilot #Rovo #AIforBA #BusinessAnalysis""")

add("2027-02-18","Course","Practical AI, cohort 2 from 25 Feb","ai-feb",f"""One workshop won't change how you use AI. Six weeks of practice on your own work will.

The next Practical AI cohort starts Thursday 25 February. One stage of the BA lifecycle each week:
Week 1: foundations and guardrails
Week 2: discovery and elicitation
Week 3: analysis and modelling
Week 4: requirements and stories
Week 5: testing and validation
Week 6: communicating, and your toolkit

You try each technique on real tasks, fix what didn't work, and finish with your own AI-assisted toolkit and clear rules for what stays human.

Thursdays, 25 February to 1 April, live online. A$2,495.

Dates and booking: {C('ai','ai-feb')}

#AIforBA #BusinessAnalysis #GenerativeAI""")

add("2027-02-23","AI in practice","Peer review every AI output","card-peer-review",f"""The most useful AI rule I give analysts isn't about prompts.

It's this: every AI output gets a second pair of human eyes before it goes anywhere.

Not because the AI is always wrong. Because it's confidently wrong often enough that you can't tell which time this is.

In practice that means:
→ A colleague reviews the AI draft the same way they'd review yours
→ The reviewer checks it against the source, not just for sense
→ Anything going to a stakeholder has a named human owner

The second rule is just as simple: sensitive data never goes in. If you wouldn't email it to a stranger, don't paste it into a chat window.

What rules has your team set for AI work?

#AIforBA #BusinessAnalysis #AIGovernance""")

add("2027-02-25","Practice insight","Effort should match the work","card-effort",f"""Not every piece of work deserves the same amount of analysis.

A small change to a report and a new customer platform shouldn't go through the same process. But in many teams they do, because nobody has agreed how to tell them apart.

The result is predictable: small work gets slowed down by heavy process, and big work gets too little.

A simple fix is to agree a few levels of analysis effort, and what each one includes, before the work arrives. Then the first conversation about any piece of work is which level it needs.

It's one of the four questions in the Business Analyst Practice Leadership Model: how much analysis does this work need?

How does your team decide?

#BAPractice #BusinessAnalysis #Leadership""")

add("2027-03-02","Practice insight","A playbook on the shelf vs in use","card-playbook",f"""Every BA team I've worked with has templates. Far fewer have a way of working.

The difference is whether people reach for the playbook on a busy Tuesday, or fill in the template at the end to tick a box.

Three things make playbooks stick:
→ They're short enough to use in the moment
→ Each one comes with a worked example, not just a blank template
→ The team uses them on real work together, at least once

That last one matters most. A playbook you've used on a live problem is one you'll use again.

What's the one template your team actually uses?

#BusinessAnalysis #Playbooks #BAPractice""")

add("2027-03-04","Book","Business Analyst Practice Leadership, Volume 1","card-book",f"""If you lead business analysts, or want to, this is the book I wish I'd had.

Business Analyst Practice Leadership, Volume 1 sets out a model for running a BA practice: where analysts sit, how much analysis work needs, how to plan capacity, and how to show the value.

It's 149 pages, in paperback on Amazon in Australia, the US and the UK.

It's also the foundation for the BA Leadership course, so if you're weighing up the course, the book is a good place to start.

More about the book: https://books.business-analyst.services/volume-1/?utm_source=linkedin&utm_medium=social&utm_campaign=courses-2027-h1&utm_content=book-v1

#BusinessAnalysis #BAPractice #Leadership""")

add("2027-03-09","AI in practice","Agents need a job and a checkpoint","card-agents",f"""The fastest way to lose trust in AI agents is to give one a vague job and no checkpoint.

When I design agents for BA work, each one gets three things:
→ One clear job (for example: check new Jira issues for duplicates)
→ A defined handoff: what it passes on, and to whom
→ A human checkpoint wherever judgement matters

Agents bolted on end up as a chatbot nobody trusts. Agents designed in become part of how the team works.

Start with one agent, one job, and one person who checks its work. Then add the next.

#Rovo #AIAgents #BusinessAnalysis #Atlassian""")

add("2027-03-11","Practice insight","The two-week question","card-two-weeks",f"""Two weeks after every course, I ask each participant one question:

What have you used since?

Not what they enjoyed. Not what they learned. What they've actually used on real work.

It's a useful question for any training, including your own. If the answer is nothing, the problem is usually not the content. It's that nothing in the person's week made space to try it.

So before any course, I'd suggest picking one piece of live work to apply it to in the following fortnight.

What's the last thing you learned that you actually put to work?

#BusinessAnalysis #ProfessionalDevelopment #Learning""")

add("2027-03-16","Course","April dates are open","card-april",f"""April dates are open for BAS courses, all live online:

→ BA Leadership, 13 to 14 April
→ Agile BA, 15 to 16 April
→ BA Playbooks, 20 April
→ Agile Horizons, 21 to 23 April
→ Business Analysts with Copilot, 27 April
→ Business Analysts with Rovo, 28 April
→ Practical AI, Thursdays from 8 April

All dates and prices: {G('april')}

#BusinessAnalysis #AIforBA #AgileBA""",note="Proposed April dates. Add these tickets in Humanitix before this post is scheduled.")

add("2027-03-18","AI in practice","A licence isn't a skill","card-licence",f"""Most organisations already pay for Copilot. Few analysts use it for more than meeting summaries.

The gap isn't the tool. It's having the right prompts ready at the right moment in your work.

That's why I get analysts to build a prompt collection as they go:
→ One prompt for each repeatable BA task: summarising interviews, drafting stories, checking acceptance criteria
→ Each prompt tested on real work, then refined
→ Shared with the team, so the good ones spread

Once a prompt collection works, turning it into an agent is a small step.

What's the one prompt you use every week?

#Copilot #Microsoft365 #AIforBA #BusinessAnalysis""")

add("2027-03-23","Course","Practical AI, cohort 3 from 8 Apr","ai-apr",f"""The third Practical AI cohort starts Thursday 8 April.

Six weeks, one stage of the BA lifecycle each week, applied to your own work:
→ Foundations and guardrails
→ Discovery and elicitation
→ Analysis and modelling
→ Requirements and stories
→ Testing and validation
→ Communicating, and your toolkit

You finish with your own AI-assisted BA toolkit and clear rules for what stays human.

Thursdays, 8 April to 13 May, live online. A$2,495.

Dates and booking: {C('ai','ai-apr')}

#AIforBA #BusinessAnalysis #GenerativeAI""")

add("2027-03-25","Practice insight","Line of sight from strategy to sprint","card-line-of-sight",f"""Here's a quick test for any organisation:

Pick a story from this sprint. Can you trace it back to a strategic goal in three steps or fewer?

Story → initiative → goal.

If you can't, one of the links is missing. Usually it's the middle one: initiatives that were approved but never framed around an outcome.

Business analysts are well placed to fix this, because they work at every level. But only if someone asks them to connect the levels, not just fill in the backlog.

Can your team trace a story to a goal?

#AgileBA #BusinessAnalysis #Strategy""")

# April to June: planned slots, copy written when each falls inside LinkedIn's 3-month window
later=[
("2027-03-30","Course","Practical AI cohort 3, last call (8 Apr)","ai-apr"),
("2027-04-01","Practice insight","Requirements you can trace","card"),
("2027-04-06","Course","BA Leadership (13 to 14 Apr) and Agile BA (15 to 16 Apr)","leadership"),
("2027-04-08","Course","BA Playbooks, 20 Apr","playbooks"),
("2027-04-13","Course","Agile Horizons, 21 to 23 Apr","horizons"),
("2027-04-15","Course","Copilot (27 Apr) and Rovo (28 Apr)","copilot"),
("2027-04-20","AI in practice","What makes a good prompt: the Prompt Forge scores","card"),
("2027-04-22","Proof","Attendee testimonial","card"),
("2027-04-27","Practice insight","Process maps people actually read","card"),
("2027-04-29","Course","Practical AI cohort 4 opens (20 May)","ai"),
("2027-05-04","AI in practice","What stays human","card"),
("2027-05-06","Book","Volume 2 and BA Prompt Forge","card"),
("2027-05-11","Course","Practical AI cohort 4, 20 May","ai"),
("2027-05-13","Practice insight","Stakeholder registers that earn their keep","card"),
("2027-05-18","Course","June dates are open","card"),
("2027-05-20","EOFY","Use this year's training budget before 30 June","card"),
("2027-05-25","Practice insight","Showing what the practice is worth","card"),
("2027-05-27","Proof","Attendee testimonial","card"),
("2027-06-01","Course","BA Leadership (8 to 9 Jun) and Agile BA (10 to 11 Jun)","leadership"),
("2027-06-03","Course","BA Playbooks, 15 Jun","playbooks"),
("2027-06-08","Course","Agile Horizons, 16 to 18 Jun","horizons"),
("2027-06-10","Course","Copilot (22 Jun) and Rovo (23 Jun)","copilot"),
("2027-06-15","EOFY","Team training before 30 June","card"),
("2027-06-17","AI in practice","Six months of teaching AI to BAs: what changed","card"),
("2027-06-22","EOFY","Last week of the financial year","card"),
("2027-06-24","Recap","Half-year recap","card"),
("2027-06-29","Course","July to December dates","card"),
]
for d,p,t,i in later: add(d,p,t,i,None,"")
json.dump(P,open("plan.json","w"),indent=1,ensure_ascii=False)
print(len(P),sum(1 for x in P if x["text"]))
for x in P:
    if x["text"]: assert len(x["text"])<3000
