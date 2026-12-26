import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
S=[ # scene, spoken, gap after, caption if different
("hook","This is not a goal.",.15),
("hook","It missed by less than twelve millimetres.",.12,"It missed by less than 12 millimetres."),
("hook","So how could anyone tell?",.28),
("rule","Here's the rule. The whole ball must cross the whole line.",.15),
("rule","So this is no goal.",.3),
("rule","Nor is this. The ball's touching grass behind the line,",.05),
("rule","but its round edge is still hanging over it.",.3),
("wc","At the 2010 World Cup, England's Frank Lampard hit the bar.",.12),
("wc","It bounced down over the line, then out. No goal was given.",.2),
("wc","Two years later, the rules let technology in.",.28),
("tech","Now, high-speed cameras watch the line.",.15),
("tech","One camera only knows which direction the ball is in.",.15),
("tech","Add a second, and the two lines cross. That's where it is.",.2),
("tech","More cameras help when players get in the way.",.25),
("watch","All the way over? The referee's watch buzzes within one second.",.3),
("city","Back to that ball. Man City against Liverpool, 2019.",.12),
("city","It's heading in, until John Stones hooks it clear.",.2),
("city","It was eleven point seven millimetres from being a goal.",.15,"It was 11.7 millimetres from being a goal."),
("city","City won two one, and later the title, by a single point.",.3,"City won 2-1, and later the title, by a single point."),
("end","So which do you trust? The cameras, or your own eyes?",.6)]
sr=24000;t=.15;out=[np.zeros(int(.15*sr))];tl=[]
for sc,tx,gap,*alt in S:
    cap=(alt+[None])[0] or tx;tx=tx.replace('2010','twenty ten').replace('2019','twenty nineteen')
    a,_=k.create(tx,voice='bm_george',speed=1.225,lang='en-gb')
    nz=np.where(abs(a)>.012)[0];a=a[max(0,nz[0]-400):nz[-1]+1500]
    d=len(a)/sr;tl.append(dict(sc=sc,t=round(t,3),d=round(d,3),x=cap));out+=[a,np.zeros(int(gap*sr))];t+=d+int(gap*sr)/sr
x=np.concatenate(out);sf.write('vo.wav',x,sr);json.dump(tl,open('tl.json','w'))
for i in tl:print(i)
print(t)
