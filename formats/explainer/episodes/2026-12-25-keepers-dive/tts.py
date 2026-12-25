import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
S=[ # scene, spoken, gap after, caption if different
("hook","On a penalty, a goalkeeper's best move might be to do nothing.",.12),
("hook","So why do they nearly always dive?",.28),
("time","A hard penalty reaches the goal in under half a second.",.15),
("time","That's barely any time to see it, react, and get across.",.15),
("time","So keepers can't wait. They pick a side, and go.",.28),
("study","But researchers studied two hundred and eighty-six penalties.",.12,"But researchers studied 286 penalties."),
("study","Keepers dived on almost ninety-four percent of them.",.15,"Keepers dived on almost 94% of them."),
("study","Yet nearly three in ten shots went straight down the middle.",.28),
("save","The dives stopped about one shot in seven.",.15),
("save","Staying put stopped one in three.",.15),
("save","Small sample, but a big clue.",.28),
("feel","So why jump? Because standing still and losing feels worse.",.15),
("feel","Dive and miss, and at least you tried.",.15),
("feel","Scientists call it action bias.",.28),
("pan","Now watch the 1976 European Championship final.",.12,None),
("pan","Score this penalty, and Czechoslovakia win.",.15),
("pan","Antonin Panenka runs up, and the keeper dives.",.15),
("pan","And he gently chips it, straight down the middle.",.35),
("end","But if keepers always stayed, everyone would aim for the corners.",.15),
("end","So what would you do? Dive, or stay?",.6)]
sr=24000;t=.15;out=[np.zeros(int(.15*sr))];tl=[]
for sc,tx,gap,*alt in S:
    cap=(alt+[None])[0] or tx;tx=tx.replace('1976','nineteen seventy-six')
    a,_=k.create(tx,voice='bm_george',speed=1.205,lang='en-gb')
    nz=np.where(abs(a)>.012)[0];a=a[max(0,nz[0]-400):nz[-1]+1500]
    d=len(a)/sr;tl.append(dict(sc=sc,t=round(t,3),d=round(d,3),x=cap));out+=[a,np.zeros(int(gap*sr))];t+=d+int(gap*sr)/sr
x=np.concatenate(out);sf.write('vo.wav',x,sr);json.dump(tl,open('tl.json','w'))
for i in tl:print(i)
print(t)
