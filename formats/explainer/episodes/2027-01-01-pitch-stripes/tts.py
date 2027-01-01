import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
S=[ # scene, spoken, gap after, caption if different
("hook","These stripes aren't real.",.15),
("hook","It's all the same grass, and it's all the same green.",.15),
("hook","So why can you see them?",.3),
("lean","The secret is which way the grass is leaning.",.15),
("lean","A mower crosses the pitch, and its roller pushes the grass over.",.15),
("lean","Then it turns round, and pushes the next strip the other way.",.3),
("light","Now add sunshine.",.12),
("light","Grass leaning away from you shows off its long, flat side. More light bounces back, so it looks bright.",.18),
("light","Grass leaning towards you shows much less, so it looks dark.",.3),
("flip","And here's the strange bit.",.1),
("flip","Walk round to the other side, and the stripes swap!",.9),
("flip","So two fans facing each other see opposite stripes.",.3),
("art","Groundskeepers got so good at this, one club had its badge cut into the pitch.",.18),
("art","Then, in 2017, the Premier League said: no more patterns.",.12),
("art","Just straight lines.",.3),
("rug","You can try it at home. Stroke a fluffy rug one way, then the other. Same trick!",.3),
("end","So, should the fancy patterns come back? Or keep it simple?",.6)]
sr=24000;t=.15;out=[np.zeros(int(.15*sr))];tl=[]
for sc,tx,gap,*alt in S:
    cap=(alt+[None])[0] or tx;tx=tx.replace('2017','twenty seventeen')
    a,_=k.create(tx,voice='bm_george',speed=1.165,lang='en-gb')
    nz=np.where(abs(a)>.012)[0];a=a[max(0,nz[0]-400):nz[-1]+1500]
    d=len(a)/sr;tl.append(dict(sc=sc,t=round(t,3),d=round(d,3),x=cap));out+=[a,np.zeros(int(gap*sr))];t+=d+int(gap*sr)/sr
x=np.concatenate(out);sf.write('vo.wav',x,sr);json.dump(tl,open('tl.json','w'))
for i in tl:print(i)
print(t)
