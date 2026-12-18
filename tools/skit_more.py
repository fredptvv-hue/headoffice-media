import os as _o; TOOLS=_o.path.dirname(_o.path.abspath(__file__)); ROOT=_o.path.dirname(TOOLS)
exec(open(TOOLS+'/skit.py').read().split("which=sys.argv[1]")[0])
def sofa(d): d.rounded_rectangle((90,1150,560,1230),30,fill=LEATHER)
def thoughts(d,items,i,start=0,gap=20,x=560,y=520):
    for k,t in enumerate(items):
        if i>start+k*gap: speech(d,x,y+k*110,t,left=True,size=36,col=LEATHER)
def gym_bg(d):
    d.rectangle((700,1160,960,1180),fill=LINE); d.rectangle((720,1080,740,1160),fill=LINE); d.rectangle((920,1080,940,1160),fill=LINE)
def ep3():
    P=[encode_still(card(title="Dave's gym comeback.",body='Episode 3'),2.0,'e3t')]
    def s1(i):
        im,d=base(); bar(d,0.3); timelabel(d,'Monday. 6:00pm.')
        sofa(d); stick(d,300,1000,1.2,arms='phone',sit=True); face(d,300,1000,1.2,'flat')
        thoughts(d,['Not trained in 6 weeks.','Everyone will be staring.','I\'ll go next week.'],i,0,F(1.1),560,500)
        caption(d,"Dave's been 'starting Monday' since October.")
        return im
    P.append(encode_frames(s1,F(4.5),'e3s1'))
    def s2(i):
        im,d=base(); bar(d,0.35); timelabel(d,'6:05pm. Opens Move.')
        sofa(d); stick(d,300,1000,1.2,arms='phone',sit=True); face(d,300,1000,1.2,'flat' if i<F(3) else 'smile')
        box=phone(d,560,450,420,820); x0,y0,x1,y1=box
        d.text((x0,y0+10),'Plan me a session',font=serif(26),fill=BRASS,anchor='lm')
        rows=[('Where','Gym'),('Time','30 min'),("How's your head",'Alright')]
        for k,(a,b) in enumerate(rows):
            if i>k*F(0.8):
                yy=y0+60+k*100; d.text((x0,yy),a,font=S(22),fill=MUTE,anchor='lm'); d.rounded_rectangle((x0,yy+20,x0+190,yy+70),25,fill=BRONZE); d.text((x0+95,yy+45),b,font=S(24),fill=(237,227,213),anchor='mm')
        if i>F(2.6):
            yy=y0+380; d.text((x0,yy),'Full body',font=serif(30),fill=INK,anchor='lm')
            for k,t in enumerate(['Goblet squat  10','Dumbbell row  10','Push ups  8 to 12']): d.text((x0,yy+50+k*40),t,font=S(22),fill=INK,anchor='lm')
        caption(d,'Three taps. Plan sorted. No excuses left.')
        return im
    P.append(encode_frames(s2,F(5),'e3s2'))
    def s3(i):
        im,d=base(); bar(d,0.35+0.15*ease(i/F(4))); timelabel(d,'6:40pm. The gym.')
        gym_bg(d); stick(d,380,1000,1.3); face(d,380,1000,1.3,'flat')
        for k,x in enumerate([700,860]): stick(d,x,880,0.9,col=MUTE); face(d,x,880,0.9,'flat',col=MUTE)
        if i>F(1.5): speech(d,560,600,'Nobody is even looking.',left=True,size=40)
        caption(d,'Spoiler: everyone is too busy with their own set.')
        return im
    P.append(encode_frames(s3,F(4),'e3s3'))
    def s4(i):
        im,d=base(); bar(d,0.5+0.4*ease(i/F(5))); timelabel(d,'7:00pm.')
        up=int(70*abs(math.sin(i/5))); y=1000
        stick(d,W/2,y,1.4); face(d,W/2,y,1.4,'smile')
        d.line((W/2-180,y-60-up,W/2+180,y-60-up),fill=INK,width=12); d.rectangle((W/2-215,y-110-up,W/2-180,y-10-up),fill=BRASS); d.rectangle((W/2+180,y-110-up,W/2+215,y-10-up),fill=BRASS)
        caption(d,'Three sets in: "Why did I ever stop?"')
        return im
    P.append(encode_frames(s4,F(5),'e3s4'))
    def s5(i):
        im,d=base(); bar(d,0.92); timelabel(d,'8:30pm. Home.')
        sofa(d); stick(d,300,1000,1.2,arms='phone',sit=True); face(d,300,1000,1.2,'smile')
        box=phone(d,560,470,420,760); x0,y0,x1,y1=box
        d.text((x0,y0+10),'Moving and your mood',font=serif(24),fill=BRASS,anchor='lm')
        for k,(n,t) in enumerate([('7.4','days you moved'),('5.1',"days you didn't")]):
            yy=y0+60+k*170; d.rounded_rectangle((x0,yy,x1,yy+150),20,fill=CARD,outline=LINE,width=2)
            d.text((x0+24,yy+60),n,font=serif(64),fill=BRASS if k==0 else INK,anchor='lm'); d.text((x0+24,yy+120),t,font=S(22),fill=MUTE,anchor='lm')
        d.text((x0,y0+430),'Example numbers',font=S(18),fill=MUTE,anchor='lm')
        caption(d,'The numbers don\'t lie. Moving helps his head.')
        return im
    P.append(encode_frames(s5,F(4.5),'e3s5'))
    P.append(encode_still(card(title='You don\'t need a comeback.',body='Just one session. Head Office plans it around how you feel.'),3.0,'e3e1'))
    P.append(encode_still(card(title='Tag the mate who keeps saying "next week".'),2.4,'e3e2'))
    P.append(encode_still(card(body=CTA_BODY,small=CTA_BTN,kind='cta'),2.6,'e3cta'))
    save(P,'skit-ep3')
def ep4():
    P=[encode_still(card(title="Dave's Sunday scaries.",body='Episode 4'),2.0,'e4t')]
    def s1(i):
        im,d=base(); bar(d,0.7-0.45*ease(i/F(5))); timelabel(d,'Sunday. 8:00pm.')
        sofa(d); stick(d,300,1000,1.2,sit=True); face(d,300,1000,1.2,'frown' if i>F(1) else 'flat')
        thoughts(d,['Work tomorrow.','That email I ignored.','Did I lock the van?','What even is my life?'],i,F(0.5),F(1),540,460)
        caption(d,'The Sunday dread hits at exactly 8pm.')
        return im
    P.append(encode_frames(s1,F(5.5),'e4s1'))
    msgs=[('me',"Got the Sunday dread. Head won't switch off."),('sk',"Sunday scaries are proper real, mate. Write down the 3 things on your mind, then park them till 9am. They'll still be there."),('me','Done. Feels lighter already.')]
    def s2(i):
        im,d=base(); bar(d,0.25+0.25*ease((i-F(4))/F(3)) if i>F(4) else 0.25); timelabel(d,'8:15pm')
        sofa(d); stick(d,300,1000,1.2,arms='phone',sit=True); face(d,300,1000,1.2,'flat')
        box=phone(d,560,450,420,820); y=box[1]+10
        for k,(w,m) in enumerate(msgs):
            if i>k*F(2.3): y=bubble(d,box,y,m,w,24)
        caption(d,'Gets it out of his head and onto the screen.')
        return im
    P.append(encode_frames(s2,F(7.5),'e4s2'))
    def s3(i):
        im,d=base(); bar(d,0.5+0.2*ease(i/F(4))); timelabel(d,'9:00pm. Sunday reset.')
        items=['Tidy one room','Clothes out for tomorrow','Phone off at 10:30','In bed by 11']
        y=620
        for k,t in enumerate(items):
            s=k*F(0.8); on=i>s+F(0.4)
            if i<s: continue
            d.rounded_rectangle((140,y,204,y+64),14,fill=BRONZE if on else LEATHER,outline=BRASS,width=3)
            if on: d.line([(155,y+34),(168,y+48),(190,y+16)],fill=(237,227,213),width=8)
            d.text((240,y+32),t,font=S(50),fill=INK,anchor='lm'); y+=120
        caption(d,'30 minutes. Monday sorted.')
        return im
    P.append(encode_frames(s3,F(4.5),'e4s3'))
    def s4(i):
        im,d=base(); bar(d,0.75); timelabel(d,'Monday. 7:00am.')
        stick(d,W/2,1000,1.3); face(d,W/2,1000,1.3,'smile')
        caption(d,'Not buzzing. But not dreading it either.')
        return im
    P.append(encode_frames(s4,F(3),'e4s4'))
    P.append(encode_still(card(title='Sunday scaries are normal.',body='You don\'t have to sit in them on your own.'),2.8,'e4e1'))
    P.append(encode_still(card(title='Send this to the mate who hates Sunday nights.'),2.4,'e4e2'))
    P.append(encode_still(card(body=CTA_BODY,small=CTA_BTN,kind='cta'),2.6,'e4cta'))
    save(P,'skit-ep4')
def ep5():
    P=[encode_still(card(title="Dave's January.",body='Episode 5'),2.0,'e5t')]
    def s1(i):
        im,d=base(); bar(d,0.8); timelabel(d,'1st January.')
        d.rounded_rectangle((170,470,910,1180),24,fill=(237,227,213))
        d.text((210,520),'NEW YEAR NEW ME',font=SB(40),fill=(40,30,24),anchor='lm')
        lst=['Run a marathon','Read 50 books','Quit sugar, booze, phone','Wake up at 5am','Learn Spanish','Get abs by Feb']
        for k,t in enumerate(lst):
            if i>k*F(0.4): d.text((210,600+k*90),'• '+t,font=S(42),fill=(40,30,24),anchor='lm')
        caption(d,'Dave, full of ambition.')
        return im
    P.append(encode_frames(s1,F(3.5),'e5s1'))
    def s2(i):
        im,d=base(); bar(d,0.8-0.6*ease(i/F(3))); timelabel(d,'5th January.')
        d.rounded_rectangle((170,470,910,1180),24,fill=(237,227,213))
        d.text((210,520),'NEW YEAR NEW ME',font=SB(40),fill=(40,30,24),anchor='lm')
        lst=['Run a marathon','Read 50 books','Quit sugar, booze, phone','Wake up at 5am','Learn Spanish','Get abs by Feb']
        for k,t in enumerate(lst):
            yy=600+k*90; d.text((210,yy),'• '+t,font=S(42),fill=(40,30,24),anchor='lm')
            if i>k*F(0.35): w=d.textlength('• '+t,font=S(42)); d.line((200,yy,210+w,yy),fill=(194,126,102),width=7)
        caption(d,'Dave, five days later.')
        return im
    P.append(encode_frames(s2,F(3.5),'e5s2'))
    def s3(i):
        im,d=base(); bar(d,0.25+0.2*ease(i/F(4))); timelabel(d,'6th January. Tries something smaller.')
        sofa(d); stick(d,300,1000,1.2,arms='phone',sit=True); face(d,300,1000,1.2,'flat' if i<F(2) else 'smile')
        box=phone(d,560,460,420,600); scale(d,box,6 if i>F(1.5) else None,i)
        caption(d,'One thing. 30 seconds a day. Check in.')
        return im
    P.append(encode_frames(s3,F(4),'e5s3'))
    vals=[4,5,4,6,5,6,7,6,7,7,8,7,8,8]
    def s4(i):
        im,d=base(); bar(d,0.45+0.4*ease(i/F(5))); timelabel(d,'31st January.')
        x0,y0,w,h=140,600,800,520; d.rounded_rectangle((x0-20,y0-60,x0+w+20,y0+h+40),24,fill=CARD,outline=LINE,width=3)
        d.text((x0,y0-25),'Last 14 check ins',font=S(30),fill=MUTE,anchor='lm')
        n=min(len(vals),int(i/F(4)*len(vals))+1); bw=w/len(vals)
        for k in range(n):
            bh=h*vals[k]/10*0.85; d.rounded_rectangle((x0+k*bw+6,y0+h-bh,x0+(k+1)*bw-6,y0+h),8,fill=BRASS if vals[k]>=7 else BRONZE)
        caption(d,'No marathon. No abs. But his head\'s in a better place.')
        return im
    P.append(encode_frames(s4,F(5),'e5s4'))
    P.append(encode_still(card(title='Forget new year, new me.',body='Try new year, same you, looked after properly.'),3.0,'e5e1'))
    P.append(encode_still(card(title='Send this to the mate with 14 resolutions.'),2.4,'e5e2'))
    P.append(encode_still(card(body=CTA_BODY,small=CTA_BTN,kind='cta'),2.6,'e5cta'))
    save(P,'skit-ep5')
import sys
{'3':ep3,'4':ep4,'5':ep5}[sys.argv[1]](); print('ok',sys.argv[1])
