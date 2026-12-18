import os as _o; TOOLS=_o.path.dirname(_o.path.abspath(__file__)); ROOT=_o.path.dirname(TOOLS)
exec(open(TOOLS+'/base_xmas.py').read().split('# ===== MON')[0])
import math, shutil, sys
DST=ROOT+'/posts'
ease=lambda t:1-(1-min(max(t,0),1))**3
def face(d,x,y,s,mood='smile',col=INK):
    r=int(16*s)
    if mood=='smile': d.arc((x-r,y-r//2,x+r,y+r+4),20,160,fill=col,width=int(5*s))
    elif mood=='frown': d.arc((x-r,y+r//2,x+r,y+2*r),200,340,fill=col,width=int(5*s))
    else: d.line((x-r,y+r//2,x+r,y+r//2),fill=col,width=int(5*s))
    d.ellipse((x-r//2-5,y-10,x-r//2+5,y),fill=col); d.ellipse((x+r//2-5,y-10,x+r//2+5,y),fill=col)
def bar(d,v,label='Dave\'s head'):
    d.text((110,250),label,font=S(30),fill=MUTE,anchor='lm')
    d.rounded_rectangle((110,280,970,312),16,fill=LEATHER)
    col=(194,126,102) if v<0.35 else (154,123,80) if v<0.6 else BRASS
    d.rounded_rectangle((110,280,110+860*max(v,0.03),312),16,fill=col)
def timelabel(d,t): d.text((W/2,390),t,font=SB(40),fill=BRASS,anchor='mm')
def caption(d,t,y=1560,size=56,col=INK):
    for k,ln in enumerate(wrap(d,t,serif(size),920)): d.text((W/2,y+k*size*1.2),ln,font=serif(size),fill=col,anchor='mm')
def phone(d,x,y,w=380,h=700):
    d.rounded_rectangle((x,y,x+w,y+h),48,fill=(10,8,6),outline=LINE,width=4)
    d.rounded_rectangle((x+14,y+14,x+w-14,y+h-14),38,fill=(31,24,19))
    d.text((x+40,y+60),'Head Office',font=serif(32),fill=INK,anchor='lm')
    return x+30,y+110,x+w-30,y+h-30
def scale(d,box,picked,i):
    x0,y0,x1,y1=box; d.text((x0,y0+10),'How are you today?',font=S(24),fill=MUTE,anchor='lm')
    cw=(x1-x0-16)/5
    for n in range(10):
        r,c=divmod(n,5); bx=x0+c*(cw+4); by=y0+50+r*70
        on=picked is not None and n+1==picked
        d.rounded_rectangle((bx,by,bx+cw,by+60),12,fill=BRASS if on else LEATHER,outline=(237,227,213) if on else None,width=3)
        d.text((bx+cw/2,by+30),str(n+1),font=serif(28),fill=(21,16,12) if on else (237,227,213),anchor='mm')
def bubble(d,box,y,text,who='me',size=24):
    x0,_,x1,_=box; f=S(size); lines=wrap(d,text,f,x1-x0-70); h=len(lines)*int(size*1.3)+30
    if who=='me': bx0=x0+50; bx1=x1; fill=LEATHER
    else: bx0=x0; bx1=x1-40; fill=CARD
    d.rounded_rectangle((bx0,y,bx1,y+h),18,fill=fill,outline=LINE,width=2)
    if who!='me': d.text((bx0+16,y+14),'Skipper',font=serif(20),fill=BRASS,anchor='lm')
    yy=y+(34 if who!='me' else 15)+(0 if who=='me' else 6)
    for ln in lines: d.text((bx0+16,yy+size*0.6),ln,font=f,fill=INK,anchor='lm'); yy+=int(size*1.3)
    return y+h+(20 if who=='me' else 30)
def save(parts,name):
    lst=f'{OUT}/{name}.txt'; open(lst,'w').write(''.join(f"file '{x}'\n" for x in parts))
    tmp=f'{OUT}/{name}.tmp.mp4'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',lst,'-c','copy','-movflags','+faststart',tmp],check=True)
    shutil.move(tmp,f'{DST}/{name}.mp4')
F=lambda s:int(s*FPS)

def ep1():
    P=[]
    P.append(encode_still(card(title='A day in Dave\'s head.',body='Episode 1'),2.0,'e1t'))
    # 7am alarm
    def s1(i):
        im,d=base(); bar(d,0.3); timelabel(d,'7:00am')
        d.rounded_rectangle((150,1150,930,1230),30,fill=LEATHER)
        stick(d,420,1000,1.2,sit=True); face(d,420,1000,1.2,'flat')
        shake=int(10*math.sin(i*2)) if i<F(1.2) else 0
        d.rectangle((760+shake,1060,860+shake,1140),outline=BRASS,width=6); d.text((810+shake,1100),'7:00',font=SB(30),fill=BRASS,anchor='mm')
        if i<F(1.2): d.text((810,1000),'BEEP BEEP',font=SB(36),fill=(194,126,102),anchor='mm')
        caption(d,'Dave wakes up. Already feels like a Monday.' if i<F(2) else 'Opens Head Office. Checks in.')
        if i>F(2):
            box=phone(d,600,460,360,520); scale(d,box,4 if i>F(3) else None,i)
            if i>F(3): d.text((780,950),'Checked in: 4',font=S(26),fill=BRASS,anchor='mm')
        return im
    P.append(encode_frames(s1,F(4.5),'e1s1'))
    # 10am work stress
    def s2(i):
        t=i/F(4); im,d=base(); bar(d,0.3-0.2*ease(t)); timelabel(d,'10:30am')
        d.rectangle((560,980,940,1230),fill=LEATHER); d.rectangle((600,1000,900,1170),fill=CARD,outline=LINE,width=3)
        for k in range(min(5,i//10)): d.text((750,1030+k*30),'URGENT: re: re: re:',font=S(20),fill=(194,126,102),anchor='mm')
        stick(d,330,1000,1.3); face(d,330,1000,1.3,'frown')
        caption(d,'Inbox: 47 emails. All "urgent".')
        if i>F(2.2): d.text((330,830),'!!',font=SB(70),fill=(194,126,102),anchor='mm')
        return im
    P.append(encode_frames(s2,F(4),'e1s2'))
    # toilet break heavy moment
    PH=F(1.6)
    def s3(i):
        im,d=base(); v=0.1+0.25*ease(i/F(6.4)); bar(d,v); timelabel(d,'10:45am. Toilet break.')
        stick(d,300,1000,1.3,arms='phone'); face(d,300,1000,1.3,'flat')
        x0,y0,x1,y1=phone(d,540,560,400,640)
        k,tt=divmod(i,PH); lab=['Breathe in','Hold','Breathe out','Hold'][k%4]; a,b=[(0.4,1),(1,1),(1,0.4),(0.4,0.4)][k%4]
        s_=a+(b-a)*(0.5-0.5*math.cos(math.pi*tt/PH)); r=130*s_; cx=(x0+x1)/2; cy=(y0+y1)/2+20
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=CARD,outline=BRASS,width=5); d.text((cx,cy),lab,font=serif(30),fill=BRASS,anchor='mm')
        d.text((cx,y0+20),'Heavy moment',font=S(24),fill=MUTE,anchor='mm')
        caption(d,'Heavy moment. Four breaths. Nobody needs to know.')
        return im
    P.append(encode_frames(s3,F(6.4),'e1s3'))
    # lunch walk
    def s4(i):
        im,d=base(); bar(d,0.35+0.2*ease(i/F(4.5))); timelabel(d,'1:00pm')
        off=(i*7)%360
        for k in range(5):
            tx=(k*260-off)%1300-100; d.line((tx,1330,tx,1150),fill=(90,70,50),width=14); d.ellipse((tx-90,1000,tx+90,1170),fill=(58,74,52))
        stick(d,W/2,1000,1.2,legs=int(30*math.sin(i/4))); face(d,W/2,1000,1.2,'flat' if i<F(2) else 'smile')
        caption(d,'Move tab said: low day, 15 minute walk. No phone.')
        return im
    P.append(encode_frames(s4,F(4.5),'e1s4'))
    # evening skipper
    msgs=[('me',"Work's doing my head in. Felt like I was drowning today."),('sk',"Sounds like a proper heavy one, mate. You still got through it. What's the one thing that'd make tomorrow lighter?"),('me',"Honestly? Telling my boss I can't do it all.")]
    def s5(i):
        im,d=base(); bar(d,0.55); timelabel(d,'9:30pm')
        d.rounded_rectangle((90,1150,560,1230),30,fill=LEATHER); stick(d,300,1000,1.2,arms='phone',sit=True); face(d,300,1000,1.2,'flat')
        box=phone(d,560,470,420,780); y=box[1]+10
        for k,(w,m) in enumerate(msgs):
            if i>k*F(2.2): y=bubble(d,box,y,m,w,24)
        caption(d,'Gets it off his chest. Skipper actually listens.')
        return im
    P.append(encode_frames(s5,F(7.5),'e1s5'))
    # bingo text a mate
    def s6(i):
        im,d=base(); v=0.55+0.35*ease((i-F(2.5))/F(2)) if i>F(2.5) else 0.55; bar(d,v); timelabel(d,'10:00pm')
        stick(d,300,1000,1.3,arms='phone'); face(d,300,1000,1.3,'smile' if i>F(2.5) else 'flat')
        box=phone(d,560,520,400,700); x0,y0,x1,y1=box
        d.text((x0,y0+10),'Get yourself back',font=S(24),fill=MUTE,anchor='lm')
        sq=['Walk, no phone','Text a mate first','Daylight','Proper meal']
        for k,t in enumerate(sq):
            on=(k==0) or (k==1 and i>F(1.2)); by=y0+50+k*90
            d.rounded_rectangle((x0,by,x1,by+75),14,fill=BRONZE if on else LEATHER); d.text((x0+20,by+37),t,font=S(26),fill=(237,227,213),anchor='lm')
        if i>F(2.5): speech(d,90,560,'Dave: "Pint Friday?"',left=True,size=38)
        if i>F(3.3): speech(d,90,680,'Mate: "Go on then 🍺"'.replace(' 🍺',''),left=True,size=38,col=LEATHER)
        caption(d,'Ticks off "text a mate first". Pint booked.')
        return im
    P.append(encode_frames(s6,F(5.5),'e1s6'))
    P.append(encode_still(card(title='Not every day\'s a good one.',body='But you don\'t have to carry it on your own.'),2.8,'e1e1'))
    P.append(encode_still(card(title='Head Office.',body='Check in. Breathe. Move. Talk. Free, private, on your phone.'),3.0,'e1e2'))
    P.append(encode_still(card(title='Send this to your Dave.'),2.2,'e1e3'))
    P.append(encode_still(card(body=CTA_BODY,small=CTA_BTN,kind='cta'),2.6,'e1cta'))
    save(P,'skit-ep1')

def ep2():
    P=[]
    P.append(encode_still(card(title='Dave\'s Christmas Day.',body='Episode 2'),2.0,'e2t'))
    def s1(i):
        im,d=base(); bar(d,0.75-0.45*ease(i/F(5))); timelabel(d,'3:00pm. Christmas dinner.')
        d.rounded_rectangle((150,1080,930,1130),20,fill=LEATHER)
        for k,x in enumerate([230,420,640,850]):
            jig=int(10*math.sin(i/2+k)) if i>F(1.5) else 0
            stick(d,x+jig,840,1.0,col=INK if k==0 else MUTE); face(d,x+jig,840,1.0,'frown' if i>F(1.5) else 'smile',col=INK if k==0 else MUTE)
        if i>F(1.5):
            speech(d,560,450,'"Who moved the remote?"',left=True,size=36)
            if i>F(2.6): speech(d,140,565,'"Is the turkey meant to be black?"',left=True,size=36,col=LEATHER)
            if i>F(3.6): speech(d,520,680,'"Your go on Monopoly!"',left=True,size=36)
        caption(d,'Lovely. For about 20 minutes.')
        return im
    P.append(encode_frames(s1,F(5.5),'e2s1'))
    PH=F(1.6)
    def s2(i):
        im,d=base(); bar(d,0.3+0.3*ease(i/F(6.4))); timelabel(d,'3:25pm. Back garden.')
        d.ellipse((760,430,860,530),fill=(185,153,106))
        stick(d,300,1000,1.3,arms='phone'); face(d,300,1000,1.3,'flat' if i<F(3) else 'smile')
        x0,y0,x1,y1=phone(d,540,560,400,640)
        k,tt=divmod(i,PH); lab=['Breathe in','Hold','Breathe out','Hold'][k%4]; a,b=[(0.4,1),(1,1),(1,0.4),(0.4,0.4)][k%4]
        s_=a+(b-a)*(0.5-0.5*math.cos(math.pi*tt/PH)); r=130*s_; cx=(x0+x1)/2; cy=(y0+y1)/2+20
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=CARD,outline=BRASS,width=5); d.text((cx,cy),lab,font=serif(30),fill=BRASS,anchor='mm')
        caption(d,'Steps outside. 20 seconds. Four breaths.')
        return im
    P.append(encode_frames(s2,F(6.4),'e2s2'))
    def s3(i):
        im,d=base(); bar(d,0.65); timelabel(d,'3:30pm')
        d.rounded_rectangle((150,1080,930,1130),20,fill=LEATHER)
        for k,x in enumerate([230,420,640,850]): stick(d,x,840,1.0,col=INK if k==0 else MUTE); face(d,x,840,1.0,'smile',col=INK if k==0 else MUTE)
        speech(d,140,560,'"Right. Who\'s for a game?"',left=True,size=38)
        caption(d,'Goes back in. Different man.')
        return im
    P.append(encode_frames(s3,F(3.5),'e2s3'))
    def s4(i):
        im,d=base(); bar(d,0.65+0.25*ease((i-F(4))/F(2)) if i>F(4) else 0.65); timelabel(d,'11:00pm')
        d.rounded_rectangle((90,1150,560,1230),30,fill=LEATHER); stick(d,300,1000,1.2,arms='phone',sit=True); face(d,300,1000,1.2,'smile')
        box=phone(d,560,450,420,820); x0,y0,x1,y1=box
        d.text((x0,y0+10),'Firm Foundation',font=serif(26),fill=BRASS,anchor='lm')
        y=y0+50
        for ln in wrap(d,'What are you grateful for today?',S(24),x1-x0): d.text((x0,y),ln,font=S(24),fill=MUTE,anchor='lm'); y+=32
        if i>F(1): y=bubble(d,box,y+10,"My lot. Even when they're doing my head in.",'me',24)
        if i>F(3): y=bubble(d,box,y,"That's what it's all about, mate. This week, tell one of them they mean a lot to you.",'sk',24)
        caption(d,'Ends the day on what actually matters.')
        return im
    P.append(encode_frames(s4,F(7),'e2s4'))
    P.append(encode_still(card(title='Christmas can be a lot.',body='Head Office is there for the bits in between.'),2.8,'e2e1'))
    P.append(encode_still(card(title='Send this to the family group chat.'),2.2,'e2e2'))
    P.append(encode_still(card(body=CTA_BODY,small=CTA_BTN,kind='cta'),2.6,'e2cta'))
    save(P,'skit-ep2')
which=sys.argv[1]
ep1() if which=='1' else ep2()
print('ok',which)
