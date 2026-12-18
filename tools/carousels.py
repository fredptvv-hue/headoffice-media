import os as _o; TOOLS=_o.path.dirname(_o.path.abspath(__file__)); ROOT=_o.path.dirname(TOOLS)
src=open(TOOLS+'/base_carousel.py').read().split('slides=[]')[0]
src=src.replace("OUT='/mnt/user-data/outputs/Head Office carousel'; os.makedirs(OUT,exist_ok=True)","")
exec(src)
import os
OUT='/mnt/user-data/outputs/Head Office Christmas week'
def slide_title(n,total,kick,title,body=None,accent=None):
    im,d=base(n,total); kicker(d,kick)
    y=para(d,title,serif(80),INK,90,320)
    if body: y=para(d,body,S(44),MUTE,90,y+40)
    if accent: para(d,accent,serif(48),BRASS,90,y+50)
    return im
def cover(n,total,title,sub):
    im,d=base(n,total); logo(d,W/2,420,110)
    y=para(d,title,serif(84),INK,90,600,center=True); para(d,sub,S(40),MUTE,90,y+30,center=True); return im
def save(slides,prefix):
    for i,im in enumerate(slides,1): im.save(f'{OUT}/{prefix} slide {i}.png')

# TUE
t=7; s=[cover(1,t,'5 signs your head needs a check in','Be honest with yourself. Swipe \u2192')]
signs=[("You're snapping at people you love","Short fuse with the ones who matter most is often stress talking."),
("Sleep's all over the place","Can't drop off, waking at 3am, or sleeping all day."),
("You've stopped doing the things you enjoy","Gym, football, mates. Dropped without really noticing."),
("Drinking or scrolling more to switch off","Numbing it isn't the same as dealing with it."),
("Tired even when you've done nothing","Your head can be knackered even when your body isn't.")]
for i,(a,b) in enumerate(signs,2): s.append(slide_title(i,t,f'Sign {i-1}',a,b))
s.append(slide_title(7,t,'Spotted one?','30 seconds a day.','Check in with how you\'re actually doing. No account, nothing shared.','Link in bio. Look after head office.'))
save(s,'Tue 22 Carousel')

# WED single
im,d=base(1,1); d.rectangle((900,60,1000,120),fill=(21,16,12)); logo(d,W/2,380,100)
y=para(d,"Christmas isn't merry for everyone.",serif(90),INK,90,560,center=True)
para(d,"And that's okay.",serif(70),BRASS,90,y+40,center=True)
im.save(f'{OUT}/Wed 23 Post.png')

# FRI two slides
im,d=base(1,2); logo(d,W/2,380,100)
y=para(d,"If today's hard, you're not the only one.",serif(88),INK,90,560,center=True)
para(d,"Look after yourself today. \u2192",S(40),MUTE,90,y+40,center=True); im.save(f'{OUT}/Fri 25 Post slide 1.png')
im,d=base(2,2); kicker(d,'Talk to someone today')
d.text((90,330),'Someone to talk to today',font=serif(76),fill=INK,anchor='lm')
y=440
for a,b in [('Samaritans','Call 116 123, free, any time'),('Shout','Text SHOUT to 85258'),('CALM','0800 58 58 58, 5pm to midnight'),('In danger right now','Call 999')]:
    row(d,y,a,b,h=150); y+=175
para(d,"Or message a mate and just say \"can you call me\". That's enough.",S(38),MUTE,90,y+30); im.save(f'{OUT}/Fri 25 Post slide 2.png')

# SUN
t=7; s=[cover(1,t,'Christmas survival kit for your head','Save this one. Swipe \u2192')]
kit=[('Drink','Match every drink with a glass of water.','Future you will thank you.'),('Money','It\'s one day.','Nobody remembers what they got. They remember who turned up.'),
('Family','Step outside when you need to.','That\'s allowed. 20 seconds of air works.'),('On your own','Message one person today.','Just one. "Merry Christmas mate" is enough.'),
('Sleep','Phone off 30 minutes before bed.','Your head needs the reset more than ever this week.')]
for i,(k,a,b) in enumerate(kit,2): s.append(slide_title(i,t,k,a,b))
s.append(slide_title(7,t,'New week','Fresh bingo card tomorrow.','Small things to get yourself back, one square at a time.','Link in bio.'))
save(s,'Sun 27 Carousel')
print('ok')
