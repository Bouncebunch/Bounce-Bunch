import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
S=[ # scene, spoken, gap after, caption if different
("hook","This jumper is going over the bar.",.12),
("hook","But the middle of his weight can go UNDER it!",.15),
("hook","Wait, what?",.35),
("bal","Everything has a balance point, called the centre of mass.",.15),
("bal","Stand up straight, and yours is near your belly button.",.15),
("bal","But bend like a banana, and it moves outside you. Into thin air!",.3),
("flop","So high jumpers go over backwards, curling round the bar.",.15),
("flop","Head first. Then back. Then legs.",.15),
("flop","Only one bit is up high at a time, so the balance point can sneak underneath.",.3),
("lift","And that's brilliant, because it's the balance point your legs have to lift.",.12),
("lift","Same jump, higher bar!",.3),
("hist","It wasn't always like this. Jumpers used to roll over, face down.",.12),
("hist","Then hard landing pits became deep, soft foam.",.15),
("hist","So in 1968, Dick Fosbury went over backwards at the Olympics, and won gold!",.15),
("hist","By the next Games, 28 of the 40 jumpers were copying him.",.15),
("hist","It's called the Fosbury flop.",.3),
("end","So, with a big soft mat waiting, would YOU dare go over backwards?",.6)]
sr=24000;t=.15;out=[np.zeros(int(.15*sr))];tl=[]
for sc,tx,gap,*alt in S:
    cap=(alt+[None])[0] or tx;tx=tx.replace('1968','nineteen sixty-eight').replace('28','twenty-eight').replace('40','forty').replace('UNDER','under').replace('YOU','you')
    a,_=k.create(tx,voice='bm_george',speed=1.165,lang='en-gb')
    nz=np.where(abs(a)>.012)[0];a=a[max(0,nz[0]-400):nz[-1]+1500]
    d=len(a)/sr;tl.append(dict(sc=sc,t=round(t,3),d=round(d,3),x=cap));out+=[a,np.zeros(int(gap*sr))];t+=d+int(gap*sr)/sr
x=np.concatenate(out);sf.write('vo.wav',x,sr);json.dump(tl,open('tl.json','w'))
for i in tl:print(i)
print(t)
