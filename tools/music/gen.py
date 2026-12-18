import numpy as np, wave
SR=44100
def note(f): return 440*2**((f-69)/12)
def pad(freqs,dur):
    t=np.arange(int(SR*dur))/SR; s=np.zeros_like(t)
    for f in freqs:
        for det in (-0.12,0,0.12):
            s+=np.sin(2*np.pi*note(f+det/1)*t)*0.5+0.18*np.sin(2*np.pi*note(f+det)*2*t)
    env=np.minimum(1,t/1.2)*np.minimum(1,(dur-t)/1.2)
    return s*env/len(freqs)/3
def pluck(f,dur=1.6):
    t=np.arange(int(SR*dur))/SR
    return (np.sin(2*np.pi*note(f)*t)+0.3*np.sin(4*np.pi*note(f)*t))*np.exp(-t*3.2)
def track(bpm_beats=False,length=60,seed=1):
    rng=np.random.default_rng(seed)
    prog=[[48,55,64,71],[45,52,60,67],[41,48,57,64],[43,50,59,65]]  # Cmaj7 Am7 Fmaj7 G
    bar=3.0 if bpm_beats else 4.0; out=np.zeros(int(SR*length)+SR*3)
    k=0; tpos=0
    while tpos<length:
        ch=prog[k%4]; i0=int(tpos*SR)
        p=pad(ch,bar+1.0); out[i0:i0+len(p)]+=p*0.55
        for j in range(4):
            if rng.random()<0.7:
                f=rng.choice(ch)+12; pl=pluck(f); s=i0+int(j*bar/4*SR); out[s:s+len(pl)]+=pl*0.12
        if bpm_beats:
            for j in range(8):
                s=i0+int(j*bar/8*SR); n=int(0.05*SR); tt=np.arange(n)/SR
                if j%4==0:
                    kick=np.sin(2*np.pi*(60+80*np.exp(-tt*40))*tt)*np.exp(-tt*25); out[s:s+n]+=kick*0.35
                if j%4==2:
                    sn=rng.standard_normal(n)*np.exp(-tt*45); out[s:s+n]+=sn*0.08
                hh=rng.standard_normal(int(0.02*SR))*np.exp(-np.arange(int(0.02*SR))/SR*200); out[s:s+len(hh)]+=hh*0.03
        tpos+=bar; k+=1
    if bpm_beats:
        cr=np.zeros(len(out)); idx=rng.integers(0,len(out),int(length*30)); cr[idx]=rng.standard_normal(len(idx))*0.25; out+=cr
    out=out[:int(SR*length)]
    # gentle lowpass
    a=0.15; y=np.zeros_like(out); acc=0
    for i in range(0,len(out)):
        acc+=a*(out[i]-acc); y[i]=acc
    y/=np.max(np.abs(y))+1e-9; y*=0.6
    st=np.stack([y,np.roll(y,int(0.012*SR))],1)
    with wave.open('calm.wav' if not bpm_beats else 'lofi.wav','wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype(np.int16).tobytes())
track(False,60,1); track(True,60,2); print('ok')
