import os as _o; TOOLS=_o.path.dirname(_o.path.abspath(__file__)); ROOT=_o.path.dirname(TOOLS)
exec(open(TOOLS+'/base_xmas.py').read().split('# ===== MON')[0])
import math
OUTD='/mnt/user-data/outputs/Head Office reels lighter'; os.makedirs(OUTD,exist_ok=True)
def join2(parts,name):
    lst=f'{OUT}/{name}.txt'; open(lst,'w').write(''.join(f"file '{x}'\n" for x in parts))
    tmp=f'{OUT}/{name}.tmp.mp4'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',lst,'-c','copy','-movflags','+faststart',tmp],check=True)
    import shutil; shutil.move(tmp,f'{OUTD}/{name}.mp4')
ease=lambda t:1-(1-min(max(t,0),1))**3
def face(d,x,y,s,mood='smile',col=INK):
    r=int(16*s)
    if mood=='smile': d.arc((x-r,y-r//2,x+r,y+r+4),20,160,fill=col,width=int(5*s))
    elif mood=='frown': d.arc((x-r,y+r//2,x+r,y+2*r),200,340,fill=col,width=int(5*s))
    elif mood=='flat': d.line((x-r,y+r//2,x+r,y+r//2),fill=col,width=int(5*s))
    d.ellipse((x-r//2-5,y-10,x-r//2+5,y),fill=col); d.ellipse((x+r//2-5,y-10,x+r//2+5,y),fill=col)
def title_pop(d,text,i,y=1520,size=60,col=BRASS):
    t=ease(i/10); f=serif(int(size*(0.7+0.3*t)))
    d.text((W/2,y),text,font=f,fill=col,anchor='mm')
def counter(d,n,i):
    t=ease(i/8); x=-200+340*t
    d.text((x,300),f'#{n}',font=serif(150,'Bold'),fill=BRASS,anchor='lm')

# ===== A: bad day fixes ranked =====
A=[encode_still(card(title='Things that fix a bad day.',body='Ranked. No arguments.'),2.2,'a0')]
N=int(3.0*FPS)
def item(n,label,draw):
    def f(i):
        im,d=base(); counter(d,n,i); draw(d,i); title_pop(d,label,i); return im
    return f
def brew(d,i):
    stick(d,W/2-60,820,1.4,arms='down'); face(d,W/2-60,820,1.4)
    d.rounded_rectangle((W/2+40,930,W/2+130,1040),12,outline=BRASS,width=8); d.arc((W/2+110,950,W/2+170,1010),270,90,fill=BRASS,width=8)
    for k in range(3):
        ox=W/2+55+k*25; ph=(i/6+k)%3
        d.arc((ox-10,860-ph*20,ox+10,900-ph*20),90,270,fill=MUTE,width=4)
def bacon(d,i):
    stick(d,W/2-60,820,1.4); face(d,W/2-60,820,1.4)
    bob=int(8*math.sin(i/3))
    d.rounded_rectangle((W/2+30,960+bob,W/2+190,1000+bob),14,fill=(214,180,130)); d.rectangle((W/2+40,1000+bob,W/2+180,1018+bob),fill=(170,80,60)); d.rounded_rectangle((W/2+30,1018+bob,W/2+190,1055+bob),14,fill=(214,180,130))
def walkd(d,i):
    off=(i*8)%360
    for k in range(5):
        tx=(k*260-off)%1300-100; d.line((tx,1330,tx,1150),fill=(90,70,50),width=14); d.ellipse((tx-90,1000,tx+90,1170),fill=(58,74,52))
    stick(d,W/2,1000,1.2,legs=int(30*math.sin(i/4))); face(d,W/2,1000,1.2)
def chat(d,i):
    stick(d,W/2-120,820,1.4,arms='phone'); face(d,W/2-120,820,1.4)
    msgs=['haha state of you','pint later?','who\'s up for 5 a side']
    for k,m in enumerate(msgs):
        if i>k*20: speech(d,W/2+20,560+k*120,m,left=True,size=36)
def talk(d,i):
    stick(d,330,1000,1.3); face(d,330,1000,1.3); stick(d,760,1000,1.3,col=MUTE); face(d,760,1000,1.3,col=MUTE)
    speech(d,820,540,"How you doing, really?",left=False,size=40)
    if i>30: speech(d,150,660,"Honestly? Not great.",left=True,size=40,col=LEATHER)
    if i>60: speech(d,820,780,"Come on, let's talk.",left=False,size=40)
items=[(5,'A proper brew',brew),(4,'Bacon sandwich',bacon),(3,'A walk, no phone',walkd),(2,'The group chat',chat),(1,'Actually talking to someone',talk)]
for n,l,fn in items: A.append(encode_frames(item(n,l,fn),N,f'a{n}'))
A.append(encode_still(card(title='Number 1 is free.',body='And it works every time.'),2.4,'a6'))
A.append(encode_still(card(title='Send this to the mate who needs a brew and a chat.'),2.6,'a7'))
A.append(encode_still(card(body=CTA_BODY,small=CTA_BTN,kind='cta'),2.8,'a8'))
join2(A,'Reel A Bad day fixes ranked')

# ===== B: your head during a gym session =====
B=[encode_still(card(title='Your head during a gym session.'),2.0,'b0')]
def bar(d,v):
    d.text((140,330),'Head',font=S(32),fill=MUTE,anchor='lm'); d.rounded_rectangle((260,315,940,345),15,fill=LEATHER); d.rounded_rectangle((260,315,260+680*v,345),15,fill=BRASS)
stages=[('Driving there','"Why am I doing this?"',0.25,0.3,'frown','down'),
        ('Warm up','"Still not sure about this."',0.3,0.45,'flat','down'),
        ('Middle of the session','"I am a machine."',0.45,0.85,'smile','lift'),
        ('Walking out','"Best decision I made all week."',0.85,0.97,'smile','down')]
def stagef(lab,quote,a,b,m,pose):
    def f(i):
        im,d=base(); t=ease(i/40); bar(d,a+(b-a)*t)
        d.text((W/2,470),lab,font=S(40),fill=MUTE,anchor='mm')
        y=960
        if pose=='lift':
            up=int(60*abs(math.sin(i/5))); stick(d,W/2,y,1.4); face(d,W/2,y,1.4,m)
            d.line((W/2-180,y-60-up,W/2+180,y-60-up),fill=INK,width=12); d.rectangle((W/2-215,y-110-up,W/2-180,y-10-up),fill=BRASS); d.rectangle((W/2+180,y-110-up,W/2+215,y-10-up),fill=BRASS)
        else:
            stick(d,W/2,y,1.4); face(d,W/2,y,1.4,m)
        title_pop(d,quote,i,1520,58,INK); return im
    return f
for k,s_ in enumerate(stages): B.append(encode_frames(stagef(*s_),int(3.0*FPS),f'b{k+1}'))
B.append(encode_still(card(title='Moving is medicine for your head.',body='Low day? Even 15 minutes counts. Head Office plans it around how you feel.'),3.0,'b6'))
B.append(encode_still(card(title='Tag your gym partner.'),2.0,'b7'))
B.append(encode_still(card(body=CTA_BODY,small=CTA_BTN,kind='cta'),2.8,'b8'))
join2(B,'Reel B Your head at the gym')

# ===== C: Christmas expectation vs reality =====
C=[encode_still(card(title='Christmas.',body='Expectation vs reality.'),2.0,'c0')]
def label(d,t,col): d.rounded_rectangle((W/2-220,250,W/2+220,330),40,fill=col); d.text((W/2,290),t,font=SB(40),fill=(237,227,213),anchor='mm')
def table(d,mood,i,argue=False):
    d.rounded_rectangle((200,1080,880,1130),20,fill=LEATHER)
    for k,x in enumerate([260,440,640,820]):
        jig=int(10*math.sin(i/2+k)) if argue else 0
        stick(d,x+jig,840,1.0,col=INK if k==0 else MUTE); face(d,x+jig,840,1.0,mood,col=INK if k==0 else MUTE)
    if argue:
        d.rectangle((420,1040,660,1080),fill=(120,150,110)); d.text((540,1060),'MONOPOLY',font=SB(24),fill=(237,227,213),anchor='mm')
        for k in range(4):
            x=300+k*180; d.text((x,700+int(8*math.sin(i/2+k))),'!!',font=SB(56),fill=(194,126,102),anchor='mm')
def turkey(d,i,burnt):
    col=(60,40,30) if burnt else (200,150,90)
    d.ellipse((380,900,700,1100),fill=col); d.rounded_rectangle((300,1090,780,1120),15,fill=LEATHER)
    if burnt:
        for k in range(4):
            ph=(i/5+k)%4; x=440+k*60
            d.ellipse((x-25,850-ph*60,x+25,900-ph*60),fill=(90,80,75))
    else:
        for k in range(3): x=470+k*70; d.arc((x-12,830,x+12,880),90,270,fill=MUTE,width=4)
def sofa(d,i,asleep):
    d.rounded_rectangle((180,1080,760,1200),30,fill=LEATHER); d.rounded_rectangle((180,960,260,1200),30,fill=LEATHER)
    stick(d,420,925,1.2,sit=True); face(d,420,925,1.2,'flat' if asleep else 'smile')
    if asleep:
        for k in range(3):
            ph=(i/8+k)%3; d.text((520+k*40+ph*20,760-k*60-ph*30),'z',font=serif(60+k*10),fill=BRASS,anchor='mm')
    else:
        d.text((W/2,780),'"Tomorrow I\'ll go for a run."',font=serif(46),fill=INK,anchor='mm')
pairs=[('Cosy family dinner',lambda d,i:table(d,'smile',i),'Arguing over Monopoly',lambda d,i:table(d,'frown',i,True)),
       ('The perfect turkey',lambda d,i:turkey(d,i,False),'The turkey',lambda d,i:turkey(d,i,True)),
       ('A productive Boxing Day',lambda d,i:sofa(d,i,False),'Asleep by 3pm',lambda d,i:sofa(d,i,True))]
for k,(ea,ed,ra,rd) in enumerate(pairs):
    def fe(i,ea=ea,ed=ed): im,d=base(); label(d,'EXPECTATION',BRONZE); ed(d,i); title_pop(d,ea,i,1520,60,INK); return im
    def fr(i,ra=ra,rd=rd): im,d=base(); label(d,'REALITY',(140,80,60)); rd(d,i); title_pop(d,ra,i,1520,60,INK); return im
    C.append(encode_frames(fe,int(2.2*FPS),f'c{k}e')); C.append(encode_frames(fr,int(2.6*FPS),f'c{k}r'))
C.append(encode_still(card(title="Whatever yours looks like, it's fine.",body='Look after your head this week. Step outside when you need to.'),3.0,'c7'))
C.append(encode_still(card(title='Send this to the family group chat. 😅'.replace(' 😅','')),2.2,'c8'))
C.append(encode_still(card(body=CTA_BODY,small=CTA_BTN,kind='cta'),2.8,'c9'))
join2(C,'Reel C Christmas expectation vs reality')
print('ok')
