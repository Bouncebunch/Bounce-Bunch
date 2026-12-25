import cairocffi as C, numpy as np, math, subprocess, sys, random
W,H=1080,1920;FPS=30;CX,CY=530,860;
import json,os
CF=json.load(open(sys.argv[1]));O=CF['out'];ELIM=CF.get('mode')=='last';K=1 if ELIM else CF.get('rings',4);RB={1:58,4:30,5:27,6:23}[K];RR=[430] if ELIM else [120+340*k/(K-1) for k in range(K)]
SIM=['./sim',str(K),str(RB),str(CF.get('gap',1.9 if ELIM else 2.3)*RB),str(CF.get('gravity',620)),str(CF.get('spin',1))]
if not os.path.exists('sim') or os.path.getmtime('sim')<os.path.getmtime('sim.c'):subprocess.run('gcc -O3 -march=native -ffast-math sim.c -o sim -lm',shell=True,check=True)
if 'seed' not in CF:
    CF['seed']=int(subprocess.run(SIM+['find',str(CF.get('start',1)),str(CF['winner'])],capture_output=True,text=True,check=True).stdout.split()[0]);json.dump(CF,open(sys.argv[1],'w'),indent=1,ensure_ascii=False)
WIN,END,LAST,NEAR=[float(x) for x in subprocess.run(SIM+['dump',str(CF['seed'])],capture_output=True,text=True,check=True).stdout.split()];WIN=int(WIN)
L=open('traj.txt').read().split('\n');h=list(map(float,L[0].split()))
rg=[h[1+3*k:4+3*k] for k in range(K)]
P=np.array([list(map(float,l.split())) for l in L[1:] if l.strip()]).reshape(-1,4,2)
ev=[l.split() for l in open('ev.txt')];ev=[(float(e[0]),e[1],int(e[2]),*map(float,e[3:])) for e in ev]
mix=lambda a,b,u:tuple(x*(1-u)+y*u for x,y in zip(a,b))
hx=lambda q:tuple(int(q[i:i+2],16)/255 for i in(1,3,5))
NAMES=[q['name'] for q in CF['racers']];COL=[hx(q['color']) for q in CF['racers']];HAT=[q.get('hat') for q in CF['racers']]
ACC=[hx(q.get('accent',q['color'])) for q in CF['racers']]
lum=lambda q:.3*q[0]+.59*q[1]+.11*q[2]
CC=[mix(q,(1,1,1),max(0,min(.55,(.5-lum(q))*1.6))) for q in COL]
BG=[mix(q,(1,1,1),.62) for q in ACC];INTRO=hx(CF.get('intro_bg','#D4C2FF'));INK=(.1,.07,.2)
PRE=1.3;SL=END-.195;R=.3;T1=PRE+SL;T2=T1+(END-SL)/R;TOT=T2+2.5
def sim(v):
    if v<T1:return v-PRE
    return min(END,SL+(v-T1)*R)
# automatic commentary, straight from what happened in the race
rr=random.Random(CF['seed']);pre=[0]*4;cand=[]
for e in ev:
    n=NAMES[e[2]]
    if e[1] in 'UD':
        a,b=pre[e[2]],int(e[3]);pre[e[2]]=b
        if b==K:continue
        if e[1]=='D' and b==0 and e[0]>3:cand.append((e[0],n+rr.choice([': BACK TO THE START',' FALLS ALL THE WAY IN',' STARTS AGAIN']),e[2],2))
        elif e[1]=='D' and a>=3:cand.append((e[0],n+rr.choice([' SLIPS!',' FALLS BACK!',' LOSES IT!']),e[2],2))
        elif e[1]=='U' and b==K-1:cand.append((e[0],n+' IS NEARLY OUT!',e[2],3))
    if e[1]=='L' and e[3]<K-1:cand.append((e[0]+.001,n+rr.choice([' TAKES THE LEAD',' SNEAKS AHEAD',' IN FRONT!']),e[2],2.5))
CAP=[]
for x in cand:
    if x[0]>END-.5:continue
    if CAP and x[0]-CAP[-1][0]<1.0:
        if x[3]>CAP[-1][3] and x[0]-CAP[-1][0]>.35:CAP.append(x)
        continue
    if CAP and x[1]==CAP[-1][1] and x[0]-CAP[-1][0]<3:continue
    CAP.append(x)
if CF.get('plural'):
    def pl(q):
        for x,y in((' TAKES ',' TAKE '),(' SNEAKS ',' SNEAK '),(' IS ',' ARE '),(' STARTS ',' START '),(' FALLS ',' FALL '),(' SLIPS!',' SLIP!'),(' LOSES ',' LOSE ')):q=q.replace(x,y)
        return q
    CAP=[(q[0],pl(q[1]),*q[2:]) for q in CAP]
CAPEND=[min(a[0]+1.9,b) for a,b in zip(CAP,[q[0] for q in CAP[1:]]+[99])]
OUT={e[2]:(e[0],int(e[3])) for e in ev if e[1]=='O'};OW=CF.get('out_word','IS OUT!')
if ELIM:
    CAP=[(e[0],NAMES[e[2]]+' '+OW,e[2],3) for e in ev if e[1]=='O'][:-1];CAPEND=[a[0]+1.9 for a in CAP]
    if len(CAP)>1:CAPEND[0]=min(CAPEND[0],CAP[1][0])
leads=[(e[0],e[2]) for e in ev if e[1]==('O' if ELIM else 'L')]
layer=[[(-9,0)]+[(e[0],int(e[3])) for e in ev if e[1] in'UD' and e[2]==i] for i in range(4)]
hits=[[] for _ in range(4)];rh=[[] for _ in range(K)]
for e in ev:
    if e[1]=='W':hits[e[2]].append((e[0],e[4],e[5]) if False else (e[0],e[5],e[6]));rh[int(e[3])].append((e[0],e[2],e[4]))
    if e[1]=='B':hits[e[2]].append((e[0],e[5],e[6]));hits[int(e[3])].append((e[0],e[5],e[6]))
import bisect
ht=[[q[0] for q in x] for x in hits];rt=[[q[0] for q in x] for x in rh]
def lay(i,t):
    v=0
    for a,b in layer[i]:
        if a<=t:v=b
    return v
def pos(t):
    if t<=0:return P[0].copy()
    f=t*240;i=min(int(f),len(P)-2);u=min(1,f-i);return P[i]*(1-u)+P[i+1]*u
def text(c,s,x,y,sz,fill=INK,stroke=None,sw=0,al=1,scale=1,mx=900):
    c.save();c.translate(x,y);c.scale(scale,scale);c.select_font_face('Archivo Black');c.set_font_size(sz)
    e=c.text_extents(s)
    if e[2]>mx:c.set_font_size(sz*mx/e[2]);e=c.text_extents(s)
    c.move_to(-e[2]/2-e[0],sz*.36);c.text_path(s)
    if stroke:c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(*stroke,al);c.set_line_width(sw);c.stroke_preserve()
    c.set_source_rgba(*fill,al);c.fill();c.restore()
def ball(c,i,x,y,r,look=(0,0),sq=0,n=(1,0),mood='o',blink=False):
    a=math.atan2(n[1],n[0]);c.save();c.translate(x,y);c.rotate(a);c.scale(1-sq,1+sq*.7);c.rotate(-a)
    c.arc(0,0,r,0,7);c.set_source_rgb(*COL[i]);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(r*.17);c.stroke()
    for s in(-1,1):
        ex=s*r*.34+look[0]*r*.12;ey=-r*.18+look[1]*r*.1
        c.save();c.translate(ex,ey);c.scale(1,.12 if blink else 1.2);c.arc(0,0,r*.27,0,7);c.restore();c.set_source_rgb(*((INK) if blink else (1,1,1)));c.fill()
        if not blink:c.arc(ex+look[0]*r*.12,ey+look[1]*r*.14,r*.14,0,7);c.set_source_rgb(*INK);c.fill()
    c.set_source_rgb(*INK);c.set_line_width(r*.11);c.set_line_cap(C.LINE_CAP_ROUND);m=(look[0]*r*.1,r*.36+look[1]*r*.08)
    if mood=='o':c.arc(*m,r*.13,0,7);c.fill()
    elif mood=='sad':c.arc(m[0],m[1]+r*.22,r*.22,math.pi*1.15,math.pi*1.85);c.stroke()
    elif mood=='win':c.arc(m[0],m[1]-r*.05,r*.33,0,math.pi);c.close_path();c.fill()
    else:c.arc(m[0],m[1]-r*.14,r*.22,.15*math.pi,.85*math.pi);c.stroke()
    h=HAT[i]
    c.set_line_width(r*.12);c.set_line_join(C.LINE_JOIN_ROUND)
    def fs(q):c.set_source_rgb(*q);c.fill_preserve();c.set_source_rgb(*INK);c.stroke()
    if h=='santa':
        c.move_to(-r*.72,-r*.7);c.curve_to(-r*.5,-r*1.7,r*.5,-r*1.9,r*1.05,-r*1.0);c.line_to(r*.72,-r*.7);c.close_path();fs((.88,.12,.16))
        c.arc(r*1.08,-r*.95,r*.2,0,7);fs((1,1,1));c.rectangle(-r*.82,-r*.86,r*1.64,r*.27);fs((1,1,1))
    elif h=='party':
        c.move_to(-r*.5,-r*.78);c.line_to(0,-r*1.75);c.line_to(r*.5,-r*.78);c.close_path();fs((1,.45,.75));c.arc(0,-r*1.75,r*.16,0,7);fs((1,.9,.3))
    elif h=='crown':
        c.move_to(-r*.68,-r*.68)
        for px,py in((-.8,-1.4),(-.36,-1.05),(0,-1.55),(.36,-1.05),(.8,-1.4),(.68,-.68)):c.line_to(px*r,py*r)
        c.close_path();fs((1,.84,.2))
    elif h=='ears':
        for g in(-1,1):c.move_to(g*r*.45,-r*.85);c.curve_to(g*r*.9,-r*1.25,g*r*1.45,-r*.7,g*r*1.2,-r*.05);c.curve_to(g*r*1.0,-r*.1,g*r*.95,-r*.45,g*r*.45,-r*.85);fs(tuple(.65*q for q in COL[i]))
    elif h=='bobble':
        c.arc(0,-r*.62,r*.8,math.pi,2*math.pi);c.close_path();fs(ACC[i]);c.arc(0,-r*1.5,r*.24,0,7);fs((1,1,1))
        c.rectangle(-r*.88,-r*.84,r*1.76,r*.27);fs((1,1,1))
    elif h=='wrap':
        lt=mix(COL[i],(1,1,1),.55);c.move_to(-r*.2,-r*.9)
        for px,py in((-.85,-1.55),(-.5,-1.5),(-.28,-1.8),(0,-1.55),(.28,-1.8),(.5,-1.5),(.85,-1.55),(.2,-.9)):c.line_to(px*r,py*r)
        c.close_path();fs(lt);c.save();c.translate(0,-r*.92);c.scale(1,.55);c.arc(0,0,r*.34,0,7);c.restore();fs(COL[i])
    elif h=='leaf':
        for g in(-1,1):c.move_to(0,-r*.88);c.curve_to(g*r*.2,-r*1.5,g*r*.8,-r*1.5,g*r*.85,-r*1.3);c.curve_to(g*r*.7,-r*.95,g*r*.3,-r*.85,0,-r*.88);fs((.35,.8,.35))
    c.restore()
rx=[118+275*i for i in range(4)];slot=[0.,1.,2.,3.];bgc=[INTRO];rnk=[0,1,2,3]
random.seed(CF['seed']);conf=[(random.uniform(-1,1),random.uniform(.5,1.6),random.uniform(0,6),random.choice(COL+[(1,1,1)]),random.uniform(14,30)) for _ in range(110)]
back=lambda u:1+2.7*(u-1)**3+1.7*(u-1)**2
def step(t,out):
    tgt=INTRO
    for a,b in leads:
        if a<=t:tgt=BG[b]
    if out>=0:tgt=BG[WIN]
    bgc[0]=mix(bgc[0],tgt,.16)
    ls=[lay(i,t) for i in range(4)]
    if ELIM:rnk.sort(key=lambda i:-(9 if i not in OUT or OUT[i][0]>t else OUT[i][1]))
    else:rnk.sort(key=lambda i:-ls[i])
    for q,i in enumerate(rnk):slot[i]+=(q-slot[i])*.22
def frame(v,sf,c):
    t=sim(v);out=v-T2;t0=max(t,0)
    bg=bgc[0];c.set_source_rgb(*bg);c.paint()
    c.set_source_rgba(1,1,1,.17)
    for k in range(12):
        a=k*math.pi/6+v*.12;c.move_to(CX,CY);c.line_to(CX+1700*math.cos(a),CY+1700*math.sin(a));c.line_to(CX+1700*math.cos(a+.26),CY+1700*math.sin(a+.26));c.close_path()
    c.fill()
    shr=1
    p=pos(t);shake=0
    # rings
    for k in range(K):
        a0,w,hw=rg[k];a=a0+w*(t if out<0 else END+out);r=RR[k]
        if out>0:
            u=out-.04*(K-k)
            if u>0:r*=1+u*u*14
            if r>1500:continue
        j=bisect.bisect_right(rt[k],t0)-1;fl=0;cc=INK
        if j>=0 and t>0:
            dt=t0-rt[k][j];fl=math.exp(-dt*9)*min(1,rh[k][j][2]/350);cc=COL[rh[k][j][1]]
        c.set_line_cap(C.LINE_CAP_ROUND);c.arc(CX,CY,r,a+hw,a-hw+2*math.pi);c.set_source_rgb(*INK);c.set_line_width(13+7*fl);c.stroke_preserve();c.set_source_rgba(*cc,fl);c.set_line_width(8+3*fl);c.stroke()
    # trails
    if t>0 and out<0:
        for q in range(9,0,-1):
            pp=pos(max(0,t-q*.022))
            for i in range(4):c.arc(CX+pp[i][0],CY+pp[i][1],RB*(1-q*.075),0,7);c.set_source_rgba(*COL[i],.2);c.fill()
    if out>0:
        for a,b,d,cl,z in conf:
            x=CX+a*620*(1-math.exp(-out*3));y=CY-b*900*(1-math.exp(-out*2.4))+430*out*out
            c.save();c.translate(x,y);c.rotate(d+out*5*a);c.scale(1,math.cos(out*8+d));c.rectangle(-z/2,-z/3,z,z*.66);c.restore();c.set_source_rgb(*cl);c.fill()
    vel=(pos(t0+.01)-pos(max(0,t0-.02)))/.03;ls=[lay(i,t) for i in range(4)]
    for i in sorted(range(4),key=lambda i:i==WIN):
        x,y=CX+p[i][0],CY+p[i][1];sp=max(1,math.hypot(*vel[i]));look=tuple(vel[i]/max(sp,250));sq=0;n=(1,0);r=RB;mood='o' if sp>520 else 'smile'
        if t<0:
            u=max(0,min(1,(v-.5)/.75));u=1-u*u*(3-2*u);sx=1 if p[i][0]>0 else -1;sy=1 if p[i][1]>0 else -1
            x=x*(1-u)+(CX+sx*205)*u;y=y*(1-u)+(CY+sy*205)*u-abs(math.sin(v*9+i*1.3))*34*u;r=RB+(165-RB)*u;look=(math.sin(v*3+i),-.4);mood='win' if i%2 else 'smile'
        else:
            j=bisect.bisect_right(ht[i],t)-1
            if j>=0:
                dt=t-ht[i][j];n=hits[i][j][1:];sq=.32*math.exp(-dt*13)*math.cos(dt*38)
        fall=[e[0] for e in ev if e[1]=='D' and e[2]==i and 0<t-e[0]<.9]
        if fall or (ELIM and i in OUT and OUT[i][0]<=t):mood='sad'
        if out>=0:
            if i==WIN:
                u=min(1,out/.55);b=back(u);x=x*(1-b)+CX*b;y=y*(1-b)+(CY+10)*b;r=RB+(190-RB)*b;mood='win';look=(0,-.2);sq=.05*math.sin(out*9)*(u>=1);n=(0,1)
            else:mood='sad';y+=1500*out*out-300*out;look=(0,-1)
        if y<2100:ball(c,i,x,y,r,look,sq,n,mood,blink=v>PRE and (v*1.0+i*.77)%2.3<.1)
    # text
    if v<PRE:
        text(c,CF['hook'],W/2,190,112,scale=1.12-.12*min(1,v*6))
        text(c,CF.get('sub','FIRST ONE OUT WINS'),W/2,295,50)
    elif out<0:
        text(c,CF['question'],W/2,175,58)
        for (a,s,ci,_),b in zip(CAP,CAPEND):
            if a<=t<b:
                u=min(1,(t-a)/.16);text(c,s,W/2,290,84,CC[ci],INK,20,scale=.6+.4*back(u))
    else:
        u=min(1,out/.3);text(c,NAMES[WIN]+' '+CF.get('win_word','WINS!' if ELIM else 'ESCAPES!'),W/2,215,120,CC[WIN],INK,26,scale=max(.01,.5+.5*back(u)))
        if out>.4 and (ELIM or LAST or NEAR):text(c,CF.get('win_sub','last one standing') if ELIM else 'from dead last' if LAST else 'just in time',W/2,350,64)
        if out>.7:
            u=min(1,(out-.7)/.2);text(c,CF.get('cta','WHO DID YOU PICK?'),W/2,1190,84,(1,1,1),INK,22,scale=.6+.4*back(u))
    # standings
    for i in range(4):
        x=120+slot[i]*237+0;y=1470;x+=14
        c.save()
        lw=102;c.new_sub_path();rr=34
        for (qx,qy,a) in((x+lw-rr,y-62+rr,-90),(x+lw-rr,y+76-rr,0),(x-lw+rr,y+76-rr,90),(x-lw+rr,y-62+rr,180)):c.arc(qx,qy,rr,math.radians(a),math.radians(a+90))
        c.close_path();c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(7);c.stroke();c.restore()
        ball(c,i,x,y-14,31,(0,0),mood='win' if out>0 and i==WIN else 'smile')
        if v<PRE:text(c,NAMES[i],x,y+46,32,mx=176)
        elif ELIM:
            g=i in OUT and OUT[i][0]<=t;text(c,'OUT' if g else 'IN',x,y+46,32,(.75,.72,.8) if g else ACC[i])
        else:
            for q in range(K):
                c.arc(x-14*(K-1)+q*28,y+46,10,0,7);c.set_source_rgb(*(ACC[i] if q<ls[i] or(out>0 and i==WIN) else (.86,.84,.9)));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(3);c.stroke()
    if TOT-v<.25:
        u=1-(TOT-v)/.25;c.arc(CX,CY,1500*u,0,7);c.set_source_rgb(*INTRO);c.fill()
if __name__=='__main__':
    sf=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(sf);N=round(TOT*FPS)
    st=[int(float(a)*FPS) for a in sys.argv[2:]]
    if not st:pr=subprocess.Popen((f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -i a.wav -map 0:v -map 1:a -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart '+O+'.part.mp4').split(),stdin=subprocess.PIPE)
    for f in range(N):
        v=f/FPS;step(sim(v),v-T2)
        if st and f not in st:continue
        frame(v,sf,c);sf.flush()
        if st:sf.write_to_png(f's{f:04d}.png')
        else:pr.stdin.write(sf.get_data())
    if not st:pr.stdin.close();code=pr.wait();code or os.replace(O+'.part.mp4',O);sys.exit(code)
