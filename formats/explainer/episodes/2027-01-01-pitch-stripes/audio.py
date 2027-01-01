import numpy as np,soundfile as sf,subprocess
from scenes import T,E,B,WIPE,FL,FD,UP0,UP1,DN0,DN1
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
on(-1,B[1],.045);on(B[3],B[5],.035)
for h,e in((T[12]+2.3,T[13]),(T[13]+2.6,T[14]+.4)):env+=.08*np.clip((x-h)/.25,0,1)*np.clip((e-x)/.6,0,1)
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
add(boing(420,760),.02,.2);add(whoosh(.5),WIPE,.4);add(stampy(),1.02,.45)
add(blip(660),T[1]+.45,.22);add(blip(780),T[1]+.75,.22);add(ping(),T[1]+1.75,.2);add(boing(520,900),T[2]+.45,.2)
for q in range(3):add(rustle(.6),T[3]+1.5+q*.5,.25)
add(stampy(),T[3]+1.8,.4)
add(mow(T[5]-T[4]-.1),T[4]+.1,.16);add(mow(E[5]-T[5]-.4),T[5]+.5,.16);add(blip(880),T[4]+1.9,.2);add(blip(700),T[5]+2.0,.2);add(boing(400,700),T[5]+.35,.18)
add(shine(),T[6]+.05,.3);add(whoosh(.5),T[7]-.1,.25)
for i in range(3):add(blip(1100+120*i),T[7]+3.5+i*.1,.16);add(blip(520-60*i),T[8]+1.9+i*.1,.16)
add(ping(),T[7]+4.9,.22);add(boing(420,240),T[8]+2.5,.22);add(whoosh(.5),T[8]-.2,.25)
add(blip(700),T[9]+.15,.2);add(whoosh(FD),FL,.5);add(ping(),FL+FD-.1,.25);add(stampy(),FL+FD-.12,.45)
add(boing(380,640),T[11]+.3,.18);add(boing(460,760),T[11]+.65,.18);add(stampy(),T[11]+1.9,.4)
add(mow(2.9),T[12]+1.4,.13);add(ping(),T[12]+2.3,.18)
add(whistle(.5),T[13]-.02,.10);add(stampy(),T[13]+.55,.35);add(whoosh(.3),T[13]+2.1,.3);add(stampy(),T[13]+2.65,.5);add(whoosh(.5),T[14]+.1,.35)
add(blip(660),T[15]+.1,.2);add(rustle(UP1-UP0+.1),UP0,.5);add(rustle(DN1-DN0+.1),DN0,.5);add(purr(),DN1,.4);add(stampy(),DN1+.3,.4)
add(boing(420,840),T[16]+.15,.2);add(boing(520,940),T[16]+1.95,.2)
for b in B[1:-1]:add(whoosh(.45),b-.22,.22)
# soft original beat: 124 bpm
bt=60/124;m=np.zeros(N);ch=[(147,185,220),(123,147,185),(98,123,147),(110,139,165)]
for k in range(int(B[-1]/bt)):
    c=ch[(k//4)%4];i=int(k*bt*sr);t=tt(.45)
    for x_,o in((np.sin(2*np.pi*(48*t+3*(1-np.exp(-t*35))))*np.exp(-t*11),0),(filt(rng.normal(size=len(t)),5000,12000)*np.exp(-t*60)*.35,bt/2),(sum(np.sin(2*np.pi*2*c[(k*2+j)%3]*t)*np.exp(-t*8) for j in(0,))*.35,0),(np.sin(2*np.pi*c[0]/2*t)*np.exp(-t*5)*.6,0)):
        j=i+int(o*sr);z=x_[:max(0,N-j)];m[j:j+len(z)]+=z
out+=m*.11*np.clip((B[-1]-x)/.8,0,1)
mix=out+v*.95;sf.write('mix.wav',np.stack([mix,mix],1)*.7,sr,subtype='FLOAT')
subprocess.run('ffmpeg -y -v error -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 256k mix.m4a',shell=True,check=True)
