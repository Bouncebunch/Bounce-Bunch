import cairocffi as C,numpy as np,cv2,math,json,os
S=2;W,H=1080,1920
TL=json.load(open('tl.json'));T=[i['t'] for i in TL];E=[i['t']+i['d'] for i in TL]
YEL=(1,.84,.1);WH=(1,1,1);RED=(1,.27,.27);CY=(.25,.85,1);OR=(1,.55,.15);NAVY=(.035,.06,.14)
cl=lambda v,a=0,b=1:max(a,min(b,v))
def ez(t,a,d=.4):
    u=cl((t-a)/d);return u*u*(3-2*u)
def pop(t,a,d=.35):
    u=cl((t-a)/d);return 0 if u<=0 else 1+2.2*(u-1)**3+1.2*(u-1)**2
# ---- ball
p=(1+5**.5)/2;V=np.array([(0,a,b*p) for a in(-1,1) for b in(-1,1)]+[(a,b*p,0) for a in(-1,1) for b in(-1,1)]+[(b*p,0,a) for a in(-1,1) for b in(-1,1)],float);V/=np.linalg.norm(V[0])
def rx(a):return np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]])
def ry(a):return np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]])
def ball(R,rot,shade):
    n=R*4;g=(np.arange(n)+.5)/n*2-1;X,Y=np.meshgrid(g,g);r2=X*X+Y*Y;m=r2<1
    N=np.stack([X[m],Y[m],np.sqrt(1-r2[m])],1);Q=N@rot
    D=Q@V.T;o=np.argsort(-D,1);i1=o[:,0];d1=D[np.arange(len(D)),i1];d2=D[np.arange(len(D)),o[:,1]]
    mx=np.full(len(Q),-9.)
    for i in range(12):
        s=i1==i
        nb=[j for j in range(12) if j!=i and V[i]@V[j]>.3]
        for j in nb:
            u=V[j]-V[i]*(V[i]@V[j]);u/=np.linalg.norm(u);mx[s]=np.maximum(mx[s],(Q[s]@u)/d1[s])
    c=np.full((len(Q),3),.96);c[(d1-d2<.022)&(mx>.33)]=.62;c[mx<.33]=(.2,.12,.1)
    if shade:
        l=np.array([-.4,-.6,.7]);l/=np.linalg.norm(l);k=.45+.62*np.clip(N@l,0,1);c=np.clip(c*k[:,None],0,1)
    im=np.zeros((n,n,4),np.float32);im[m,:3]=c;im[m,3]=1
    im=cv2.resize(im,(2*R,2*R),interpolation=cv2.INTER_AREA)
    b=(im*255).astype(np.uint8).copy();return C.ImageSurface.create_for_data(bytearray(b.tobytes()),C.FORMAT_ARGB32,2*R,2*R,8*R)
TOP=ball(460,rx(.5)@ry(.35),False)
SP=[ball(110,rx(.3)@ry(-i/40*2*math.pi),True) for i in range(40)]
def sprite(c,s,x,y,r,a=0):
    R=s.get_width()/2;c.save();c.translate(x,y);c.rotate(a);c.scale(r/R,r/R);c.set_source_surface(s,-R,-R);c.get_source().set_filter(C.FILTER_GOOD);c.paint();c.restore()
def topball(c,x,y,r,a):   # a = anticlockwise angle seen from above
    sprite(c,TOP,x,y,r,-a)
    g=C.RadialGradient(x-r*.35,y-r*.4,r*.1,x,y,r*1.02);g.add_color_stop_rgba(0,1,1,1,.25);g.add_color_stop_rgba(.45,0,0,0,0);g.add_color_stop_rgba(1,0,0,.05,.6)
    c.arc(x,y,r,0,7);c.set_source(g);c.fill()
# ---- text
def text(c,s,x,y,sz,col=WH,a=1,font='Archivo Black',al='c',out=0,sc=1,bg=None):
    if a<=0 or sc<=0:return
    c.save();c.select_font_face(font,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_NORMAL);c.set_font_size(sz)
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
KEY={'MILES','FLAG','DOWN.','OFFSIDE?','ONE:',"OPPONENTS'",'HALF?','OWN','HALF,',"CAN'T",'TWO:','BALL,','SECOND-LAST','LAST','NEXT','DEFENDER.','LEVEL','ONSIDE.','THREE:','WHEN','FREEZES','PASS,','LEVEL,','FINE.','HEAD,','BODY','FEET.','NOT','ARMS.','FINGER\'S','TOE',"ISN'T.",'STANDING','OFFENCE,','INVOLVED,','VIEW.','WAY','PAST','THROW-IN.','THROW-INS,','KICKS','CORNERS:','NO','OFFSIDE.','UP?'}
CAP=[]
for i in TL:
    ws=i['x'].upper().split();ch=[];cur=[]
    for w in ws:
        if cur and len(' '.join(cur+[w]))>23:ch.append(cur);cur=[]
        cur.append(w)
        if w[-1] in '.,?!' and len(' '.join(cur))>8:ch.append(cur);cur=[]
    if cur:
        if ch and len(' '.join(ch[-1]+cur))<=27:ch[-1]+=cur
        else:ch.append(cur)
    wt=[sum(len(w)+(3 if w[-1] in '.,?!' else 1)+(9 if w in('2010','2019.','11.7') else 4 if w in('12','2-1,') else 0) for w in q) for q in ch];tt=i['t'];tot=sum(wt)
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



# ---- world for this episode: toy-town evening stadium, seen from high behind the attack. the goal is at the top
INK=(.13,.09,.27);PI=(.36,.80,.67);PI2=(.41,.85,.72);LIL=(.50,.42,.82);CREAM=(1,.97,.88);COR=(1,.38,.34);BLU=(.26,.27,.72);KEEP=(1,.78,.12);GRN=(.10,.66,.36);BAD=(.90,.13,.30);PEACH=(1,.80,.62);DKP=(.24,.17,.45);SK1=(.96,.76,.60);SK2=(.55,.35,.24);SK3=(.80,.57,.40)
mix=lambda a,b,u:tuple(p*(1-u)+q*u for p,q in zip(a,b))
L=lambda a,b,u:a+(b-a)*u
def rect(c,x,y,w,h,col,a=1):c.rectangle(x,y,w,h);c.set_source_rgba(*col,a);c.fill()
def disc(c,x,y,r,col,a=1):c.new_path();c.arc(x,y,max(.001,r),0,7);c.set_source_rgba(*col,a);c.fill()
def ring(c,x,y,r,w,col,a=1):c.new_path();c.arc(x,y,max(.001,r),0,7);c.set_line_width(w);c.set_source_rgba(*col,a);c.stroke()
def poly(c,P,col,a=1):
    c.new_path()
    for q in P:c.line_to(*q)
    c.close_path();c.set_source_rgba(*col,a);c.fill()
def sball(c,x,y,r,spin=0):sprite(c,SP[int(spin/(2*math.pi)*40)%40],x,y,r)
def stamp(c,s,x,y,sz,col,o,tilt=-.05):
    if o<=0:return
    c.save();c.translate(x,y);c.scale(o,o);c.rotate(tilt);c.select_font_face('Archivo Black');c.set_font_size(sz);w=c.text_extents(s)[4]
    rr(c,-w/2-40,-sz*.92,w+80,sz*1.5,22);c.set_source_rgb(*col);c.fill();rr(c,-w/2-28,-sz*.92+12,w+56,sz*1.5-24,14);c.set_line_width(6);c.set_source_rgb(*WH);c.stroke()
    text(c,s,0,sz*.22,sz,WH);c.restore()
def label(c,s,x,y,sz,o=1,bg=INK,col=WH,al='c'):text(c,s,x,y,sz,col,min(1,o),bg=bg,sc=max(0,o),al=al)
class Cam:
    """y = metres-ish from the goal line, x = across, z = up"""
    def __init__(s,cx=0,oy=0):s.cx=cx;s.oy=oy
    def k(s,y):return 1850/(75-(y-s.oy))
    def p(s,x,y,z=0):k=s.k(y);return (540+(x-s.cx)*k,10+48000/(75-(y-s.oy))-z*k)
rg=np.random.default_rng(8);CROWD=[(i*46+(j%2)*23-20,j*44,rg.integers(0,6)) for j in range(16) for i in range(26)]
CC=[(.66,.56,.92),(.60,.50,.88),(.95,.62,.60),(.70,.62,.95),(.98,.82,.55),(.58,.47,.85)]
def seg(c,m,a,b,w=.32,col=CREAM,al=1):
    (x0,y0),(x1,y1)=a,b
    if y0==y1:poly(c,[m.p(x0,y0-w/2),m.p(x1,y0-w/2),m.p(x1,y0+w/2),m.p(x0,y0+w/2)],col,al)
    else:poly(c,[m.p(x0-w/2,y0),m.p(x0+w/2,y0),m.p(x1+w/2,y1),m.p(x1-w/2,y1)],col,al)
def band(c,m,y0,y1,col,a,xw=20):poly(c,[m.p(-xw,y0),m.p(xw,y0),m.p(xw,y1),m.p(-xw,y1)],col,a)
HALF=46
def pitch(c,m,t=0,cheer=0):
    rect(c,0,0,W,H,DKP);top=m.p(0,-4)[1]
    for x,y,q in CROWD:
        yy=top-70-y+(-12*abs(math.sin(t*9+x)) if cheer else 0)
        if yy>-30:disc(c,x,yy,17,CC[q],.55);disc(c,x,yy+22,21,CC[(q+2)%6],.30)
    rect(c,0,top-52,W,56,INK)
    for i in range(-1,8):rect(c,i*170+((t*30)%170),top-40,95,30,(LIL,COR,KEEP)[i%3],.75)
    poly(c,[(0,top),(W,top),(W,H),(0,H)],(.29,.71,.60))
    for i in range(-1,18):
        y=i*4
        if m.oy+70>y+4:band(c,m,y if i>=0 else 0,y+4,PI if i%2 else PI2,1)
    yf=min(m.oy+66,2*HALF)
    for x in(-20,20):seg(c,m,(x,0),(x,yf))
    seg(c,m,(-20,0),(20,0));seg(c,m,(-20,HALF),(20,HALF))
    for a,b in((12.5,11),(8.5,4)):
        for x in(-a,a):seg(c,m,(x,0),(x,b))
        seg(c,m,(-a,b),(a,b))
    P=[m.p(6*math.cos(u/40*2*math.pi),HALF+6*math.sin(u/40*2*math.pi)) for u in range(41)]
    if m.oy>4:line(c,P,9,CREAM)
def goal(c,m,rip=0,rx=0):
    q=lambda x,z,b:m.p(x*(1-.06*b),-3.*b*(1-.35*z/7),z)
    def bul(x,z):
        X,Y=q(x,z,1);g=rip*math.exp(-((x-rx)**2+(z-3)**2)/8);return X,Y-16*g
    for i in range(15):line(c,[bul(-7+i,j*.7) for j in range(11)],2.5,WH,.65)
    for j in range(11):line(c,[bul(-7+i,j*.7) for i in range(15)],2.5,WH,.65)
    for s in(-7,7):
        for j in(0,3.5,7):line(c,[q(s,j,0),q(s,j,1)],2.5,WH,.6)
    line(c,[q(-7,0,0),q(-7,7,0),q(7,7,0),q(7,0,0)],11,WH)
def man(c,x,y,h,col,view='f',sk=SK1,hair=(.25,.13,.08),face='smile',run=None,arms=(.35,.35),legs=None,shorts=None,num=None,glow=None,look=0,a=1,flag=None,finger=False,hold=False,armcol=None):
    """simple toy person standing at (x,y). arms: (screen left, screen right) angle from hanging down, pi = straight up"""
    shorts=shorts or mix(col,INK,.55)
    if a<1:c.push_group()
    c.save();c.translate(x,y);c.scale(h,h);c.save();c.scale(1,.32);disc(c,0,0,.30,(.05,.10,.20),.28);c.restore()
    lf=[0,0];bob=0
    if run is not None:lf=[max(0,math.sin(run))*.13,max(0,-math.sin(run))*.13];bob=abs(math.cos(run))*.03;arms=(.5+.5*math.sin(run),.5-.5*math.sin(run))
    legs=legs or ((0,0),(0,0));c.translate(0,-bob)
    for i,s in enumerate((-1,1)):
        fx,fy=s*.10+legs[i][0],bob-lf[i]-legs[i][1]-.03;hx=s*.09
        line(c,[(hx,-.32),(fx,fy)],.105,sk);line(c,[(L(hx,fx,.45),L(-.32,fy,.45)),(fx,fy)],.115,col);line(c,[(hx,-.32),(L(hx,fx,.36),L(-.32,fy,.36))],.15,shorts)
        d=.07*(1 if legs[i][0]>.05 else -1 if legs[i][0]<-.05 else 0);line(c,[(fx-.02+d*.2,fy+.01),(fx+.02+d,fy+.01)],.085,INK)
    H=[]
    def arm(i):
        s=(-1,1)[i];q=arms[i];X,Y=s*.17,-.565;u=lambda r:(X+s*r*math.sin(q),Y+r*math.cos(q));sa=armcol or sk
        line(c,[(X,Y),u(.28)],.075,sa);line(c,[(X,Y),u(.12)],.115,armcol or col);disc(c,*u(.29),.05,sa);H.append((u(.30),q,s))
        if finger and i==1:line(c,[u(.29),u(.40)],.035,sa)
    for i in(0,1):
        if arms[i]<2.2:arm(i)
    rr(c,-.185,-.65,.37,.37,.11);c.set_source_rgb(*col);c.fill();rect(c,-.175,-.365,.35,.095,shorts)
    if num and view=='b':text(c,num,0,-.41,.21,WH)
    line(c,[(0,-.62),(0,-.72)],.10,sk);hy=-.82
    for s in(-1,1):disc(c,s*.165,hy+.02,.035,sk)
    disc(c,0,hy,.17,hair if view=='b' else sk)
    if view=='f':
        c.new_path();c.arc(0,hy-.012,.178,math.pi*1.04,math.pi*1.96);c.curve_to(.09,hy-.10,-.07,hy-.13,-.17,hy-.03);c.close_path();c.set_source_rgb(*hair);c.fill()
        for s in(-1,1):disc(c,s*.065+look*.02,hy+.015,.034,WH);disc(c,s*.065+look*.034,hy+.018,.020,INK)
        c.set_line_width(.022);c.set_line_cap(1);c.set_source_rgb(*INK);c.new_path()
        if face=='smile':c.arc(0,hy+.06,.06,.25,2.9);c.stroke()
        elif face=='o':c.arc(0,hy+.10,.030,0,7);c.fill()
        else:c.arc(0,hy+.135,.05,3.6,5.8);c.stroke()
    for i in(0,1):
        if arms[i]>=2.2:arm(i)
    if flag is not None:
        (hx,hy2),q,s=H[-1] if arms[1]>=2.2 or arms[0]<2.2 else H[0]
        c.save();c.translate(hx,hy2);c.rotate(-q*s+0 if s>0 else q);line(c,[(0,-.05),(0,.50)],.028,INK)
        w=.03*math.sin(flag)
        for i in range(4):
            for j in range(4):poly(c,[(.01+i*.075,.22+j*.07+w*i),(.01+(i+1)*.075,.22+j*.07+w*(i+1)),(.01+(i+1)*.075,.29+j*.07+w*(i+1)),(.01+i*.075,.29+j*.07+w*i)],KEEP if (i+j)%2 else COR)
        c.restore()
    c.restore()
    if a<1:c.pop_group_to_source();c.paint_with_alpha(a)
PH=6.3
def at(c,m,x,y,col,**k):X,Y=m.p(x,y);man(c,X,Y,PH*m.k(y),col,**k)
def wball(c,m,x,y,z=0,spin=0):
    X,Y=m.p(x,y);k=m.k(y);c.save();c.translate(X,Y);c.scale(1,.35);disc(c,0,0,k*.62,(0,.05,.1),.28);c.restore();sball(c,X,Y-(z+.6)*k,k*.66,spin)
def beam(c,m,y,col,o=1,t=0):
    if o<=0:return
    a=m.p(-20*o,y);b=m.p(20*o,y);line(c,[a,b],34,col,.25);line(c,[a,b],13,col,1);line(c,[a,b],4,WH,.9)
