import numpy as np,soundfile as sf,subprocess
from scenes import T,E,B,F0,F1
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
on(-1,B[1],.03);on(T[13]-.1,T[14]-.1,.06);on(B[5],B[6],.03)
for h,e in((T[13]+3.9,T[14]),(T[15]+.9,B[5])):env+=.13*np.clip((x-h)/.2,0,1)*np.clip((e-x)/.6,0,1)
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
def wob(d=.5,f=300):      # wobbly slide whistle
    t=tt(d);p=2*np.pi*np.cumsum(f+70*np.sin(2*np.pi*7*t))/sr;return np.sin(p)*np.sin(np.pi*t/d)
def paper():
    t=tt(.14);return filt(rng.normal(size=len(t)),1500,8000)*np.exp(-t*38)*1.4
def swell(d=3.):
    t=tt(d);x=filt(rng.normal(size=len(t)),200,1100);return x/x.std()*.2*np.sin(np.pi*t/d)*(1+.4*np.sin(2*np.pi*1.05*t))
def mow(d):     # little petrol mower
    t=tt(d);p=np.cumsum(62+4*np.sin(2*np.pi*3*t))/sr*2*np.pi;x=np.tanh(2*np.sin(p)+1.2*np.sin(2*p))+.5*filt(rng.normal(size=len(t)),800,4000);return x*.3*np.minimum(1,np.minimum(t*3,(d-t)*3))
def rustle(d=.5):
    t=tt(d);x=filt(rng.normal(size=len(t)),2500,9000);return x/x.std()*.2*np.sin(np.pi*t/d)*(1+.5*np.sin(2*np.pi*11*t))
def shine():
    t=tt(1.);return sum(np.sin(2*np.pi*f*t)*np.exp(-np.maximum(0,t-k*.07)*5)*(t>k*.07) for k,f in enumerate((1047,1319,1568,2093)))*.22
def purr(d=1.2):
    t=tt(d);x=filt(rng.normal(size=len(t)),80,500);return x/x.std()*.25*(.5+.5*np.sin(2*np.pi*24*t))*np.sin(np.pi*t/d)
add(step(),.03,.7);add(whoosh(.9),.08,.45);add(boing(460,820),T[1]+.95,.2);add(ping(),T[1]+1.2,.22);add(wob(.5,420),T[2]+.05,.16);add(stampy(),T[2],.4)
add(boing(380,700),T[3]+.05,.18);add(wob(.7,240),T[3]+.25,.08);add(ping(),T[3]+.95,.25);add(stampy(),T[3]+1.98,.4);add(blip(700),T[3]+2.4,.2)
add(blip(620),T[4]+.1,.2);add(ping(),T[4]+2.0,.25);add(wob(.7,300),T[5]+.15,.14);add(boing(420,800),T[5]+.75,.2);add(ping(),T[5]+1.5,.18);add(stampy(),T[5]+1.8,.4)
for q in np.arange(T[6]-.05,F0-.05,.265):add(step(),q,.55)
add(whoosh(1.1),F0,.5);add(stampy(),F1-.03,.7);add(rustle(.4),F1,.3)
for q,f in((T[7],520),(T[7]+.72,620),(T[7]+1.45,760)):add(stampy(),q,.4);add(boing(f,f*1.5),q+.02,.2)
for i,q in enumerate(np.linspace(T[8]+.1,T[8]+2.1,5)):add(blip(480+70*i),q,.13)
add(shine(),T[8]+2.5,.2);add(whoosh(1.2),T[8]+1.4,.3);add(stampy(),E[8]-.02,.4)
add(riser(1.5),T[9]+.55,.16);add(ping(),T[9]+2.05,.22);add(blip(700),T[10]+.05,.2);add(riser(.5),T[10]+.75,.2);add(ping(),T[10]+1.0,.25);add(stampy(),T[10]+.78,.4)
add(whoosh(1.6),T[11]+1.6,.35);add(stampy(),T[11]+3.4,.5);add(rustle(.4),T[11]+3.4,.4)
add(whoosh(.6),T[12]-.08,.3);add(thump(),T[12]+.55,.9);add(aww(),T[12]+.62,.13);add(wob(.45,350),T[12]+1.25,.15);add(boing(240,620,.4),T[12]+2.0,.34);add(boing(240,560,.35),T[12]+2.75,.2)
add(stampy(),T[13]+.15,.5);add(whistle(.3),T[13]+1.1,.06);add(whoosh(2.2),T[13]+1.5,.4);add(shine(),T[13]+4.05,.35);add(stampy(),T[13]+4.05,.4)
for i in range(28):add(blip(440*2**(i/24)),T[14]+.95+i*.042,.10)
add(ping(),T[14]+2.15,.22);add(stampy(),T[15]+.15,.45);add(stampy(),T[15]+1.0,.6);add(boing(420,900),T[15]+1.0,.2)
add(boing(420,840),T[16]+.05,.2);add(boing(520,940),T[16]+2.35,.2);add(boing(420,300),T[16]+2.7,.2)
for b in B[1:-1]+[T[7]-.1,T[8]-.12,T[12]-.12,T[13]-.12,T[14]-.12,T[15]-.1]:add(whoosh(.45),b-.22,.22)
# soft original beat: a strolling 1960s organ groove, 112 bpm with a little swing
bt=60/112;m=np.zeros(N);ch=[(131,165,196,233),(175,220,262,311),(131,165,196,233),(196,247,294,349)]
def put(z,t0,g):
    i=int(t0*sr);z=z[:max(0,N-i)];m[i:i+len(z)]+=z*g
def organ(fs,d):
    t=tt(d);return sum(np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)+.25*np.sin(6*np.pi*f*t) for f in fs)*np.minimum(1,np.minimum(t*120,(d-t)*40))*(1+.15*np.sin(2*np.pi*6.5*t))/len(fs)
for k in range(int(B[-1]/bt)):
    c=ch[(k//4)%4];t0=k*bt;t=tt(.3);w=(c[0],c[1],c[2],c[1])[k%4]/2;t2=tt(.42)
    put(np.sin(2*np.pi*w*t2)*np.exp(-t2*5)+.3*np.sin(4*np.pi*w*t2)*np.exp(-t2*8),t0,.75)
    if k%2==0:put(np.sin(2*np.pi*(48*t+3*(1-np.exp(-t*35))))*np.exp(-t*11),t0,.9)
    else:put(filt(rng.normal(size=len(t)),900,6000)*np.exp(-t*28),t0,.5);put(organ(c[1:],.12),t0,.32)
    put(filt(rng.normal(size=len(t)),6000,13000)*np.exp(-t*60),t0+bt*.64,.35);put(organ(c[1:],.09),t0+bt*.64,.22 if k%4==3 else 0)
out+=m*.11*np.clip((B[-1]-x)/.8,0,1)
mix=out+v*.95;sf.write('mix.wav',np.stack([mix,mix],1)*.7,sr,subtype='FLOAT')
subprocess.run('ffmpeg -y -v error -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 256k mix.m4a',shell=True,check=True)
