import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
S=[
("hook","This ball looked like it was going miles wide.",.12),("hook","Then it bent back, and went in. How?",.35),
("strike","Hit a ball dead centre, and it flies straight.",.2),("strike","But strike it off to one side, and it spins.",.35),
("magnus","A spinning ball drags the air around with it.",.15),
("magnus","On this side, the surface moves with the air rushing past.",.12),
("magnus","On this side, it fights against it.",.15),
("magnus","That throws the air behind the ball off to the right,",.05),
("magnus","so the ball gets pushed left.",.15),("magnus","It's called the Magnus effect.",.35),
("carlos","Now watch the master. 1997, France against Brazil.",.12),
("carlos","Roberto Carlos, thirty-five metres out.",.15),
("carlos","He hits it hard, with the outside of his left foot.",.12),
("carlos","It flies past the wall, heading well wide.",.1),
("carlos","The keeper barely moves.",.2),
("carlos","Then it swings back, and goes in off the post!",.5),
("spiral","Why so late? The air slows the ball down, but the spin hardly fades.",.12),
("spiral","So the further it flies, the tighter it curves.",.15),
("spiral","French physicists found the path is actually a spiral.",.3),
("end","So it wasn't a fluke. It was physics, and one outrageous left foot.",.6)]
sr=24000;t=.15;out=[np.zeros(int(.15*sr))];tl=[]
for sc,tx,gap in S:
    a,_=k.create(tx,voice='bm_george',speed=1.165,lang='en-gb')
    nz=np.where(abs(a)>.012)[0];a=a[max(0,nz[0]-400):nz[-1]+1500]
    d=len(a)/sr;tl.append(dict(sc=sc,t=round(t,3),d=round(d,3),x=tx));out+=[a,np.zeros(int(gap*sr))];t+=d+int(gap*sr)/sr
x=np.concatenate(out);sf.write('vo.wav',x,sr);json.dump(tl,open('tl.json','w'))
for i in tl:print(i)
print(t)
