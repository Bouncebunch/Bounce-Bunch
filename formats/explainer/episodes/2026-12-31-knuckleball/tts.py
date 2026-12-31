import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
S=[ # scene, spoken, gap after, caption if different
("hook","This shot swerves left. Then right. Then left again!",.12),
("hook","And the striker didn't bend it.",.12),
("hook","So what's pushing the ball?",.28),
("spin","It's called a knuckleball, and the secret is no spin.",.15),
("spin","In one test, a kicking machine hit shots that turned less than a tenth of the way round.",.28),
("air","Now the air takes over. It hugs the ball, then peels away behind it.",.15),
("air","But it peels off unevenly, and the sides keep swapping.",.12),
("air","Every swap gives the ball a shove. Left, right, left.",.28),
("speed","The speed matters, too.",.1),
("speed","A traditional ball wobbles most at about thirty miles an hour.",.15,"A traditional ball wobbles most at about 30 miles an hour."),
("speed","World Cup shots are more like fifty to fifty-five.",.28,"World Cup shots are more like 50 to 55."),
("jab","Then came the 2010 World Cup ball, the Jabulani.",.15),
("jab","It was smoother, and that moved the wobble up to about fifty.",.15,"It was smoother, and that moved the wobble up to about 50."),
("jab","Right where players were shooting!",.15),
("jab","Strikers loved it. Goalkeepers hated it.",.28),
("fix","So the 2014 ball had deeper seams and tiny bumps, to calm it down.",.28),
("end","Would you bring the wobbly one back, or save the keepers?",.6)]
sr=24000;t=.15;out=[np.zeros(int(.15*sr))];tl=[]
for sc,tx,gap,*alt in S:
    cap=(alt+[None])[0] or tx;tx=tx.replace('2010','twenty ten').replace('2014','twenty fourteen')
    a,_=k.create(tx,voice='bm_george',speed=1.165,lang='en-gb')
    nz=np.where(abs(a)>.012)[0];a=a[max(0,nz[0]-400):nz[-1]+1500]
    d=len(a)/sr;tl.append(dict(sc=sc,t=round(t,3),d=round(d,3),x=cap));out+=[a,np.zeros(int(gap*sr))];t+=d+int(gap*sr)/sr
x=np.concatenate(out);sf.write('vo.wav',x,sr);json.dump(tl,open('tl.json','w'))
for i in tl:print(i)
print(t)
