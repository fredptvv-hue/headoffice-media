import os as _o; TOOLS=_o.path.dirname(_o.path.abspath(__file__)); ROOT=_o.path.dirname(TOOLS)
import os
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350
BG,CARD,LEATHER,LINE=(21,16,12),(43,33,26),(74,53,38),(58,45,35)
BRASS,INK,MUTE,BRONZE=(185,153,106),(227,216,200),(184,167,148),(122,95,60)
LORA='/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf'
SANS='/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
SANSB='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
def serif(n,w='SemiBold'):
    f=ImageFont.truetype(LORA,n)
    try:f.set_variation_by_name(w)
    except Exception:pass
    return f
S=lambda n:ImageFont.truetype(SANS,n); SB=lambda n:ImageFont.truetype(SANSB,n)
OUT='/mnt/user-data/outputs/Head Office carousel'; os.makedirs(OUT,exist_ok=True)
def base(n,total=8):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    for i in range(40):
        a=int(6*(1-i/40)); r=820-i*16
        d.ellipse((W/2-r,H*0.45-r,W/2+r,H*0.45+r),fill=(21+a,16+a,12+a))
    d.text((90,90),'HEAD OFFICE',font=SB(28),fill=BRASS,anchor='lm')
    d.text((W-90,90),f'{n}/{total}',font=S(28),fill=MUTE,anchor='rm')
    if n<total: d.text((W-90,H-80),'Swipe  \u2192',font=S(30),fill=MUTE,anchor='rm')
    return im,d
def wrap(d,t,f,mw):
    out=[];cur=''
    for w in t.split():
        x=(cur+' '+w).strip()
        if d.textlength(x,font=f)<=mw:cur=x
        else:out.append(cur);cur=w
    out.append(cur);return out
def para(d,t,f,col,x,y,mw=900,gap=1.3,center=False):
    for ln in wrap(d,t,f,mw):
        d.text((W/2 if center else x,y),ln,font=f,fill=col,anchor='mt' if center else 'lt'); y+=f.size*gap
    return y
def logo(d,cx,cy,r):
    d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=BRASS,width=6)
    d.text((cx,cy+3),'HO',font=serif(int(r*0.85),'Bold'),fill=BRASS,anchor='mm')
def kicker(d,t,y=230): d.text((90,y),t.upper(),font=SB(30),fill=BRASS,anchor='lm')
def row(d,y,title,sub,num=None,h=150):
    d.rounded_rectangle((90,y,W-90,y+h),28,fill=CARD,outline=LINE,width=3)
    if num: 
        d.ellipse((125,y+h/2-34,193,y+h/2+34),fill=BRONZE); d.text((159,y+h/2),num,font=serif(38,'Bold'),fill=(237,227,213),anchor='mm'); tx=225
    else:
        d.ellipse((130,y+h/2-14,158,y+h/2+14),fill=BRASS); tx=190
    d.text((tx,y+h/2-24),title,font=serif(44),fill=INK,anchor='lm')
    d.text((tx,y+h/2+30),sub,font=S(32),fill=MUTE,anchor='lm')

slides=[]
# 1 cover
im,d=base(1); logo(d,W/2,430,130)
d.text((W/2,650),'Head Office',font=serif(104),fill=INK,anchor='mm')
d.text((W/2,770),'What it is. Why it exists.',font=serif(50,'Regular'),fill=MUTE,anchor='mm')
d.text((W/2,840),'How to use it.',font=serif(50,'Regular'),fill=MUTE,anchor='mm')
slides.append(im)
# 2 what
im,d=base(2); kicker(d,'What it is')
y=para(d,'A free app for men.',serif(84),INK,90,300)
y=para(d,'A private place to check in with yourself, get things off your chest and look after your head the same way you look after your body.',S(44),MUTE,90,y+40)
para(d,'Think of it as a mate in your pocket. Not a doctor. Not a lecture.',serif(46),BRASS,90,y+60)
slides.append(im)
# 3 why
im,d=base(3); kicker(d,'Why it exists')
y=para(d,'Most of us carry a lot and say very little.',serif(78),INK,90,300)
y=para(d,'Work. Money. Family. Relationships. We turn up, crack on, smile, and keep it all in until it builds up.',S(44),MUTE,90,y+40)
para(d,'Head Office is somewhere to let it out before it gets that far.',serif(46),BRASS,90,y+60)
slides.append(im)
# 4 why the name
im,d=base(4); kicker(d,'Why the name')
logo(d,W/2,430,110)
y=para(d,'Your head runs everything.',serif(76),INK,90,600,center=True)
y=para(d,'Your work, your family, your training, how you treat the people around you. It all comes from head office.',S(44),MUTE,90,y+30,center=True)
para(d,'So look after it.',serif(64),BRASS,90,y+50,center=True)
slides.append(im)
# 5 how
im,d=base(5); kicker(d,'How it works')
d.text((90,320),'30 seconds a day.',font=serif(76),fill=INK,anchor='lm')
rows=[('1','Check in','How are you, 1 to 10?'),('2','Get it off your chest','Talk it out with Skipper'),('3','Do one thing for you','A session, a walk, a small win'),('4','See how far you\'ve come','Your mood and wins over time')]
y=430
for n,a,b in rows: row(d,y,a,b,num=n,h=170); y+=195
slides.append(im)
# 6 inside
im,d=base(6); kicker(d,"What's inside")
items=[('Check in','1 to 10 and a quick note'),('Skipper','Chat back or just listen'),('Heavy moment','Breathing for when your head is loud'),('Move','Sessions planned around your head'),('Get yourself back','Weekly bingo of small wins'),('Firm Foundation','Your values, and faith if it is yours')]
y=290
for a,b in items: row(d,y,a,b,h=140); y+=158
slides.append(im)
# 7 private
im,d=base(7); kicker(d,'Your privacy')
y=para(d,'Private by design.',serif(84),INK,90,300)
for t in ['No account. No sign up.','Everything stays on your phone.','Nothing you write is shared with anyone.','Delete it all whenever you want.']:
    d.ellipse((90,y+52,116,y+78),fill=BRASS); d.text((145,y+65),t,font=S(44),fill=INK,anchor='lm'); y+=95
y=para(d,'Not therapy and not a replacement for real people. If you need someone right now, help is one tap away inside the app.',S(38),MUTE,90,y+50)
slides.append(im)
# 8 get it
im,d=base(8); kicker(d,'How to get it')
y=para(d,'Free. Takes 20 seconds.',serif(80),INK,90,300)
rows=[('1','Tap the link in our bio','head-office.netlify.app'),('2','Save it to your home screen','iPhone: Share, Add to Home Screen'),('3','Check in today','That is the hard bit done')]
y+=40
for n,a,b in rows: row(d,y,a,b,num=n,h=170); y+=195
d.text((W/2,y+80),'Look after head office.',font=serif(56),fill=BRASS,anchor='mm')
d.text((W/2,y+160),'Send this to a mate who needs it.',font=S(36),fill=MUTE,anchor='mm')
slides.append(im)
for i,im in enumerate(slides,1): im.save(f'{OUT}/Slide {i}.png')
# contact sheet
sh=Image.new('RGB',(4*270,2*338))
for i,im in enumerate(slides): sh.paste(im.resize((270,338)),((i%4)*270,(i//4)*338))
sh.save('/tmp/ho_work')
print('ok')
