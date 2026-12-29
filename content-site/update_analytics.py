"""Refresh only the Analytics view of the deployed content site, leaving the calendar and its images untouched.

usage: python3 update_analytics.py <analytics dir> <deployed index.html>

<analytics dir> holds metrics.json, comments.json, channels.json and history.json (see analytics/README.md).
<deployed index.html> is the file on the content-site branch. Its calendar items decide which posts count:
only items on LinkedIn, Facebook, Instagram, YouTube or TikTok with status Scheduled and a date up to today (Sydney).
"""
import json, sys, datetime

def main(adir, html_path):
    h = open(html_path, encoding="utf-8").read()
    start = h.index("const DATA=") + len("const DATA=")
    end = h.index("\n", start)
    raw = h[start:end].rstrip().rstrip(";")
    data = json.loads(raw)
    items = data["items"]
    today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=11))).strftime("%Y-%m-%d")
    out = {i["id"]: i for i in items if i["platform"] in ("linkedin", "facebook", "instagram", "youtube", "tiktok")
           and i["status"] == "Scheduled" and i["date"] <= today}
    met = json.load(open(f"{adir}/metrics.json", encoding="utf-8"))
    posts = [dict(calendar_id=c, date=out[c]["date"], time=out[c]["time"], platform=out[c]["platform"],
                  title=out[c]["title"], uploads=met["posts"].get(c, []))
             for c in sorted(out, key=lambda c: (out[c]["date"], out[c]["time"]), reverse=True)]
    comments = [c for c in json.load(open(f"{adir}/comments.json", encoding="utf-8")) if c.get("calendar_id") in out]
    data["analytics"] = dict(read_at=met.get("read_at", ""), posts=posts, comments=comments,
                             channels=json.load(open(f"{adir}/channels.json", encoding="utf-8")),
                             history=json.load(open(f"{adir}/history.json", encoding="utf-8")))
    new = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    open(html_path, "w", encoding="utf-8").write(h[:start] + new + ";" + h[end:])
    print(f"{len(posts)} calendar posts out, {len(comments)} comments waiting, {sum(1 for p in posts if p['uploads'])} with numbers")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
