# BAS social post images with Chale in every visual (BAS design system).
# 1080x1350 (4:5): works for Instagram and Facebook feeds and LinkedIn.
# Portraits: AI-generated in Canva from Chale's headshot (see ../portraits.json); local copies in PORTRAITS dir.
import os,textwrap
from PIL import Image,ImageDraw,ImageFont,ImageFilter
NAVY=(31,58,95);DEEP=(20,40,74);TEAL=(77,184,184);WHITE=(255,255,255);SOFT=(195,208,222)
PORTRAITS=os.environ.get("PORTRAITS","/home/claude/portraits")
F="/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf"
def font(sz,bold=False): return ImageFont.truetype(F%("Bold" if bold else "Regular"),sz)
W,H=1080,1350
# where Chale's face sits in each portrait (fraction of width, height)
FACE={"gradient":(0.5,0.25),"workshop":(0.36,0.17),"office":(0.5,0.25),"podcast":(0.49,0.3),"homeoffice":(0.39,0.25),"courtyard":(0.47,0.18)}
def cover(im,w,h,face=(0.5,0.3),head=0.3):
    """Scale to fill w x h, keeping the face at `head` of the crop height (horizontally centred on it)."""
    r=max(w/im.width,h/im.height);im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
    fx,fy=face[0]*im.width,face[1]*im.height
    x=int(min(max(fx-w/2,0),im.width-w));y=int(min(max(fy-h*head,0),im.height-h));return im.crop((x,y,x+w,y+h))
def photo(name,w,h,head=0.3): return cover(Image.open(f"{PORTRAITS}/{name}.jpg").convert("RGB"),w,h,FACE[name],head)
def wrap(d,text,fnt,width):
    words=text.split();lines=[];cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=fnt)<=width: cur=t
        else: lines.append(cur);cur=w
    if cur: lines.append(cur)
    return lines
def badge(d,cx,cy,r,col):
    d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=col,width=max(2,r//10))
    f=font(int(r*0.62),True);d.text((cx,cy),"BAS",font=f,fill=col,anchor="mm")
def eyebrow(d,x,y,text,col=TEAL):
    d.rectangle((x,y-2,x+44,y+1),fill=col)
    f=font(22,True);tx=x+60
    for ch in text.upper():
        d.text((tx,y),ch,font=f,fill=col,anchor="lm");tx+=d.textlength(ch,font=f)+5
def footer(d,label,url):
    d.rectangle((0,H-84,W,H),fill=TEAL);badge(d,72,H-42,24,WHITE)
    f=font(19,True);tx=112
    for ch in label.upper():
        d.text((tx,H-42),ch,font=f,fill=WHITE,anchor="lm");tx+=d.textlength(ch,font=f)+4
    d.text((W-56,H-42),url,font=font(21,True),fill=WHITE,anchor="rm")
def headline(d,x,y,width,setup,payoff,col=WHITE,size=62,maxlines=4):
    # two-line BAS headline: light setup, bold payoff
    fl,fb=font(size),font(size,True);lh=int(size*1.14);out=[]
    if setup: out+= [(l,fl) for l in wrap(d,setup,fl,width)]
    out+=[(l,fb) for l in wrap(d,payoff,fb,width)]
    while len(out)>maxlines and size>40: return headline(d,x,y,width,setup,payoff,col,size-6,maxlines)
    for i,(l,f) in enumerate(out): d.text((x,y+i*lh),l,font=f,fill=col)
    return y+len(out)*lh
def panel(out,portrait,kicker,setup,payoff,sub,label,url,fy=0.3):
    """Photo on top, navy panel below with eyebrow, headline, subline; teal footer band."""
    img=Image.new("RGB",(W,H),NAVY);ph=int(H*0.56)
    img.paste(photo(portrait,W,ph,0.32),(0,0))
    d=ImageDraw.Draw(img)
    d.rectangle((0,ph,W,ph+8),fill=TEAL)
    eyebrow(d,64,ph+70,kicker)
    y=headline(d,64,ph+112,W-128,setup,payoff,size=68,maxlines=4)
    if sub:
        for i,l in enumerate(wrap(d,sub,font(32),W-128)[:2]): d.text((64,y+24+i*42),l,font=font(32),fill=SOFT)
    footer(d,label,url);img.save(out,quality=92)
def hero(out,kicker,setup,payoff,sub,label,url):
    """Gradient portrait full-bleed, headline in the space above Chale's head."""
    img=photo("gradient",W,H,0.56)
    d=ImageDraw.Draw(img)
    eyebrow(d,64,96,kicker)
    y=headline(d,64,138,W-128,setup,payoff,size=76,maxlines=3)
    if sub: d.text((64,y+20),sub,font=font(32),fill=WHITE)
    footer(d,label,url);img.save(out,quality=92)
def side(out,portrait,kicker,setup,payoff,points,label,url,fx=0.5):
    """Navy left column with headline and points, photo on the right."""
    img=Image.new("RGB",(W,H),NAVY);pw=430
    img.paste(photo(portrait,pw,H-84,0.3),(W-pw,0))
    d=ImageDraw.Draw(img);d.rectangle((W-pw-8,0,W-pw,H-84),fill=TEAL)
    eyebrow(d,56,120,kicker)
    y=headline(d,56,166,W-pw-110,setup,payoff,size=60,maxlines=6)
    y+=56
    for i,p in enumerate(points[:5]):
        d.text((56,y),f"{i+1:02d}",font=font(32,True),fill=TEAL)
        ls=wrap(d,p,font(32),W-pw-180)
        for j,l in enumerate(ls[:2]): d.text((122,y+j*42),l,font=font(32),fill=WHITE)
        y+=42*min(2,len(ls))+30
    footer(d,label,url);img.save(out,quality=92)
