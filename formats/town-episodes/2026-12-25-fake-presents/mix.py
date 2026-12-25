import sys,json,wave,numpy as np
import os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));sys.argv=['x'];from kit import Snd,SR,pi
J=json.load(open('time.json'));J['DUR']=json.load(open('lines.json'))['dur'];ST,C,SH,TOT=J['ST'],J['CUTS'],J['SH'],J['TOT'];s=Snd(TOT);rg=np.random.default_rng(1)
def nz(v,d,g,k=6,lp=1):
    x=rg.normal(size=int(d*SR));x=np.convolve(x,np.ones(lp)/lp,'same')*np.sqrt(lp);s.add(v,x*np.exp(-np.arange(len(x))/SR*k),g)
q=60/124/2;CHD=[[48,55,64,67],[45,52,60,64],[53,57,60,65],[55,59,62,67]];k=0
while k*q<C[6]-.1:
    v=k*q;c=CHD[(k//8)%4];s.note(v,c[[0,2,1,3,0,3,1,2][k%8]]+12,.1,.3)
    if k%4==0:s.note(v,c[0]-12,.2,.4)
    if k%4==2:nz(v,.05,.02,40)
    k+=1
for v in C[1:6]:nz(v-.08,.2,.035,9,8)
def boing(v,g=.14):s.sweep(v,240,620,.16,g)
for a,b in ((0,C[1]),(ST[2]-.1,C[2])):
    v=a+.02
    while v<b-.1:boing(v,.1);v+=1/2.2/(1 if a==0 else 2)
for v in (.6+C[1],.55+C[2],ST[8]+J['DUR'][8]*.55):s.note(v,88,.2,.25);s.note(v+.08,93,.2,.25)
for i in range(20):s.sweep(ST[4]+i*.05,700+i*30,1200+i*30,.05,.12)
s.sweep(C[4]+.02,300,900,.3,.3)
for i in range(10):s.note(C[6]+i*.3,36+(i%2),.28,.3)
for a in (.15,.55,.95):s.kick(ST[9]+a,.9);nz(ST[9]+a,.08,.12,30,6)
k0=ST[9]+J['DUR'][9]+.15
t=np.arange(int(1.6*SR))/SR;s.add(k0,np.tanh(3*np.sin(2*pi*52*t+3*np.sin(2*pi*9*t)))*np.sin(pi*t/1.6),.16);s.sweep(k0,120,700,.9,.3);s.kick(k0+.75,1.0);nz(k0+.75,.35,.16,9,5)
o=np.tanh(s.o[:s.n]*1.1)*.75
for i,v in enumerate(ST):
    w=wave.open(f'l{i}.wav');x=np.frombuffer(w.readframes(9**9),dtype='<i2')/32768;x=x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.17;x=np.tanh(x*1.2)/1.1
    a=int(v*SR);x=x[:len(o)-a];m=np.ones(len(o));f=int(.08*SR);m[max(0,a-f):a+len(x)+f]=.5;m=np.convolve(m,np.ones(f)/f,'same');o*=m;o[a:a+len(x)]+=x
o=o/np.abs(o).max()*.93;o[-1500:]*=np.linspace(1,0,1500);w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes())
