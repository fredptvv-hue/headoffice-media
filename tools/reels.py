import os as _o; TOOLS=_o.path.dirname(_o.path.abspath(__file__)); ROOT=_o.path.dirname(TOOLS)
exec(open(TOOLS+'/base_xmas.py').read().split('# ===== MON')[0])
import math, shutil
DST=ROOT+'/posts'
ease=lambda t:1-(1-min(max(t,0),1))**3
def hook(d,text,i,y=420,size=88,col=INK):
    t=ease(i/8); f=serif(int(size*(0.85+0.15*t)))
    lines=wrap(d,text,f,900); yy=y
    for ln in lines: d.text((W/2,yy),ln,font=f,fill=col,anchor='mm'); yy+=size*1.18
    return yy
def tickbox(d,x,y,on,p=1):
    d.rounded_rectangle((x,y,x+64,y+64),14,fill=BRONZE if on else LEATHER,outline=BRASS,width=3)
    if on:
        pts=[(x+15,y+34),(x+28,y+48),(x+50,y+16)]
        d.line(pts,fill=(237,227,213),width=8)
def save(parts,name):
    lst=f'{OUT}/{name}.txt'; open(lst,'w').write(''.join(f"file '{x}'\n" for x in parts))
    tmp=f'{OUT}/{name}.tmp.mp4'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',lst,'-c','copy','-movflags','+faststart',tmp],check=True)
    shutil.move(tmp,f'{DST}/{name}.mp4')
END=lambda tag: encode_still(card(body=CTA_BODY,small=CTA_BTN,kind='cta'),2.4,tag+'cta')

def checklist(name,hk,items,payoff,share):
    n=len(items); per=18; N=12+per*n+30
    def f(i):
        im,d=base(); y=hook(d,hk,i)
        y=max(y+80,700)
        for k,t in enumerate(items):
            start=12+per*k
            if i<start: continue
            a=ease((i-start)/8); x=120-int(60*(1-a))
            on=i>start+8
            tickbox(d,x,y,on); d.text((x+100,y+32),t,font=S(50),fill=INK,anchor='lm'); y+=120
        if i>12+per*n: d.text((W/2,y+90),payoff,font=serif(64),fill=BRASS,anchor='mm')
        return im
    parts=[encode_frames(f,N,name+'a'), encode_still(card(title=share),2.2,name+'b'), END(name)]
    save(parts,name)

def translator(name,hk,rows,payoff,share):
    per=36; N=10+per*len(rows)+20
    def f(i):
        im,d=base(); y=hook(d,hk,i,y=360,size=80); y=max(y+60,600)
        for k,(a,b) in enumerate(rows):
            s=10+per*k
            if i<s: continue
            d.rounded_rectangle((90,y,W-90,y+190),30,fill=CARD,outline=LINE,width=3)
            d.text((140,y+62),a,font=serif(54),fill=INK,anchor='lm')
            if i>s+14:
                t=ease((i-s-14)/8); d.text((140,y+135),'Means: '+b,font=S(42),fill=(int(184+(185-184)*t),int(167*t+0),int(148*t)) if False else BRASS,anchor='lm')
            y+=215
        if i>10+per*len(rows): d.text((W/2,y+60),payoff,font=serif(60),fill=BRASS,anchor='mm')
        return im
    save([encode_frames(f,N,name+'a'), encode_still(card(title=share),2.2,name+'b'), END(name)],name)

def ranked(name,hk,rows,share):
    per=34; N=10+per*len(rows)+20
    def f(i):
        im,d=base(); y=hook(d,hk,i,y=380,size=84); y=max(y+60,620)
        for k,(a,b) in enumerate(rows):
            s=10+per*k
            if i<s: continue
            a_=ease((i-s)/8); x=90+int(400*(1-a_))
            d.rounded_rectangle((x,y,x+900,y+180),30,fill=CARD,outline=LINE,width=3)
            d.text((x+40,y+62),a,font=serif(52),fill=INK,anchor='lm'); d.text((x+40,y+128),b,font=S(40),fill=BRASS,anchor='lm'); y+=205
        return im
    save([encode_frames(f,N,name+'a'), encode_still(card(title=share),2.2,name+'b'), END(name)],name)

def typed(name,lines,share):
    full=' '.join(lines); N=len(full)*2+40
    def f(i):
        im,d=base(); n=min(len(full),i//2); shown=full[:n]
        y=700
        for ln in wrap(d,shown,serif(90),900):
            d.text((W/2,y),ln,font=serif(90),fill=INK,anchor='mm'); y+=110
        if n<len(full) and (i//8)%2==0: d.text((W/2,y),'|',font=serif(90),fill=BRASS,anchor='mm')
        return im
    save([encode_frames(f,N,name+'a'), encode_still(card(title=share),2.4,name+'b'), END(name)],name)

checklist('2026-12-19-mid',"Rules for a good Saturday.",["A lie in (a little one)","Fresh air before 12","Real food, not a takeaway","A laugh with your mates"],"That's the whole plan.","Send this to the lads. 🍻".replace(' 🍻',''))
checklist('2026-12-20-mid',"Do these 4 tonight and Monday hits different.",["Tidy one room","Plan 3 meals","Clothes out for tomorrow","Bed by 11"],"30 minutes. Done.","Save this for every Sunday.")
typed('2026-12-21-mid',["It's Christmas week.","Everyone's looking after everyone else.","Make sure you're on your own list too."],"Send this to the mate who never stops.")
translator('2026-12-22-mid',"Things lads say vs what they actually mean.",[('"I\'m alright."','ask me again.'),('"Just tired, mate."','it\'s been a lot.'),('"Pint later?"','I need a chat.')],"Learn the language. Ask twice.","Send this to the group chat.")
checklist('2026-12-23-mid',"Last minute shopping survival guide.",["Write a list","Set a budget","One shop. In and out.","Nobody needs a 4th candle"],"And breathe.","Tag the one still shopping.")
checklist('2026-12-24-mid',"Christmas Eve checklist. How many can you tick?",["Presents wrapped (badly)","Texted a mate on his own","5 minutes of fresh air","In bed before Santa"],"Sorted.","Merry Christmas Eve from Head Office.")
typed('2026-12-25-mid',["Merry Christmas.","Eat well. Laugh loads.","Text the mate who's on his own today."],"From all of us at Head Office.")
ranked('2026-12-26-mid',"The official Boxing Day leftovers league.",[('1. Turkey sandwich','Undefeated champion'),('2. Cold roasties','Eaten standing at the fridge'),('3. Bubble and squeak','Massively underrated'),('4. Sprouts','Relegated. Again.')],"Fight us in the comments.")
typed('2026-12-27-mid',["You got through more this year than anyone knows.","Be proud of that."],"Send this to someone who needs to hear it.")
print('ok')
