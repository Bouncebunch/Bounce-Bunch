import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
S=[ # scene, spoken, gap after, caption if different
("hook","This striker's miles behind the defence.",.12),
("hook","And that flag is staying down.",.15),
("hook","So why isn't he offside?",.28),
("half","There are three checks. One: is he in the opponents' half?",.12),
("half","In his own half, he can't be offside.",.28),
("line","Two: is he nearer the goal than the ball,",.05),
("line","and nearer than the second-last opponent?",.15),
("line","The keeper's usually the last one, so look for the next defender.",.2),
("line","Level with him? That's onside.",.28),
("time","Three: when was the ball played?",.12),
("time","The picture freezes at the pass, not when it arrives.",.15),
("time","So he can start level, sprint clear, and he's fine.",.28),
("body","And which bits count? Head, body and feet.",.15),
("body","Not hands or arms. So a pointing finger's fine. A big toe isn't.",.28),
("inv","Just standing offside isn't an offence, either.",.15),
("inv","He has to get involved, like blocking the keeper's view.",.28),
("ans","So, our striker? He was way past the defence.",.12),
("ans","But the ball came straight from a throw-in.",.15),
("ans","Throw-ins, goal kicks and corners: no offside.",.28),
("end","Be honest. Would you have put the flag up?",.6)]
sr=24000;t=.15;out=[np.zeros(int(.15*sr))];tl=[]
for sc,tx,gap,*alt in S:
    cap=(alt+[None])[0] or tx;pass
    a,_=k.create(tx,voice='bm_george',speed=1.165,lang='en-gb')
    nz=np.where(abs(a)>.012)[0];a=a[max(0,nz[0]-400):nz[-1]+1500]
    d=len(a)/sr;tl.append(dict(sc=sc,t=round(t,3),d=round(d,3),x=cap));out+=[a,np.zeros(int(gap*sr))];t+=d+int(gap*sr)/sr
x=np.concatenate(out);sf.write('vo.wav',x,sr);json.dump(tl,open('tl.json','w'))
for i in tl:print(i)
print(t)
