import os as _o; TOOLS=_o.path.dirname(_o.path.abspath(__file__)); ROOT=_o.path.dirname(TOOLS)
src=open(TOOLS+'/base_carousel.py').read().split('slides=[]')[0]
src=src.replace("OUT='/mnt/user-data/outputs/Head Office carousel'; os.makedirs(OUT,exist_ok=True)","")
src=src.replace("d.text((W-90,90),f'{n}/{total}',font=S(28),fill=MUTE,anchor='rm')","pass")
exec(src)
import os
OUT=ROOT+'/posts'
def tick(d,x,y):
    d.rounded_rectangle((x,y,x+46,y+46),10,fill=BRONZE); d.line((x+11,y+24,x+22,y+35,x+37,y+12),fill=(237,227,213),width=6)
def listpost(name,kick,title,items,end):
    im,d=base(1,1); kicker(d,kick,230); y=para(d,title,serif(72),INK,90,300); y+=40
    for t in items: tick(d,90,y); d.text((165,y+23),t,font=S(42),fill=INK,anchor='lm'); y+=86
    if end: para(d,end,serif(52),BRASS,90,y+40)
    im.convert('RGB').save(f'{OUT}/{name}.jpg',quality=92)
def quote(name,a,b=None,c=None):
    im,d=base(1,1); logo(d,W/2,380,100); y=para(d,a,serif(78),INK,90,560,mw=880,center=True)
    if b: y=para(d,b,serif(58),BRASS,90,y+40,mw=820,center=True)
    if c: para(d,c,S(38),MUTE,90,y+40,center=True)
    im.convert('RGB').save(f'{OUT}/{name}.jpg',quality=92)
def pairs(name,kick,title,rows,end):
    im,d=base(1,1); kicker(d,kick,230); y=para(d,title,serif(70),INK,90,300); y+=30
    for a,b in rows:
        d.rounded_rectangle((90,y,W-90,y+150),28,fill=CARD,outline=LINE,width=3)
        d.text((130,y+50),a,font=serif(42),fill=INK,anchor='lm'); d.text((130,y+105),b,font=S(34),fill=BRASS,anchor='lm'); y+=170
    if end: para(d,end,S(38),MUTE,90,y+20)
    im.convert('RGB').save(f'{OUT}/{name}.jpg',quality=92)
listpost('2026-12-18-mid',"Friday plan","Clock off properly tonight.",["Finish work. Actually finish.","Phone down for an hour","A proper tea, not a meal deal","Early night, no guilt"],"New man by Saturday.")
listpost('2026-12-19-mid',"Rules for a good Saturday","Keep it simple.",["A lie in (a little one)","Fresh air before 12","Real food","A laugh with your mates"],"That's the whole plan.")
listpost('2026-12-20-mid',"Sunday reset","4 steps. 30 minutes.",["Tidy one room","Plan 3 meals for the week","Clothes out for tomorrow","Bed by 11"],"Monday will feel easier.")
quote('2026-12-21-mid',"Christmas week starts now.","Look after yourself as well as you look after everyone else.")
pairs('2026-12-22-mid',"Bloke translator","What we say vs what we mean.",[('"I\'m alright."','Ask me again.'),('"Just tired, mate."','It\'s been a lot lately.'),('"Pint later?"','I could do with a chat.'),('"Nah, I\'m good."','I don\'t want to be a burden.')],"Learn the language. Ask twice.")
listpost('2026-12-23-mid',"Last minute shopping","Survival guide.",["Write a list","Set a budget","One shop. In and out.","Nobody needs a 4th candle"],"And breathe.")
listpost('2026-12-24-mid',"Christmas Eve checklist","The important stuff.",["Presents wrapped (badly)","Texted a mate who's on his own","Stepped outside for 5 minutes","In bed before Santa"],"Sorted.")
quote('2026-12-25-mid',"Merry Christmas.","Eat well. Laugh loads.","Text the mate who's on his own today.")
pairs('2026-12-26-mid',"Boxing Day","The leftovers league.",[('1. The turkey sandwich','Undefeated champion'),('2. Cold roasties','From the fridge, standing up'),('3. Bubble and squeak','Underrated'),('4. Sprouts','Relegated')],"Get your walk in after.")
quote('2026-12-27-mid',"You got through more this year than anyone knows.","Be proud of that.")

# stories 1080x1920
from PIL import Image, ImageDraw
H2=1920
def story(name,big,small,cta="Check in on Head Office. Link in bio."):
    im=Image.new('RGB',(W,H2),BG); d=ImageDraw.Draw(im)
    for i in range(40):
        a=int(6*(1-i/40)); r=900-i*18; d.ellipse((W/2-r,H2*0.45-r,W/2+r,H2*0.45+r),fill=(21+a,16+a,12+a))
    logo(d,W/2,520,110)
    y=para(d,big,serif(86),INK,90,760,mw=880,center=True)
    y=para(d,small,S(44),MUTE,90,y+40,mw=860,center=True)
    d.rounded_rectangle((180,1600,W-180,1720),60,fill=BRONZE); d.text((W/2,1660),cta,font=SB(34),fill=(237,227,213),anchor='mm')
    im.save(f'{OUT}/{name}.jpg',quality=92)
S_=[('2026-12-18',"How's your head going into Christmas?","Be honest. Good, getting by, or heavy?"),
('2026-12-19',"One thing just for you this weekend.","Not for work. Not for anyone else. Just you."),
('2026-12-20',"Got outside today?","Even 10 minutes. Your head will thank you."),
('2026-12-21',"Christmas week.","Which one's your house? New reel's up."),
('2026-12-22',"Spotted any of the 5 signs?","30 seconds a day to check in with yourself."),
('2026-12-23',"It's okay if this week feels heavy.","Samaritans: 116 123, free, any time."),
('2026-12-24',"Christmas Eve plan:","Step outside. Breathe. Go back in. That's allowed."),
('2026-12-25',"Thinking of anyone finding today hard.","Samaritans: 116 123. Open all day today.",'Head Office is here too. Link in bio.'),
('2026-12-26',"Boxing Day walk done?","Coat on. Phone down. 20 minutes."),
('2026-12-27',"New bingo card tomorrow.","Small things to get yourself back, one square at a time.")]
for s in S_: story(s[0]+'-story',s[1],s[2],*s[3:])
print('ok')
