import os as _o; TOOLS=_o.path.dirname(_o.path.abspath(__file__)); ROOT=_o.path.dirname(TOOLS)
import os, math, subprocess
exec(open(TOOLS+'/base_reels4.py').read().split('parts = [')[0])
from PIL import Image, ImageDraw, ImageFont
OUTD='/mnt/user-data/outputs/Head Office Christmas week'; os.makedirs(OUTD, exist_ok=True)
OUT='/tmp/ho_work'; os.makedirs(OUT, exist_ok=True)
globals()['OUT']=OUT
def join_to(parts, name):
    lst=f'{OUT}/{name}.txt'; open(lst,'w').write(''.join(f"file '{x}'\n" for x in parts))
    tmp=f'{OUT}/{name}.tmp.mp4'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',lst,'-c','copy','-movflags','+faststart',tmp],check=True)
    import shutil; shutil.move(tmp, f'{OUTD}/{name}.mp4')

def stick(d, x, y, s=1.0, col=INK, arms='down', legs=0, sit=False, phone=False):
    w=int(7*s); r=int(34*s)
    d.ellipse((x-r,y-r,x+r,y+r),outline=col,width=w)
    neck=y+r; hip=neck+int(110*s)
    if sit: hip=neck+int(95*s)
    d.line((x,neck,x,hip),fill=col,width=w)
    sh=neck+int(25*s)
    if arms=='down': d.line((x,sh,x-int(40*s),sh+int(70*s)),fill=col,width=w); d.line((x,sh,x+int(40*s),sh+int(70*s)),fill=col,width=w)
    elif arms=='phone':
        d.line((x,sh,x+int(45*s),sh+int(35*s)),fill=col,width=w); d.line((x+int(45*s),sh+int(35*s),x+int(25*s),sh-int(5*s)),fill=col,width=w)
        d.line((x,sh,x-int(35*s),sh+int(60*s)),fill=col,width=w)
        d.rounded_rectangle((x+int(10*s),sh-int(30*s),x+int(32*s),sh+int(5*s)),4,fill=BRASS)
    elif arms=='pint':
        d.line((x,sh,x+int(50*s),sh+int(30*s)),fill=col,width=w); d.rectangle((x+int(45*s),sh+int(5*s),x+int(70*s),sh+int(45*s)),outline=BRASS,width=int(4*s))
        d.line((x,sh,x-int(40*s),sh+int(70*s)),fill=col,width=w)
    if sit:
        d.line((x,hip,x+int(70*s),hip),fill=col,width=w); d.line((x+int(70*s),hip,x+int(70*s),hip+int(80*s)),fill=col,width=w)
    else:
        a=legs
        d.line((x,hip,x-int(35*s)-a,hip+int(110*s)),fill=col,width=w); d.line((x,hip,x+int(35*s)+a,hip+int(110*s)),fill=col,width=w)

def speech(d, x, y, text, left=True, size=40, col=None):
    f=S(size); tw=d.textlength(text,font=f); pad=26
    x0=x if left else x-tw-2*pad
    d.rounded_rectangle((x0,y,x0+tw+2*pad,y+size+2*pad),30,fill=col or CARD,outline=LINE,width=3)
    d.text((x0+pad,y+pad+size/2),text,font=f,fill=INK,anchor='lm')

def thought(d, x, y, text, size=40):
    f=SB(size); tw=d.textlength(text,font=f); pad=30
    d.ellipse((x-pad,y-pad/2,x+tw+pad,y+size+pad*1.5),fill=LEATHER,outline=BRASS,width=4)
    d.text((x+tw/2,y+size/2+pad/2),text,font=f,fill=(237,227,213),anchor='mm')
    for i,(dx,dy,r) in enumerate([(0,size+pad*1.8,14),(-20,size+pad*2.6,9)]):
        d.ellipse((x+40+dx-r,y+dy-r,x+40+dx+r,y+dy+r),fill=LEATHER,outline=BRASS,width=3)

def scene_bg(label):
    im,d=base(); d.text((W/2,230),label,font=S(34),fill=MUTE,anchor='mm'); d.line((140,1330,W-140,1330),fill=LINE,width=4); return im,d

# ===== MON: I'm fine mate =====
mon=[encode_still(card(title='"You alright, mate?"'),2.2,'m0')]
scenes=[('At work',"You alright?","Yeah, fine mate.","Can't sleep",'down'),
        ('At the pub',"You good?","Yeah, all good.","Skint till January",'pint'),
        ('At home',"You okay, love?","I'm fine, Mum.","I miss her",'phone')]
for i,(lab,q,a,th,arms) in enumerate(scenes):
    for step in range(2):
        im,d=scene_bg(lab)
        stick(d,330,1000,1.3,arms=arms); stick(d,760,1000,1.3,col=MUTE)
        speech(d,820,720,q,left=False,size=40)
        speech(d,150,830,a,left=True,size=44,col=LEATHER)
        if step==1: thought(d,200,560,th,48)
        mon.append(encode_still(im,1.6 if step==0 else 2.2,f'm{i}{step}'))
mon.append(encode_still(card(title='"I\'m fine" is the most used lie in Britain.'),2.6,'m4'))
mon.append(encode_still(card(title="You don't have to say it out loud.",body='You can say it here.'),2.6,'m5'))
mon.append(encode_still(card(body=CTA_BODY,small=CTA_BTN,kind='cta'),3.0,'m6'))
join_to(mon,"Mon 21 Reel Im fine mate")

# ===== THU: step outside 20 seconds =====
thu=[encode_still(card(title='Family getting a bit much?',body='Step outside. 20 seconds.'),2.6,'t0')]
PH=int(2.5*FPS); phases=[('Breathe in',0.45,1.0),('Hold',1.0,1.0),('Breathe out',1.0,0.45),('Hold',0.45,0.45)]
rb,_=base()
def bf(i):
    k,t=divmod(i,PH); label,a,b=phases[k%4]; f=t/PH; s_=a+(b-a)*(0.5-0.5*math.cos(math.pi*f))
    im=rb.copy(); d=ImageDraw.Draw(im); r=330*s_
    d.ellipse((W/2-r,H*0.45-r,W/2+r,H*0.45+r),fill=CARD,outline=BRASS,width=6)
    d.text((W/2,H*0.45),label,font=serif(76),fill=BRASS,anchor='mm'); footer(d); return im
thu.append(encode_frames(bf,PH*8,'t1'))
thu.append(encode_still(card(title='Now go back in.',body="You're allowed to step out whenever you need."),2.6,'t2'))
thu.append(encode_still(card(body=CTA_BODY,small=CTA_BTN,kind='cta'),3.0,'t3'))
join_to(thu,"Thu 24 Reel Step outside")

# ===== SAT: Boxing Day walk =====
sat=[encode_still(card(title='Boxing Day. 3pm.'),2.0,'s0')]
def moodbar(d,v):
    d.text((140,330),'Mood',font=S(32),fill=MUTE,anchor='lm')
    d.rounded_rectangle((260,315,940,345),15,fill=LEATHER)
    d.rounded_rectangle((260,315,260+680*v,345),15,fill=BRASS if v>0.5 else (154,123,80))
N=int(3.0*FPS)
def sofa(i):
    im,d=scene_bg('The sofa'); v=0.6-0.4*(i/N); moodbar(d,v)
    d.rounded_rectangle((180,1080,760,1200),30,fill=LEATHER); d.rounded_rectangle((180,960,260,1200),30,fill=LEATHER)
    d.rectangle((820,800,1000,920),outline=MUTE,width=6); d.text((910,860),'TV',font=S(30),fill=MUTE,anchor='mm')
    stick(d,420,925,1.2,arms='phone',sit=True)
    if i>N*0.5: d.text((W/2,1500),'Scroll. Scroll. Scroll.',font=serif(54),fill=MUTE,anchor='mm')
    return im
sat.append(encode_frames(sofa,N,'s1'))
im,d=scene_bg('The sofa'); moodbar(d,0.2); d.rounded_rectangle((180,1080,760,1200),30,fill=LEATHER); stick(d,420,830,1.3)
d.text((W/2,1500),'Coat on. Phone down.',font=serif(58),fill=BRASS,anchor='mm'); sat.append(encode_still(im,2.2,'s2'))
N2=int(4.0*FPS)
def walk(i):
    im,d=scene_bg('Outside'); v=0.2+0.65*(i/N2); moodbar(d,v)
    off=(i*6)%360
    for k in range(5):
        tx=(k*260-off)%1300-100
        d.line((tx,1330,tx,1150),fill=(90,70,50),width=14); d.ellipse((tx-90,1000,tx+90,1170),fill=(58,74,52))
    d.ellipse((800,420,900,520),fill=(185,153,106))
    sw=int(30*math.sin(i/4)); stick(d,W/2,1000,1.2,legs=sw)
    d.text((W/2,1500),'No phone. 20 minutes.',font=serif(58),fill=BRASS,anchor='mm'); return im
sat.append(encode_frames(walk,N2,'s3'))
sat.append(encode_still(card(title='Trust me.',body='Plan a walk in the Move tab. Takes one tap.'),2.6,'s4'))
sat.append(encode_still(card(body=CTA_BODY,small=CTA_BTN,kind='cta'),3.0,'s5'))
join_to(sat,"Sat 26 Reel Boxing Day walk")
print('reels ok')
