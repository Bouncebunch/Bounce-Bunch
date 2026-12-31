import numpy as np,soundfile as sf,subprocess
from scenes import T,E,B,BANG,MOVE,GO
sr=48000;N=int(B[-1]*sr);rng=np.random.default_rng(1)
v,_=sf.read('vo.wav');v=np.interp(np.arange(N)/sr,np.arange(len(v))/24000,v,right=0);v/=abs(v).max()
def filt(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(F*(1/(1+(lo/np.maximum(f,1))**4))*(1/(1+(f/hi)**4)),len(x))
out=np.zeros(N)
def add(x,t,g):
    i=int(t*sr);x=x[:N-i];out[i:i+len(x)]+=x*g
def tt(d):return np.arange(int(d*sr))/sr
def thump():
    t=tt(.3);return np.sin(2*np.pi*(55*t+6*(1-np.exp(-t*30))))*np.exp(-t*16)+.5*filt(rng.normal(size=len(t)),300,3000)*np.exp(-t*70)
def whoosh(d=.8):
    t=tt(d);x=filt(rng.normal(size=len(t)),400,2200);return x/x.std()*.25*np.sin(np.pi*t/d)**2
def ping():
    t=tt(.9);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*q) for f,q in((620,6),(1410,9),(2380,14)))/3
cr=filt(rng.normal(size=N),250,1400);cr/=cr.std();env=np.zeros(N);x=np.arange(N)/sr
def on(a,b,g):global env;env=np.maximum(env,g*np.clip((x-a)/.3,0,1)*np.clip((b-x)/.4,0,1))
on(-1,B[1],.035);on(B[5],B[6],.035)
for h,e in((T[1]+1.4,T[2]+.3),(T[15]+.9,B[6]+.3)):env+=.08*np.clip((x-h)/.25,0,1)*np.clip((e-x)/.6,0,1)
out+=cr*env*(1+.25*np.sin(x*9)*np.sin(x*2.3))
def tick(f=2200):
    t=tt(.05);return np.sin(2*np.pi*f*t)*np.exp(-t*110)
def boing(f0=300,f1=620,d=.22):
    t=tt(d);return np.sin(2*np.pi*(f0*t+(f1-f0)*t*t/2/d))*np.exp(-t*9)
def aww():      # sad two-note slide
    t=tt(.8);f=np.where(t<.35,330,262-30*(t-.35));p=np.cumsum(f)/sr*2*np.pi;return (np.sin(p)+.4*np.sin(2*p))*np.minimum(1,t*30)*np.exp(-t*2.6)*.5
def buzz(d=.32):
    t=tt(d);return np.sign(np.sin(2*np.pi*155*t))*.5*np.minimum(1,np.minimum(t*80,(d-t)*80))
def blip(f):
    t=tt(.16);return np.sin(2*np.pi*f*t)*np.exp(-t*22)
def stampy():
    t=tt(.22);return np.sin(2*np.pi*90*t)*np.exp(-t*22)+.6*filt(rng.normal(size=len(t)),200,1800)*np.exp(-t*50)
def whistle(d=.45):
    t=tt(d);f=2350+90*np.sign(np.sin(2*np.pi*32*t));return np.sin(2*np.pi*np.cumsum(f)/sr)*np.minimum(1,np.minimum(t*60,(d-t)*30))
def snap():      # camera shutter
    t=tt(.16);n=filt(rng.normal(size=len(t)),1500,9000);return n*(np.exp(-t*90)+np.where(t>.07,np.exp(-(t-.07)*80),0))
def bang():
    t=tt(.55);n=rng.normal(size=len(t));return .9*filt(n,250,5000)*np.exp(-t*26)+np.sin(2*np.pi*70*t)*np.exp(-t*14)
def step():
    t=tt(.12);return filt(rng.normal(size=len(t)),150,1100)*np.exp(-t*45)*1.6
def beep(f=880,d=.12):
    t=tt(d);return np.sin(2*np.pi*f*t)*np.minimum(1,np.minimum(t*200,(d-t)*200))
def riser(d):
    t=tt(d);return np.sin(2*np.pi*(180*t+260*t*t/d))*(t/d)**1.5*.5
add(bang(),BANG,.55);add(whoosh(.7),MOVE,.35)
for q in np.arange(MOVE+.35,T[1]+1.2,.39):add(step(),q,.35)
add(stampy(),T[1]+1.48,.55);add(buzz(),T[1]+1.5,.12);add(boing(420,840),T[2]+.5,.2)
for q in np.arange(T[3]+.05,T[3]+1.05,.1):add(tick(1700),q,.13)
add(boing(),T[3]+1.72,.2);add(bang(),T[4]+.3,.22)
for i in range(6):add(tick(1200+90*i),T[4]+.35+.08*i,.16)
add(buzz(.25),T[4]+2.3,.12);add(blip(880),T[4]+3.1,.22)
add(boing(420,840),T[5]+.05,.2);add(blip(620),T[6]+1.0,.25);add(blip(820),T[6]+1.95,.25);add(blip(1020),T[7]+.5,.25);add(whoosh(.5),T[7]+.5,.25)
add(riser(1.2),T[8]+.4,.16);add(stampy(),T[8]+2.47,.5)
add(thump(),T[9]+2.05,.5);add(beep(990),T[9]+2.5,.12);add(beep(990),T[9]+2.66,.12)
add(bang(),T[11]+.15,.45)
for i in range(8):add(blip(500+70*i),T[11]+.15+[.32,.6,.9,1.19,1.49,1.79,2.1,2.4][i],.12)
add(stampy(),T[11]+2.57,.5);add(bang(),T[12]+.72,.35);add(stampy(),T[12]+1.37,.5)
add(boing(),T[13]+1.05,.2);add(blip(700),T[13]+2.1,.2)
add(bang(),GO,.5);add(riser(.95),GO,.14);add(buzz(.4),GO+.95,.16);add(whoosh(.6),GO+.95,.3)
add(stampy(),T[15]+1.07,.5);add(aww(),T[15]+1.3,.12)
add(boing(420,840),T[16]+.05,.2);add(blip(620),T[16]+.25,.2);add(boing(700,350),T[16]+2.1,.2)
for q in np.arange(T[17]+.05,E[18]+.5,.224):add(step(),q,.14)
add(boing(420,840),T[17]+1.5,.2);add(blip(760),T[18]+.3,.22);add(blip(560),T[18]+.55,.22)
for b in B[1:-1]:add(whoosh(.45),b-.22,.22)
# soft original beat: 126 bpm
bt=60/126;m=np.zeros(N);ch=[(110,131,165),(87,110,131),(131,165,196),(98,123,147)]
for k in range(int(B[-1]/bt)):
    c=ch[(k//4)%4];i=int(k*bt*sr);t=tt(.45)
    for x_,o in((np.sin(2*np.pi*(48*t+3*(1-np.exp(-t*35))))*np.exp(-t*11),0),(filt(rng.normal(size=len(t)),5000,12000)*np.exp(-t*60)*.35,bt/2),(sum(np.sin(2*np.pi*2*c[(k*2+j)%3]*t)*np.exp(-t*8) for j in(0,))*.35,0),(np.sin(2*np.pi*c[0]/2*t)*np.exp(-t*5)*.6,0)):
        j=i+int(o*sr);z=x_[:max(0,N-j)];m[j:j+len(z)]+=z
out+=m*.11*np.clip((B[-1]-x)/.8,0,1)
mix=out+v*.95;sf.write('mix.wav',np.stack([mix,mix],1)*.7,sr,subtype='FLOAT')
subprocess.run('ffmpeg -y -v error -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 256k mix.m4a',shell=True,check=True)
