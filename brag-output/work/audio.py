import numpy as np, wave
SR=48000;F=680;N=int(SR*F/30);rng=np.random.default_rng(7)
dry=np.zeros(N+SR*3);wet=np.zeros_like(dry)
def add(x,f,g,w=.25):
    i=int(f/30*SR);x=x[:len(dry)-i];dry[i:i+len(x)]+=x*g;wet[i:i+len(x)]+=x*g*w
def lp(x,fc):
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(q/fc)**4),len(x))
def hp(x,fc):
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X*(q/fc)**4/(1+(q/fc)**4),len(x))
def doum(f0=78,d=.5):
    t=np.arange(int(SR*d*2))/SR;ph=2*np.pi*np.cumsum(f0*(1+.5*np.exp(-t*38)))/SR
    x=np.sin(ph)*np.exp(-t/d*4)+.35*np.sin(ph*1.593)*np.exp(-t/d*9)+.18*np.sin(ph*2.14)*np.exp(-t/d*13)
    n=lp(rng.normal(size=len(t)),900)*np.exp(-t*55);return (x+n*1.2)*np.minimum(1,t/.002)
def tak(v=1):
    t=np.arange(int(SR*.16))/SR
    x=.5*np.sin(2*np.pi*410*t)*np.exp(-t*45)+.3*np.sin(2*np.pi*655*t)*np.exp(-t*60)+hp(lp(rng.normal(size=len(t)),4200),900)*np.exp(-t*70)*.9
    return x*np.minimum(1,t/.0015)
def wav(p):
    w=wave.open('/home/user/khandaq/brand/sounds/'+p+'.wav');assert w.getframerate()==SR and w.getnchannels()==1
    x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768;return x/abs(x).max()
B=20
for b in range(34):
    f=b*B
    if b<4:
        if b==0: add(doum(),f,.3)
        continue
    bar=(b-4)%4; quiet=.6 if 10<=b<15 else 1      # the wait, before Amina is online
    if b<33:
        if bar==0: add(doum(),f,.4*quiet)
        if bar==2 and quiet==1: add(doum(84,.4),f+10,.24)
        if bar in(1,3): add(tak(),f,.3*quiet)
        if quiet==1:
            add(tak(),f+10,.16); 
            if b>=15: add(tak(),f+15,.1);add(tak(),f+5,.07)
for f in (80,200,300,420,560): add(doum(66,.8),f,.2,.3)
add(doum(62,1.1),660,.42,.4)
c=wav('clicks/message_in')
for f in (7,14,21,28,34,35.6,37.2,38.8,40.4): add(c,f,.24)
add(wav('wood/message_in'),44,.5)
add(wav('notification'),300,.55,.4)
for f in(320,340):add(wav('message_out'),f,.45);add(wav('message_in'),f+20,.42,.4)
for i in range(5): add(wav('paper/message_in'),420+20*i,.26)
add(wav('wood/message_out'),580,.35)
def rev(seed):
    r=np.random.default_rng(seed);t=np.arange(int(SR*1.1))/SR;h=hp(lp(r.normal(size=len(t)),3500),220)*np.exp(-t*6.5);h/=np.sqrt((h**2).sum())
    n=len(wet)+len(h);return np.fft.irfft(np.fft.rfft(wet,n)*np.fft.rfft(h,n),n)[:len(wet)]
s=np.stack([dry+rev(1)*.8,dry+rev(2)*.8],1)[:N]
s=np.tanh(s*1.1);e=np.ones(N);k=int(.35*SR);e[-k:]=np.linspace(1,0,k)**1.5;s*=e[:,None];s*=.7/abs(s).max()
w=wave.open('a.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((s*32767).astype('<i2').tobytes())
