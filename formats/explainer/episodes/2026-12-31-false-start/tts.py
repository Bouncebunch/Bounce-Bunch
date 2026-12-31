import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
S=[ # scene, spoken, gap after, caption if different
("hook","This sprinter waited for the bang.",.12),
("hook","He only moved after it. And he's still out!",.15),
("hook","So what did he do wrong?",.28),
("rule","He was too quick. In sprinting, there's actually a limit.",.15),
("rule","Move within a tenth of a second of the bang, and it's a false start.",.28),
("body","Why? Because reacting takes time.",.12),
("body","The sound has to reach your ear. Your brain has to notice.",.1),
("body","Then your legs have to push.",.15),
("body","Do all that in under a tenth, and the rule treats it as a guess.",.28),
("block","Nobody judges it by eye. Sensors in the blocks feel the push.",.28),
("lanes","Even the bang has to be fair. Sound takes time to travel,",.05),
("lanes","so with one starter by lane one, lane eight heard it late.",.18),
("lanes","Now, there's a speaker behind every runner.",.28),
("final","World Championships, 2022. The hurdles final.",.12),
("final","Devon Allen reacts in nought point oh nine nine seconds.",.15,"Devon Allen reacts in 0.099 seconds."),
("final","He's out, by one thousandth of a second.",.3),
("twist","But some scientists think people can react even faster than that.",.15),
("twist","So maybe he didn't guess. Maybe he was just that good.",.28),
("end","Would you have let him run?",.6)]
sr=24000;t=.15;out=[np.zeros(int(.15*sr))];tl=[]
for sc,tx,gap,*alt in S:
    cap=(alt+[None])[0] or tx;tx=tx.replace('2022','twenty twenty-two')
    a,_=k.create(tx,voice='bm_george',speed=1.165,lang='en-gb')
    nz=np.where(abs(a)>.012)[0];a=a[max(0,nz[0]-400):nz[-1]+1500]
    d=len(a)/sr;tl.append(dict(sc=sc,t=round(t,3),d=round(d,3),x=cap));out+=[a,np.zeros(int(gap*sr))];t+=d+int(gap*sr)/sr
x=np.concatenate(out);sf.write('vo.wav',x,sr);json.dump(tl,open('tl.json','w'))
for i in tl:print(i)
print(t)
