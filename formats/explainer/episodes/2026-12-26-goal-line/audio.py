import numpy as np,soundfile as sf,subprocess
from scenes import T,E,B,WB,KC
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
on(-1,B[1],.03);on(B[2],T[9]-.1,.035);on(B[5],T[17]-.1,.035)
for h,e in((WB,T[8]+1.6),(KC,T[17]+.3),(T[18]+2.4,B[6]+.2)):env+=.11*np.clip((x-h)/.25,0,1)*np.clip((e-x)/.6,0,1)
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
kick=T[7]+2.25
for t in[kick,KC,T[8]+.75]:add(thump(),t,.6)
add(ping(),WB,.55)
for t in[0,kick,KC]:add(whoosh(.6),t,.35)
for t in[1.05,T[4]+.82,T[5]+.52,T[8]+2.27,T[9]+2.02]:add(stampy(),t,.5)
for t in[T[1]+.55,T[2]+.6,T[17]+.3,T[6]+.9,T[5]+1.5,T[12]+2.15,T[14]+2.5,T[18]+2.45,T[19]+1,T[19]+1.75]:add(boing(420,840),t,.22)
add(sum(np.pad(blip(f),(int(i*.09*sr),int((3-i)*.09*sr))) for i,f in enumerate((660,880,1100,1320))),T[3]+2.7,.22)
for i in range(5):add(blip(900+130*i),T[10]+.15+i*.16,.16);add(tick(1200+120*i),T[11]+1+i*.17,.2)
add(blip(700),T[11]+.3,.2);add(blip(930),T[12]+.35,.2);add(blip(1400),T[12]+1.75,.25)
for i in range(6):add(tick(1700),T[14]+.2+i*.3,.14)
for q in(0,.42,.84):add(buzz(),T[14]+2.05+q,.16)
add(aww(),T[8]+2.35,.2)
for i in(0,.4):add(tick(1100),T[18]+.45+i,.25)
for b in B[1:-1]:add(whoosh(.45),b-.22,.22)
# soft original beat: 104 bpm
bt=60/104;m=np.zeros(N);ch=[(147,175,220),(117,147,175),(131,165,196),(110,139,165)]
for k in range(int(B[-1]/bt)):
    c=ch[(k//4)%4];i=int(k*bt*sr);t=tt(.45)
    for x_,o in((np.sin(2*np.pi*(48*t+3*(1-np.exp(-t*35))))*np.exp(-t*11)*(k%2==0),0),(filt(rng.normal(size=len(t)),5000,12000)*np.exp(-t*60)*.35,bt/2),(sum(np.sin(2*np.pi*2*c[(k+j)%3]*t)*np.exp(-t*8) for j in(0,))*.35,0),(np.sin(2*np.pi*c[0]/2*t)*np.exp(-t*5)*.6,0)):
        j=i+int(o*sr);z=x_[:max(0,N-j)];m[j:j+len(z)]+=z
out+=m*.11*np.clip((B[-1]-x)/.8,0,1)
mix=out+v*.95;sf.write('mix.wav',np.stack([mix,mix],1)*.7,sr,subtype='FLOAT')
subprocess.run('ffmpeg -y -v error -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 256k mix.m4a',shell=True,check=True)
