import sys,json,wave,numpy as np
import os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));sys.argv=['x'];from kit import Snd,SR,pi
J=json.load(open('time.json'));ST,C,SH,TOT=J['ST'],J['CUTS'],J['SH'],J['TOT'];s=Snd(TOT);rg=np.random.default_rng(1)
def nz(v,d,g,k=6,lp=1):
    x=rg.normal(size=int(d*SR));x=np.convolve(x,np.ones(lp)/lp,'same')*np.sqrt(lp);s.add(v,x*np.exp(-np.arange(len(x))/SR*k),g)
q=60/116/2;CHD=[[48,55,64,67],[45,52,60,64],[53,57,60,65],[55,59,62,67]];k=0
while k*q<C[7]-.6:
    v=k*q
    if not(ST[6]-.1<v<ST[7]+1.2):
        c=CHD[(k//8)%4];s.note(v,c[[0,2,1,3,0,3,1,2][k%8]]+12,.1,.3)
        if k%4==0:s.note(v,c[0]-12,.2,.4)
        if k%4==2:nz(v,.05,.02,40)
    k+=1
for i in range(14):s.note(C[7]+.6+i*.26,38+(i%2),.22,.3)
for v in C[1:7]:nz(v-.08,.2,.035,9,8)
for i,v in enumerate(SH):
    b=i==3;s.sweep(v,1100,140 if b else 300,.65 if b else .4,.4);nz(v+.05,.3,.07,9,3);s.note(v+(.62 if b else .4),88 if not b else 91,.25,.3)
for v in(.95,C[1]+.75,C[2]+.95,C[3]+1.0):s.sweep(v,500,900,.09,.22)
for z in range(2):nz(C[2]+.02+z*.48,.4,.07,3,28)
for i in range(5):s.kick(C[7]+.6+i*.23,.3+.08*i)
t=np.arange(int(1.3*SR))/SR;s.add(C[7]+1.9,np.tanh(3*np.sin(2*pi*58*t+2*np.sin(2*pi*23*t)))*np.sin(pi*t/1.3),.13)
s.sweep(C[7]+2.9,500,1000,.12,.3);s.kick(C[7]+4.3,.9);nz(C[7]+4.28,.25,.2,14,5)
o=np.tanh(s.o[:s.n]*1.1)*.75
for i,v in enumerate(ST):
    w=wave.open(f'l{i}.wav');x=np.frombuffer(w.readframes(9**9),dtype='<i2')/32768;x=x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.17;x=np.tanh(x*1.2)/1.1
    a=int(v*SR);x=x[:len(o)-a];m=np.ones(len(o));f=int(.08*SR);m[max(0,a-f):a+len(x)+f]=.5;m=np.convolve(m,np.ones(f)/f,'same');o*=m;o[a:a+len(x)]+=x
o=o/np.abs(o).max()*.93;o[-1500:]*=np.linspace(1,0,1500);w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes())
