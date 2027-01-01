import cairocffi as C,numpy as np,cv2,math,json,os
S=2;W,H=1080,1920
TL=json.load(open('tl.json'));T=[i['t'] for i in TL];E=[i['t']+i['d'] for i in TL]
YEL=(1,.84,.1);WH=(1,1,1);RED=(1,.27,.27);CY=(.25,.85,1);OR=(1,.55,.15);NAVY=(.035,.06,.14)
cl=lambda v,a=0,b=1:max(a,min(b,v))
def ez(t,a,d=.4):
    u=cl((t-a)/d);return u*u*(3-2*u)
def pop(t,a,d=.35):
    u=cl((t-a)/d);return 0 if u<=0 else 1+2.2*(u-1)**3+1.2*(u-1)**2
# ---- text
def text(c,s,x,y,sz,col=WH,a=1,font='Archivo Black',al='c',out=0,sc=1,bg=None):
    if a<=0 or sc<=0:return
    c.save();c.select_font_face(font,0,1 if font==TF else 0);c.set_font_size(sz)
    e=c.text_extents(s);w=e[4];c.translate(x,y);c.scale(sc,sc);ox=-w/2 if al=='c' else (0 if al=='l' else -w)
    if bg:rr(c,ox-sz*.4,-sz*.98,w+sz*.8,sz*1.36,sz*.28);c.set_source_rgba(*bg,a);c.fill()
    c.move_to(ox,0);c.text_path(s)
    if out:c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(out);c.set_source_rgba(.01,.02,.06,a);c.stroke_preserve()
    c.set_source_rgba(*col,a);c.fill();c.restore()
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def arrow(c,x0,y0,x1,y1,w,col,a=1):
    L=math.hypot(x1-x0,y1-y0)
    if L<w or a<=0:return
    c.save();c.translate(x0,y0);c.rotate(math.atan2(y1-y0,x1-x0));h=min(w*2.2,L*.6)
    for q in[(0,-w/2),(L-h,-w/2),(L-h,-w*1.35),(L,0),(L-h,w*1.35),(L-h,w/2),(0,w/2)]:c.line_to(*q)
    c.close_path();c.set_source_rgba(*col,a);c.fill();c.restore()
def line(c,P,w,col,a=1,dash=None,cap=1):
    if len(P)<2:return
    c.save();c.set_line_width(w);c.set_line_join(1);c.set_line_cap(cap)
    if dash:c.set_dash(dash)
    for q in P:c.line_to(*q)
    c.set_source_rgba(*col,a);c.stroke();c.restore()
KEY={'STRIPES',"AREN'T",'REAL.','SAME','GREEN.','WHY','SECRET','LEANING.','ROLLER','OTHER','WAY.','SUNSHINE.','AWAY','BOUNCES','BRIGHT.','TOWARDS','DARK.','STRANGE','SWAP!','OPPOSITE','BADGE','2017,','NO','PATTERNS.','STRAIGHT','FLUFFY','RUG','TRICK!','FANCY','PATTERNS','SIMPLE?'}
CAP=[]
for i in TL:
    ws=i['x'].upper().split();ch=[];cur=[]
    for w in ws:
        if cur and len(' '.join(cur+[w]))>(29 if w[-1] in '.,?!' else 23):ch.append(cur);cur=[]
        cur.append(w)
        if (w[-1] in '.?!' or w[-1]==',') and len(' '.join(cur))>8:ch.append(cur);cur=[]
    if cur:
        if ch and len(' '.join(ch[-1]+cur))<=27:ch[-1]+=cur
        else:ch.append(cur)
    wt=[sum(len(w)+(3 if w[-1] in '.,?!' else 1)+(8 if w=='2017,' else 0) for w in q) for q in ch];tt=i['t'];tot=sum(wt)
    for q,k in zip(ch,wt):CAP.append((tt,tt+i['d']*k/tot,q));tt+=i['d']*k/tot
def caption(c,t,y=1500):
    for k,(a,b,ws) in enumerate(CAP):
        nx=CAP[k+1][0] if k+1<len(CAP) else b+.4
        if a<=t<min(nx,b+.25):
            c.select_font_face('Archivo Black');sz=74;c.set_font_size(sz);sp=20
            w=[c.text_extents(q)[4] for q in ws];tw=sum(w)+sp*(len(w)-1)
            s=min(1,960/tw)*(.88+.12*min(1,pop(t,a-.02,.16)));c.save();c.translate(540,y);c.scale(s,s);x=-tw/2
            for q,v in zip(ws,w):text(c,q,x,0,sz,YEL if q in KEY else WH,al='l',out=18);x+=v+sp
            c.restore();return




# ---- world for this episode: a soft, rounded morning toy world with a real 3D pitch. No outlines.
DK=(.10,.17,.16);LT=(.55,.83,.30);DG=(.13,.50,.25);MG=(.33,.66,.27);PLUM=(.36,.16,.36);PINK=(1,.72,.66);PEACH=(1,.87,.72);LIL=(.72,.66,.93);COB=(.16,.36,.86);ORG=(1,.45,.16);SUN=(1,.84,.28);CRE=(1,.97,.90);HOT=(.95,.22,.42);SK1=(.97,.78,.62);SK2=(.52,.33,.22);SK3=(.80,.57,.40)
mix=lambda a,b,u:tuple(p*(1-u)+q*u for p,q in zip(a,b))
L=lambda a,b,u:a+(b-a)*u
TF='Comic Relief'
def rect(c,x,y,w,h,col,a=1):c.rectangle(x,y,w,h);c.set_source_rgba(*col,a);c.fill()
def disc(c,x,y,r,col,a=1):c.new_path();c.arc(x,y,max(.001,r),0,7);c.set_source_rgba(*col,a);c.fill()
def oval(c,x,y,rx_,ry_,col,a=1):c.save();c.translate(x,y);c.scale(rx_,ry_);disc(c,0,0,1,col,a);c.restore()
def rrect(c,x,y,w,h,r,col,a=1):rr(c,x,y,w,h,r);c.set_source_rgba(*col,a);c.fill()
def poly(c,P,col,a=1):
    c.new_path()
    for q in P:c.line_to(*q)
    c.close_path();c.set_source_rgba(*col,a);c.fill()
def grad(c,cols,y0=0,y1=H,x=0,w=W):
    g=C.LinearGradient(0,y0,0,y1)
    for i,q in enumerate(cols):g.add_color_stop_rgb(i/(len(cols)-1),*q)
    c.rectangle(x,y0,w,y1-y0);c.set_source(g);c.fill()
def tag(c,s,y,o,bg=CRE,col=PLUM,sz=96,x=540,mw=960,rot=0):
    """rounded bubble title"""
    if o<=0:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(o,o);c.select_font_face(TF,0,1);c.set_font_size(sz);w=c.text_extents(s)[4]+110;k=min(1,mw/w);c.scale(k,k)
    rrect(c,-w/2,-sz*.95+12,w,sz*1.5,sz*.7,DK,.28);rrect(c,-w/2,-sz*.95,w,sz*1.5,sz*.7,bg);text(c,s,0,sz*.15,sz,col,font=TF);c.restore()
def sunface(c,x,y,r,t,shades=True):
    for i in range(14):
        c.save();c.translate(x,y);c.rotate(i*math.pi/7+t*.3);rrect(c,-r*.07,-r*(1.55+.06*math.sin(t*5+i)),r*.14,r*.36,r*.07,SUN);c.restore()
    disc(c,x,y,r*1.1,SUN,.35);disc(c,x,y,r,SUN)
    if shades:
        for s in(-1,1):rrect(c,x+s*r*.38-r*.30,y-r*.28,r*.60,r*.38,r*.15,DK);rrect(c,x+s*r*.38-r*.2,y-r*.21,r*.16,r*.08,r*.04,CRE,.8)
        rect(c,x-r*.2,y-r*.22,r*.4,r*.08,DK)
    for s in(-1,1):disc(c,x+s*r*.58,y+r*.25,r*.12,ORG,.5)
    c.new_path();c.arc(x,y+r*.18,r*.34,.3,2.84);c.set_line_width(r*.09);c.set_line_cap(1);c.set_source_rgb(*PLUM);c.stroke()
def bean(c,x,y,h,col,sk=SK1,t=0,arms=(.4,.4),scarf=None,cap=None,hair=(.25,.13,.08),face='smile',walk=None,tache=False,look=0,flip=1,legs=True,side=False):
    """rounded bean-shaped person standing at (x,y); arms: angle from hanging down, pi = straight up"""
    c.save();c.translate(x,y);c.scale(h*flip,h)
    if legs:
        oval(c,0,0,.26,.05,DK,.25)
        for s in(-1,1):
            d=math.sin(walk)*s*.11 if walk is not None else 0;up=max(0,math.cos(walk)*s)*.05 if walk is not None else 0
            line(c,[(s*.08*(0 if side else 1),-.22),(s*.09*(0 if side else 1)+d,-.05-up)],.10,PLUM);rrect(c,s*.09*(0 if side else 1)+d-.06,-.07-up,.15,.07,.035,DK)
        c.translate(0,-.012*abs(math.sin(walk or 0)))
    def arm(s,q):
        X,Y=s*.20*(.3 if side else 1),-.46;e=(X+s*.24*math.sin(q),Y+.24*math.cos(q));line(c,[(X,Y),e],.085,mix(col,DK,.12));disc(c,*e,.055,sk)
    for s,q in((-1,arms[0]),(1,arms[1])) if arms else ():
        if q<1.9 and not side:arm(s,q)
    rrect(c,-.22,-.90,.44,.72,.22,sk);c.save();rr(c,-.22,-.90,.44,.72,.22);c.clip();rect(c,-.3,-.53,.6,.5,col)
    if cap is None:rect(c,-.3,-1,.6,.19,hair);oval(c,-.05,-.80,.16,.05,hair)
    c.restore()
    if cap is not None:rrect(c,-.235,-.93,.47,.17,.085,cap);rrect(c,.02+look*.05,-.81,.30,.05,.025,mix(cap,DK,.3))
    if scarf is not None:
        rrect(c,-.235,-.575,.47,.09,.045,scarf);rrect(c,.07,-.54,.10,.24,.03,scarf)
        for k in range(3):rect(c,.07,-.49+k*.07,.10,.03,CRE)
    for s in(-1,1):disc(c,s*.085+look*.07,-.69,.028,DK);disc(c,s*.085+look*.07+.008,-.70,.009,CRE);disc(c,s*.14+look*.04,-.635,.032,HOT,.25)
    c.set_line_width(.022);c.set_line_cap(1);c.set_source_rgb(*DK);c.new_path();mx=look*.07
    if face=='smile':c.arc(mx,-.655,.05,.3,2.84);c.stroke()
    elif face=='o':c.arc(mx,-.62,.03,0,7);c.fill()
    else:c.arc(mx,-.595,.045,3.5,5.9);c.stroke()
    if tache:
        for s in(-1,1):oval(c,mx+s*.045,-.645,.055,.024,(.45,.28,.16))
    for s,q in((-1,arms[0]),(1,arms[1])) if arms else ():
        if q>=1.9 or side:arm(s,q)
    c.restore()
def mower(c,x,y,s,t,d=1,rolling=True):
    """walk-behind cylinder mower seen from the side, going right (d=1) or left. x = the roller's contact point"""
    c.save();c.translate(x,y);c.scale(s*d,s)
    line(c,[(20,-80),(-115,-195)],14,DK)
    bean(c,-245,0,400,COB,arms=None,walk=t*9 if rolling else None,cap=ORG,tache=True,look=.8,side=True)
    line(c,[(-235,-180),(-135,-192)],32,mix(COB,DK,.12));disc(c,-118,-196,21,SK1)
    rrect(c,30,-165,190,105,34,HOT);rrect(c,70,-205,95,62,20,mix(HOT,DK,.25));rrect(c,50,-150,110,18,9,CRE,.6)
    disc(c,15,-58,58,DK);disc(c,15,-58,46,(.62,.66,.72))
    disc(c,15,-58,14,DK)
    for k in range(3):z=t*6+k*2.094;disc(c,15+30*math.cos(z),-58+30*math.sin(z),6,(.42,.46,.52))
    poly(c,[(210,-120),(300,-90),(290,-25),(215,-35)],mix(HOT,DK,.15))
    for k in range(6):
        z=t*14+k*1.047;line(c,[(235,-44),(235+34*math.cos(z),-44+34*math.sin(z))],9,(.80,.84,.88))
    c.restore()
def blade(c,x,y,h,q,w,col,hi=None):
    """one blade of grass, root at (x,y), leaning q radians (positive = right), bending more towards the tip"""
    P=[];px,py=x,y;n=7
    for i in range(n+1):
        a=q*(.35+.95*i/n);P.append((px,py,a,w*(1-(i/n)**1.7)));px+=h/n*math.sin(a);py-=h/n*math.cos(a)
    lf=[(p-k/2*math.cos(a),r-k/2*math.sin(a)) for p,r,a,k in P];rt=[(p+k/2*math.cos(a),r+k/2*math.sin(a)) for p,r,a,k in P]
    poly(c,lf+rt[::-1],col)
    if hi:poly(c,lf+[(p,r) for p,r,a,k in P][::-1],hi)
# ---- 3D pitch. X = along the pitch (105 m), Z = across it (68 m), Y = up
class Cam:
    def __init__(s,pos,tgt,f=1150,cy=900):
        s.p=np.array(pos,float);d=np.array(tgt,float)-s.p;s.d=d/np.linalg.norm(d);r=np.cross((0,1,0),s.d);s.r=r/np.linalg.norm(r);s.u=np.cross(s.d,s.r);s.f=f;s.cy=cy
    def v(s,q):
        q=np.asarray(q,float)-s.p;return np.array([q@s.r,q@s.u,q@s.d])
    def s2(s,v):return 540+s.f*v[0]/v[2],s.cy-s.f*v[1]/v[2]
    def pt(s,x,y,z):
        v=s.v((x,y,z));return s.s2(v)+(s.f/v[2],) if v[2]>1 else None
    def poly(s,c,P,col,a=1):
        V=[s.v(q) for q in P];o=[]
        for i in range(len(V)):                                # cut off anything behind the camera
            A,B=V[i],V[(i+1)%len(V)]
            if A[2]>1:o.append(A)
            if (A[2]>1)!=(B[2]>1):o.append(A+(B-A)*(1-A[2])/(B[2]-A[2]))
        if len(o)>2:poly(c,[s.s2(v) for v in o],col,a)
SWD=5.25;NS=20
def stripe_lean(i):return 1 if i%2 else -1                     # which way (along Z) the mower drove
def shade(cam,x,z,lean):
    """+1 = leans away from the viewer (bright), -1 = leans towards (dark)"""
    d=np.array([x-cam.p[0],z-cam.p[2]]);return lean*d[1]/np.linalg.norm(d)
def gcol(v,amt=1):return mix(DG,LT,.5+.5*v*amt)
def pitch3(c,cam,amt=lambda x:1,tiles=6,stripes=True):
    cam.poly(c,[(-75,0,-44),(75,0,-44),(75,0,44),(-75,0,44)],mix(DG,DK,.15))
    cam.poly(c,[(-52.5,0,-34),(52.5,0,-34),(52.5,0,34),(-52.5,0,34)],gcol(0))
    if stripes:
        for i in range(NS):
            x=-52.5+i*SWD;k=amt(x)
            for j in range(tiles):
                z=-34+68/tiles*j;cam.poly(c,[(x,0,z),(x+SWD+.03,0,z),(x+SWD+.03,0,min(34,z+68/tiles+.15)),(x,0,min(34,z+68/tiles+.15))],gcol(shade(cam,x+SWD/2,z+34/tiles,stripe_lean(i)),k))
def lines3(c,cam,a=.95):
    def ln(x0,z0,x1,z1,w=.17):
        if x0==x1:P=[(x0-w,0,z0),(x0+w,0,z0),(x0+w,0,z1),(x0-w,0,z1)]
        else:P=[(x0,0,z0-w),(x1,0,z0-w),(x1,0,z0+w),(x0,0,z0+w)]
        cam.poly(c,P,CRE,a)
    for z in(-34,34):ln(-52.5,z,52.5,z)
    for x in(-52.5,0,52.5):ln(x,-34,x,34)
    for s in(-1,1):
        ln(s*36,-20,s*36,20);ln(s*52.5,-20,s*36,-20);ln(s*52.5,20,s*36,20);ln(s*47,-9,s*47,9);ln(s*52.5,-9,s*47,-9);ln(s*52.5,9,s*47,9)
    for i in range(48):
        q,z=i*math.pi/24,(i+1)*math.pi/24+.01;cam.poly(c,[(8.98*math.cos(q),0,8.98*math.sin(q)),(9.32*math.cos(q),0,9.32*math.sin(q)),(9.32*math.cos(z),0,9.32*math.sin(z)),(8.98*math.cos(z),0,8.98*math.sin(z))],CRE,a)
    cam.poly(c,[(.4*math.cos(i),0,.4*math.sin(i)) for i in np.linspace(0,6.1,12)],CRE,a)
def ground(c,hz):
    """misty fields between the horizon and the stadium"""
    y=max(0,hz-2);rect(c,0,y,W,H-y,mix(DG,DK,.25));g=C.LinearGradient(0,y,0,y+420);g.add_color_stop_rgba(0,*mix(PEACH,LT,.22),1);g.add_color_stop_rgba(.35,*mix(PEACH,LT,.6),1);g.add_color_stop_rgba(1,*mix(DG,DK,.25),1);c.rectangle(0,y,W,421);c.set_source(g);c.fill()
def stand3(c,cam,side,col,t,rows=6):
    """side = -1 or 1: the seats along that touchline, with a crowd"""
    V=np.array([cam.p[0],cam.p[2]-side*40]);R=range(rows) if cam.p[2]*side>0 else range(rows-1,-1,-1)
    for r in R:
        z0,z1=side*(40+r*2.6),side*(42.6+r*2.6);y0,y1=r*1.7+1,r*1.7+2.7
        cam.poly(c,[(-60,y1-1.7,z0),(60,y1-1.7,z0),(60,y1,z0),(-60,y1,z0)],mix(col,DK,.18));cam.poly(c,[(-60,y1,z0),(60,y1,z0),(60,y1,z1),(-60,y1,z1)],col)
        for k in range(38):
            h=(k*37+r*53+(7 if side>0 else 0))%11;p=cam.pt(-58+k*3.1+r%2*1.5,y1+1.3+.35*abs(math.sin(t*4+h)),(z0+z1)/2)
            if p and -60<p[0]<1140 and p[2]<60 and h!=3:
                q=p[2];rrect(c,p[0]-.62*q,p[1]-.2*q,1.24*q,1.7*q,.55*q,(col if h%3 else CRE) if h%2 else mix(col,CRE,.45));disc(c,p[0],p[1]-.55*q,.62*q,(SK1,SK2,SK3)[h%3])
