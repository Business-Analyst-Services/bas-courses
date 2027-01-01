# BAS marketing tools (LinkedIn plan, January to June 2027)

Kept on its own branch, separate from the courses app (`main`) and the guide site (`course-guide`).

- `linkedin2/plan.json`: all 43 posts from 2 Feb to 29 Jun 2027 (date, type, title, image name, text). Posts with `draft: true` are written but not approved yet (see the end of this file).
- `linkedin2/img.py`: renders 1200x1200 post images (course squares and branded text cards). It expects this repo's `gen/` folder at `/home/claude/gen` and Arial (Liberation Sans stands in on Linux: `fonts-liberation`). Needs `pip install cairosvg pillow --break-system-packages`.
- `gen/build.py` and `gen/vis.py`: the course guide generator and its cover art. `DATES` in `build.py` is the source of truth for course dates.
- Tracking links: campaign `courses-2027-h1`, `utm_source=linkedin&utm_medium=social`, `utm_content=<short post slug>`.
- Posts go out on Chale Dodge's personal LinkedIn profile, Tuesdays and Thursdays at 8:30 am Sydney time, image attached, link in the post body (never in the comments).
- The plan and copy also live in the Docs artifact "BAS courses LinkedIn launch kit, January 2027" (tab "February to June"): https://claude.ai/artifact/GvokWzo7NhycumdgnBdfs6

## linkedin-books/ (book posts 8:30 am: Tue 5, 12, 19 Jan, then every Wednesday to 30 Jun 2027)

- `plan.py` writes `plan.json`: 26 posts. Posts after 24 Mar were written on 1 Jan 2027 and carry `draft: true` until approved.
- `img.py` renders the 1200x1200 images into `img/` (run from this folder; needs cairosvg and Arial or Liberation Sans). It uses `frame(name, kicker, head, body)` with `lines()`, `numbered()` or a custom SVG body; the footer says books.business-analyst.services.
- Links go to https://books.business-analyst.services (/, /volume-1/, /volume-2/; anchors #book #tiers #playbooks #templates #prompts #contact) with utm_campaign=books-2027-h1.
- Facts only from the books site. Volume II posts must not say "draft" or "coming soon" (scheduled posts can't be edited). Check the Volume II page before writing: if it's published, make the next free Wednesday a launch post.
- `doc-tab.md` is the text of the "Books" tab in the launch kit doc.

## BAS branding

All post images and the content site follow the BAS design system (Claude design system artifact "BAS", from the *Five Rovo Agents, One BA* deck):
navy #1F3A5F is the brand, teal #4DB8B8 the accent (rules, eyebrows, bullets, footer band), orange #F5A04A only for a single call to action,
white light surfaces, square corners, Arial throughout, a teal footer band. Images scheduled before 28 Dec 2026 (posts to 25 Mar 2027) use the
earlier palette and are left as they are; everything rendered from now on uses the brand values in the img.py files.

## Chale in every visual

Chale wants himself in each visual from now on. `portraits.json` lists AI-generated portraits of him in Canva (different scenes and sizes,
made from his headshot), with what each suits. Build post images in Canva with the BAS brand kit around one of these portraits rather than
plain text cards, and check a new combination with Chale before it goes into a scheduled post. Video scripts for January to June 2027 are in
the Docs artifact "BAS video scripts, January to June 2027" (https://claude.ai/artifact/RQU2NJ4MT5pGi235UMMgU8).

## Portrait posts (social/)

`social/social.py` has five BAS layouts built around a portrait of Chale (panel, full, side, light, hero; 1080x1350). build_social.py picks from 16 portraits by topic (never the same portrait within 6 posts) and rotates layouts so no two posts in a row match and `social/build_social.py`
renders one per written post into `social/img/<date>-<course|book>.jpg`. The portraits are AI images of Chale (see `portraits.json`
for their Canva media IDs). This repo is public, so the portraits and rendered images are git-ignored and must never be committed;
keep them in a private store and point the PORTRAITS environment variable at a local copy. The content site shows the finished portrait posts (not the raw portraits) when built with SOCIAL_ON_SITE=1, which Chale asked for on 28 Dec 2026.

## Paid ads vs free posts

Everything in the plans is a free (organic) post. Paid ads go in `content-site/ads.json`, one entry per ad:
`{"name","platform": "facebook|instagram|linkedin","start","end","budget","objective","audience","status": "Ad planned|Ad live|Ad ended","img","text"}`.
They show on the content site with a PAID tag and can be filtered with "Free posts / Paid ads". Ad links should use `utm_medium=paid_social` (free posts use `utm_medium=social`) so the two separate in analytics. Ads are approved and launched by Chale in Meta Ads Manager or LinkedIn Campaign Manager; the scheduled tasks never boost or run ads.

## Drafts waiting for approval (`"draft": true`)

On 1 Jan 2027 Chale asked for all the remaining posts (30 Mar to 30 Jun 2027) to be written at once instead of in three batches.
Those 41 posts are in the two plan files with `"draft": true`, and the calendar shows them as "Draft to review".
- Never schedule a post that still has `"draft": true`, on any platform. Chale approves the copy first; then the flag is removed.
- Don't rewrite a post that already has text. Once it's approved, a batch task only checks the facts (dates on sale, Volume II status) and schedules it.
- After the flag is removed, set `"linkedin|<date>|<stream>": "Ready to schedule"` in `content-site/status.json` until the post is scheduled on LinkedIn, because LinkedIn posts with text count as Scheduled by default.
- `img_head` ([light line, bold line]) and `img_points` in a plan entry override what `social/build_social.py` takes from the post text.
- Review copy: tab "April to June drafts" in the launch kit doc. If Chale edits a post there, copy the edit into the plan file.
