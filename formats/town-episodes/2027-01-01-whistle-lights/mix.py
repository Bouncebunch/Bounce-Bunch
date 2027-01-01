import sys,json,wave,numpy as np
import os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));sys.argv=['x'];from kit import Snd,SR,pi
J=json.load(open('time.json'));ST,C,SH,TOT=J['ST'],J['CUTS'],J['SH'],J['TOT'];s=Snd(TOT);rg=np.random.default_rng(1)
def nz(v,d,g,k=6,lp=1):
    x=rg.normal(size=int(d*SR));x=np.convolve(x,np.ones(lp)/lp,'same')*np.sqrt(lp);s.add(v,x*np.exp(-np.arange(len(x))/SR*k),g)
# soft night-time arpeggio under the whole episode
q=60/104/2;CHD=[[57,60,64,69],[53,57,60,65],[55,59,62,67],[52,55,59,64]];k=0
while k*q<TOT-.8:
    v=k*q;c=CHD[(k//8)%4]
    s.note(v,c[[0,2,1,3,0,3,1,2][k%8]]+12,.07,.3)
    if k%4==0:s.note(v,c[0]-12,.14,.4)
    k+=1
# whistles: a rising sweep and a short answer note
for v in SH:
    s.sweep(v,1100,1900,.55,.2);s.note(v+.6,84,.2,.25)
# the night falls: a low drone
s.note(ST[4]+.2,40,.12,2.6);s.note(ST[4]+.2,47,.08,2.6)
# the lamps come on: a bright rising sparkle
for i,m in enumerate([76,79,83,84,88,91]):s.note(ST[7]+.25+i*.09,m,.2,.5)
# speech starts get a soft shimmer
for v in ST:nz(v-.08,.2,.03,9,8)
# the twist: a short sting and a kick
s.kick(ST[8]-.1,.8)
s.sweep(ST[8]-.05,600,300,.3,.18)
o=np.tanh(s.o[:s.n]*1.1)*.75
for i,v in enumerate(ST):
    w=wave.open(f'l{i}.wav');x=np.frombuffer(w.readframes(9**9),dtype='<i2')/32768;x=x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.17;x=np.tanh(x*1.2)/1.1
    a=int(v*SR);x=x[:len(o)-a];m=np.ones(len(o));f=int(.08*SR);m[max(0,a-f):a+len(x)+f]=.5;m=np.convolve(m,np.ones(f)/f,'same');o*=m;o[a:a+len(x)]+=x
o=o/np.abs(o).max()*.93;o[-1500:]*=np.linspace(1,0,1500);w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes())
