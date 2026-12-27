# Facebook and Instagram versions of a LinkedIn post.
# Facebook: same copy, link tagged utm_source=facebook, first 3 hashtags.
# Instagram: links aren't clickable in captions, so the link line becomes
# "link in bio" (guide.business-analyst.services/links.html) and the hashtags are widened.
import re
URL=re.compile(r'https?://\S+')
def _split_tags(text):
    lines=text.rstrip().split("\n")
    if lines and lines[-1].strip().startswith("#"):
        return "\n".join(lines[:-1]).rstrip(), lines[-1].split()
    return text.rstrip(), []
def facebook(text):
    body,tags=_split_tags(text)
    body=body.replace("utm_source=linkedin","utm_source=facebook")
    return body+("\n\n"+" ".join(tags[:3]) if tags else "")
IG_BASE={"course":["#BusinessAnalysis","#BusinessAnalyst","#BACommunity","#ProfessionalDevelopment","#SydneyBusiness"],
         "book":["#BusinessAnalysis","#BusinessAnalyst","#BACommunity","#BusinessBooks","#Leadership"]}
def instagram(text,stream):
    body,tags=_split_tags(text)
    body=re.sub(r':[ \t]*\n?[ \t]*https?://\S+',': link in bio.',body)
    if URL.search(body):  # bare link lines (several courses in one post): drop them, add one pointer
        body="\n".join(l for l in body.split("\n") if not URL.fullmatch(l.strip()))
        body=URL.sub('',body).rstrip()+"\n\nDates and booking for both: link in bio."
    seen=[];[seen.append(t) for t in tags+IG_BASE[stream] if t.lower() not in [s.lower() for s in seen]]
    return body+"\n\n"+" ".join(seen[:10])
