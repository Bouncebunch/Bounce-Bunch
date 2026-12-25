import numpy as np
from render import *
SR=44100;n=int(TOT*SR)+SR;o=np.zeros((n,2));rng=np.random.default_rng(1)
def add(v,s,g=1,pan=0):
    i=int(v*SR)
    if i<0 or i>=n:return
    s=s[:n-i];o[i:i+len(s),0]+=s*g*(1-pan*.5);o[i:i+len(s),1]+=s*g*(1+pan*.5)
def mar(m,d=.45):
    t=np.arange(int(d*SR))/SR;f=440*2**((m-69)/12);return (np.sin(2*np.pi*f*t)*np.exp(-t*9)+.35*np.sin(2*np.pi*4*f*t)*np.exp(-t*26))*np.minimum(1,t*900)
def sweep(a,b,d):
    t=np.arange(int(d*SR))/SR;f=a*(b/a)**(t/d);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)
t=np.arange(int(.25*SR))/SR;kick=np.sin(2*np.pi*(48*t+90*(1-np.exp(-t*30))/30))*np.exp(-t*14)
hat=np.diff(rng.normal(size=2500),prepend=0)*np.exp(-np.arange(2500)/350)
clap=rng.normal(size=6000)*np.exp(-np.arange(6000)/1100)
m=CF['seed'];TR=m%5-2;PR=[[[57,60,64],[53,57,60],[48,52,55],[55,59,62]],[[48,52,55],[57,60,64],[53,57,60],[55,59,62]],[[53,57,60],[55,59,62],[57,60,64],[48,52,55]]][m%3]
CH=[[n+TR for n in c] for c in PR];bt=60/[150,140,158,146][m%4]
def vid(s):return s+PRE if s<SL else T1+(s-SL)/R
for q in range(3):add(q*.43,mar(72+q*4,.4),.5)
add(PRE,mar(84,.7),.6)
b=0
while b*bt<SL-.05:
    v=PRE+b*bt;ch=CH[(b//4)%4];add(v,kick,.5)
    if b%2:add(v,clap,.07)
    add(v+bt/2,hat,.05)
    for q in(0,.5):
        if b%4!=3 or q==0:
            tt=np.arange(int(.17*SR))/SR;f=440*2**((ch[0]-12-69)/12);bs=np.tanh(2.2*np.sin(2*np.pi*f*tt))*np.exp(-tt*7)*np.minimum(1,(.17-tt)*200);add(v+q*bt,bs,.2)
    b+=1
last=[-1]*4
for e in ev:
    s=e[0];v=vid(s)
    if e[1] in'WB':
        i=e[2];imp=e[4]
        if s-last[i]<.05 or imp<120:continue
        last[i]=s;ch=CH[int(s/bt/4)%4];k=int(e[3]) if e[1]=='W' else 2
        sc=ch+[x+12 for x in ch]+[x+24 for x in ch];add(v,mar(sc[min(8,k+i)]+12),.05+.17*min(1,imp/700),(i-1.5)/2)
    elif e[1]=='O' and v<T1:add(v,sweep(620,110,.5),.45);add(v,clap,.2)
    elif e[1]=='U':add(v,sweep(400,1100+150*e[3],.14),.22)
    elif e[1]=='D':add(v,sweep(700,180,.28),.2)
add(T1,sweep(120,900,T2-T1),.3)
for q,m in enumerate([60,64,67,72]):add(T2+q*.09,mar(m+12,1),.45)
for m in(60,64,67,72,76,48):add(T2+.38,mar(m+(12 if m>50 else 0),1.6),.32)
add(T2,kick,.8);add(T2,clap,.25);add(T2+1.1,mar(88),.3)
o=np.tanh(o*1.25)*.85
import wave;w=wave.open('a.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o[:round(TOT*SR)]*32767).astype('<i2').tobytes())
