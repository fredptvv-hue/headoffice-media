"""Heavier original beats: 808 sub, saturation, detuned saw pads, reverb, sidechain. python3 heavy.py"""
import numpy as np, wave
from beats import SR, rng, env, clap, hat, shaker, snare, note, save
from scipy.signal import butter, lfilter, fftconvolve

def lp(x,fc):
    b,a=butter(2,fc/(SR/2)); return lfilter(b,a,x)
def hp(x,fc):
    b,a=butter(2,fc/(SR/2),'high'); return lfilter(b,a,x)
def sat(x,d=2.5): return np.tanh(d*x)/np.tanh(d)
IR=None
def reverb(x,mix=0.25,t=1.6):
    global IR
    if IR is None:
        n=int(SR*t); IR=rng.normal(0,1,n)*np.exp(-np.arange(n)/SR*4.5); IR/=np.sqrt((IR**2).sum())
    w=fftconvolve(x,IR)[:len(x)]; return x*(1-mix)+w*mix*0.6

def kick808(f=50,dur=0.9):
    n=int(SR*dur); t=np.arange(n)/SR
    fr=f+120*np.exp(-t*35)
    x=np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*3.2)
    click=rng.normal(0,1,n)*np.exp(-t*400)*0.3
    return sat(x+click,2.0)
def sub(f,dur,glide=None):
    n=int(SR*dur); t=np.arange(n)/SR
    fr=np.full(n,f) if glide is None else f+(glide-f)*np.minimum(t/0.08,1)
    x=np.sin(2*np.pi*np.cumsum(fr)/SR)*np.minimum(t/0.005,1)*np.exp(-t/(dur*0.8))
    return sat(x,3.0)*0.8
def saw(f,t): return 2*((f*t)%1)-1
def pad(freqs,dur,cut=1400):
    n=int(SR*dur); t=np.arange(n)/SR
    x=sum(saw(f*d,t) for f in freqs for d in (0.995,1.0,1.006))/ (3*len(freqs))
    x=lp(x,cut)*np.minimum(t/0.25,1)*np.minimum((dur-t)/0.3+0.01,1)
    return x*0.5
def place(buf,x,at,g=1):
    i=int(at*SR); j=min(len(buf),i+len(x))
    if i<len(buf): buf[i:j]+=x[:j-i]*g

def song(bpm,bars,prog,drums,bassline,cut):
    q=60/bpm; L=bars*4*q; N=int(SR*(L+2))
    D=np.zeros(N); B=np.zeros(N); P=np.zeros(N); side=np.ones(N)
    for b in range(bars):
        t0=b*4*q; ch=prog[b%len(prog)]
        drums(D,b,t0,q,side)
        bassline(B,b,t0,q,ch)
        place(P,pad([note(m) for m in ch],4*q,cut),t0)
    P=reverb(P,0.35)*side; B=B*(0.4+0.6*side)
    D=lp(D,7000)
    mix=D*0.55+B*0.85+P*1.3
    mix=hp(mix,28); mix=mix/ (np.max(np.abs(mix))+1e-9); mix=sat(mix*1.1,1.2)
    return mix[:int(SR*L)]

def duck(side,at,q):
    i=int(at*SR); n=int(SR*q*0.45)
    if i<len(side): side[i:i+n]=np.minimum(side[i:i+n],np.linspace(0.25,1,len(side[i:i+n])))

# UK rap / drill-ish, 140 half time feel
PR=[[57,60,64],[53,57,60],[55,58,62],[52,55,59]]
def rap_drums(D,b,t0,q,side):
    s=q/4
    for k in (0,10): place(D,kick808(48),t0+k*s,0.0)  # kick handled by 808 bass
    for k in (8,): place(D,snare()*0.9,t0+k*s); place(D,clap()*0.6,t0+k*s)
    place(D,clap()*0.7,t0+14*s if b%2 else t0+12*s)
    pat=[0,2,3,4,6,8,10,11,12,14] if b%2 else list(range(0,16,2))+[7,15]
    for k in pat: place(D,hat()*0.9,t0+k*s)
    for k in (0,):duck(side,t0,q)
def rap_bass(B,b,t0,q,ch):
    s=q/4; r=ch[0]-24
    for k,ln,g in ((0,6,None),(7,2,None),(10,4,r+3)):
        place(B,sub(note(r),ln*s,note(g) if g else None),t0+k*s)

# Afrobeats 106
PA=[[57,60,64,67],[53,57,60,64],[55,59,62,65],[52,55,59,62]]
from beats import logdrum
def afro_drums(D,b,t0,q,side):
    s=q/4
    for k in (0,7,10): place(D,kick808(55,0.45),t0+k*s,0.9); duck(side,t0+k*s,q*0.6)
    for k in (4,12): place(D,clap()*0.8,t0+k*s)
    for k in (3,11): place(D,snare()*0.35,t0+k*s)
    for k in range(16): place(D,shaker()*(1.4 if k%2 else 0.9),t0+k*s+(0.012 if k%2 else 0))
    for k in (2,6,14): place(D,hat(open_=True)*0.5,t0+k*s)
def afro_bass(B,b,t0,q,ch):
    s=q/4; r=ch[0]-24
    for k,m in ((0,0),(3,0),(6,7),(8,0),(11,12),(13,7)): place(B,logdrum(note(r+m),0.35)*1.2,t0+k*s)

# House 124
PH=[[57,60,64,67],[53,57,60,64],[50,53,57,60],[55,59,62,65]]
def house_drums(D,b,t0,q,side):
    for k in range(4): place(D,kick808(52,0.4),t0+k*q,1.0); duck(side,t0+k*q,q)
    for k in (1,3): place(D,clap()*0.9,t0+k*q)
    for k in range(4): place(D,hat(open_=True)*0.8,t0+k*q+q/2)
    for k in range(16): place(D,hat()*0.5,t0+k*q/4)
def house_bass(B,b,t0,q,ch):
    r=ch[0]-24
    for k in range(4):
        place(B,sub(note(r),q*0.4)*0.9,t0+k*q+q/2)

if __name__=='__main__':
    save('rap.wav',song(140,35,PR,rap_drums,rap_bass,900))
    save('afro.wav',song(106,27,PA,afro_drums,afro_bass,1600))
    save('house.wav',song(124,31,PH,house_drums,house_bass,2200))
    print('ok')
