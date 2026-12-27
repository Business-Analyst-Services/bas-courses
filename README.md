# BAS marketing tools (LinkedIn plan, January to June 2027)

Kept on its own branch, separate from the courses app (`main`) and the guide site (`course-guide`).

- `linkedin2/plan.json`: all 43 posts from 2 Feb to 29 Jun 2027 (date, type, title, image name, text). Posts with `text: null` are written later, once they are inside LinkedIn's 3-month scheduling window.
- `linkedin2/img.py`: renders 1200x1200 post images (course squares and branded text cards). It expects this repo's `gen/` folder at `/home/claude/gen` and the Archivo and Inter fonts in `~/.fonts` (from github.com/google/fonts, `ofl/archivo/Archivo[wdth,wght].ttf` and `ofl/inter/Inter[opsz,wght].ttf`, then `fc-cache -f`). Needs `pip install cairosvg pillow --break-system-packages`.
- `gen/build.py` and `gen/vis.py`: the course guide generator and its cover art. `DATES` in `build.py` is the source of truth for course dates.
- Tracking links: campaign `courses-2027-h1`, `utm_source=linkedin&utm_medium=social`, `utm_content=<short post slug>`.
- Posts go out on Chale Dodge's personal LinkedIn profile, Tuesdays and Thursdays at 8:30 am Sydney time, image attached, link in the post body (never in the comments).
- The plan and copy also live in the Docs artifact "BAS courses LinkedIn launch kit, January 2027" (tab "February to June"): https://claude.ai/artifact/GvokWzo7NhycumdgnBdfs6
