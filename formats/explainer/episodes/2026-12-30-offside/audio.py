import numpy as np,soundfile as sf,subprocess
from scenes import T,E,B,KT,TH,A1,A2,A3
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
on(-1,B[1],.04);on(B[1],B[4],.02);on(B[5],T[18]-.1,.03)
i1=T[14]+1.85;i2=T[15]+1.95
for h,e in((A3,T[2]+.1),(i1,B[5]+3.0),(E[18]-.7,B[7]+.2)):env+=.11*np.clip((x-h)/.25,0,1)*np.clip((e-x)/.6,0,1)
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
for q in[A2,KT,T[14]+1.35,T[15]+1.45]:add(thump(),q,.6);add(whoosh(.6),q,.3)
add(whoosh(.7),TH,.35);add(thump(),TH+.95,.3);add(thump(),A1,.3)
add(snap(),KT,.55);add(whoosh(.9),T[11]+.45,.3)
for q in[T[4]+.87,T[8]+.82,T[11]+1.57,T[13]+1.67,T[13]+3.37,i1+.12,i2+.07,T[18]+2.07]:add(stampy(),q,.5)
add(whistle(),i2+.1,.10)
for q in[T[1]+.05,T[2]+.65,T[3]+1.1,T[3]+1.85,T[6]+.1,T[7]+.35,T[7]+2.6,T[9],T[17]+1.15,T[19]+.05,T[19]+.8]:add(boing(420,840),q,.2)
for i,q in enumerate((1.15,1.55,2.05)):add(blip(760+150*i),T[12]+q,.22)
add(boing(520,260),T[13]+.35,.22);add(aww(),i2+.55,.14)
for i,q in enumerate((.1,.75,1.35)):add(blip(700+160*i),T[18]+q,.22);add(tick(1500),T[18]+2.1+.1*i,.25)
add(blip(620),T[5]+1,.2);add(blip(820),T[6]+.8,.2);add(boing(700,350),T[19]+1.75,.2)
for q in np.arange(T[8]+.05,T[8]+.7,.16):add(tick(900),q,.12)
for b in B[1:-1]:add(whoosh(.45),b-.22,.22)
# soft original beat: 112 bpm
bt=60/112;m=np.zeros(N);ch=[(131,165,196),(147,185,220),(110,139,165),(175,220,262)]
for k in range(int(B[-1]/bt)):
    c=ch[(k//4)%4];i=int(k*bt*sr);t=tt(.45)
    for x_,o in((np.sin(2*np.pi*(48*t+3*(1-np.exp(-t*35))))*np.exp(-t*11)*(k%2==0),0),(filt(rng.normal(size=len(t)),5000,12000)*np.exp(-t*60)*.35,bt/2),(sum(np.sin(2*np.pi*2*c[(k*2+j)%3]*t)*np.exp(-t*8) for j in(0,))*.35,0),(np.sin(2*np.pi*c[0]/2*t)*np.exp(-t*5)*.6,0)):
        j=i+int(o*sr);z=x_[:max(0,N-j)];m[j:j+len(z)]+=z
out+=m*.11*np.clip((B[-1]-x)/.8,0,1)
mix=out+v*.95;sf.write('mix.wav',np.stack([mix,mix],1)*.7,sr,subtype='FLOAT')
subprocess.run('ffmpeg -y -v error -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 256k mix.m4a',shell=True,check=True)
