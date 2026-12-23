# No music: only the app's own sounds from brand/sounds. `audio.py v` is the 9:16 cut.
import sys, numpy as np, wave
V=sys.argv[1:]==['v'];STEP=36 if V else 20;ES=600 if V else 560
SR=48000;F=ES+120;N=int(SR*F/30);rng=np.random.default_rng(7)
dry=np.zeros(N+SR*3);wet=np.zeros_like(dry)
def add(x,f,g,w=.25):
    i=int(f/30*SR);x=x[:len(dry)-i];dry[i:i+len(x)]+=x*g;wet[i:i+len(x)]+=x*g*w
def lp(x,fc):
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(q/fc)**4),len(x))
def hp(x,fc):
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X*(q/fc)**4/(1+(q/fc)**4),len(x))
def wav(p):
    w=wave.open('/home/user/khandaq/brand/sounds/'+p+'.wav');assert w.getframerate()==SR and w.getnchannels()==1
    x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768;return x/abs(x).max()
add(wav('wood/message_in'),80,.4)
c=wav('clicks/message_in')
for f in (7,14,21,28,34,35.6,37.2,38.8,40.4): add(c,f,.24)
add(wav('wood/message_in'),44,.5)
add(wav('notification'),300,.55,.4)
for f in(320,340):add(wav('message_out'),f,.45);add(wav('message_in'),f+20,.42,.4)
for i in range(5): add(wav('paper/message_in'),420+STEP*i,.45)
add(wav('wood/message_out'),ES+20,.4)
def rev(seed):
    r=np.random.default_rng(seed);t=np.arange(int(SR*1.1))/SR;h=hp(lp(r.normal(size=len(t)),3500),220)*np.exp(-t*6.5);h/=np.sqrt((h**2).sum())
    n=len(wet)+len(h);return np.fft.irfft(np.fft.rfft(wet,n)*np.fft.rfft(h,n),n)[:len(wet)]
s=np.stack([dry+rev(1)*.8,dry+rev(2)*.8],1)[:N]
s=np.tanh(s*1.1);e=np.ones(N);k=int(.35*SR);e[-k:]=np.linspace(1,0,k)**1.5;s*=e[:,None];s*=.6/abs(s).max()
w=wave.open('av.wav' if V else 'a.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((s*32767).astype('<i2').tobytes())
