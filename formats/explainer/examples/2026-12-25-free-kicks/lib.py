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
KEY={'WIDE.','BACK,','IN.','HOW?','STRAIGHT.','SPINS.','SIDE,','DRAGS','RIGHT,','LEFT.','MAGNUS','EFFECT.','ROBERTO','CARLOS,','OUTSIDE','LEFT','PAST','KEEPER','SWINGS','POST!','LATE?','SPIN','TIGHTER','SPIRAL.','FLUKE.','PHYSICS,','1997,','METRES'}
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
    wt=[sum(len(w)+(3 if w[-1] in '.,?!' else 1)+(9 if w=='1997,' else 0) for w in q) for q in ch];tt=i['t'];tot=sum(wt)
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
# ---- flight: drag slows ball, spin constant => curvature ~ 1/v
def sim(th,cw,smax,v0=38.,k=.0106,ds=.05):
    P=[];x=y=t=0;v=v0
    for i in range(int(smax/ds)):
        P.append((x,y,v,t));x+=math.sin(th)*ds;y+=math.cos(th)*ds;th-=cw/v*ds;t+=ds/v;v-=k*v*ds
    return np.array(P)
TH=math.radians(12.5)
lo,hi=0,2
for _ in range(40):
    m=(lo+hi)/2;q=sim(TH,m,40);x=np.interp(35,q[:,1],q[:,0])
    if x>3.5:lo=m
    else:hi=m
CW=lo;F=sim(TH,CW,40);tg=np.interp(35,F[:,1],F[:,3]);VZ=(.8+4.9*tg*tg)/tg
def pos(y):
    if y<=35:
        x=np.interp(y,F[:,1],F[:,0]);t=np.interp(y,F[:,1],F[:,3]);return x,y,max(.11,.11+VZ*t-4.9*t*t)
    u=(y-35);return 3.5-u*.75,y,max(.11,.8-u*.32)
# ---- camera
rng=np.random.default_rng(4)
CR=[(rng.uniform(-42,46),rng.random(),i%5) for i in range(2600)]
CCOL=[(.25,.36,.7),(.75,.78,.85),(.7,.2,.22),(.8,.68,.2),(.2,.24,.36)]
class Cam:
    def __init__(s,cx,cy,cz=2.2,f=2200,hor=640):s.a=(cx,cy,cz,f,hor)
    def p(s,x,y,z=0):
        cx,cy,cz,f,h=s.a;d=max(.4,y-cy);return 540+f*(x-cx)/d,h-f*(z-cz)/d
    def k(s,y):return s.a[3]/max(.4,y-s.a[1])
def poly(c,P,col,a=1):
    for q in P:c.line_to(*q)
    c.close_path();c.set_source_rgba(*col,a);c.fill()
def world(c,cam,t):
    g=C.LinearGradient(0,0,0,700);g.add_color_stop_rgb(0,.02,.03,.09);g.add_color_stop_rgb(1,.07,.12,.27);c.set_source(g);c.paint()
    k=cam.k(52)
    P=cam.p
    poly(c,[P(-60,50,1),P(60,50,1),P(60,62,13.5),P(-60,62,13.5)],(.05,.07,.13))
    for q in range(5):
        c.new_path()
        for x,r,j in CR:
            if j==q:
                r=int(r*17)/17;X,Y=P(x+(.25 if int(r*17)%2 else 0),50+12*r,1.6+11.5*r+.12*math.sin(t*5+x*9))
                if -20<X<1100:w=k*.21;c.rectangle(X-w,Y-w*1.2,2*w,2.6*w)
        c.set_source_rgba(*CCOL[q],.62);c.fill()
    for lx in(-13,17):
        X,Y=P(lx,64,17.2)
        g=C.RadialGradient(X,Y,5,X,Y,330);g.add_color_stop_rgba(0,.9,.95,1,.75);g.add_color_stop_rgba(.15,.7,.85,1,.25);g.add_color_stop_rgba(1,.5,.7,1,0);c.set_source(g);c.paint()
        for i in range(4):
            for j in range(2):c.arc(X-42+i*28,Y-14+j*28,10,0,7);c.set_source_rgb(1,1,1);c.fill()
    poly(c,[P(-60,49,1.05),P(60,49,1.05),P(60,49,0),P(-60,49,0)],(.08,.16,.4))
    y0=cam.a[1]+.45
    poly(c,[P(-60,49),P(60,49),(1700,1930),(-600,1930)],(.09,.40,.18))
    for i in range(-3,12):
        a,b=i*5.5-3.5,i*5.5-.75
        a=max(a,y0);b=min(b+0,49)
        if b>a:poly(c,[P(-60,a),P(60,a),P(60,b),P(-60,b)],(.11,.46,.21))
    def L(x0,ya,x1,yb,w=.12):
        ya,yb=max(ya,y0),max(yb,y0)
        if ya==yb and ya>y0:poly(c,[P(x0,ya),P(x1,ya),P(x1,yb+w),P(x0,yb+w)],WH,.85)
        elif yb>ya:poly(c,[P(x0-w/2,ya),P(x0+w/2,ya),P(x1+w/2,yb),P(x1-w/2,yb)],WH,.85)
    L(-34,35,34,35);L(-20.16,18.5,20.16,18.5);L(-20.16,18.5,-20.16,35);L(20.16,18.5,20.16,35);L(-9.16,29.5,9.16,29.5);L(-9.16,29.5,-9.16,35);L(9.16,29.5,9.16,35)
def goal(c,cam,hit=0,bx=3):
    P=cam.p;w=3.66;h=2.44;c.save();c.set_line_width(max(1.2,.022*cam.k(36)));c.set_source_rgba(1,1,1,.42)
    def back(x,z):
        b=hit*.5*math.exp(-((x-bx)**2+(z-.7)**2)/.8);return P(x,37+b,z)
    for i in range(25):
        x=-w+i*w/12
        for j in range(13):c.line_to(*back(x,j*h/12*.92))
        c.line_to(*P(x,35,h));c.stroke()
    for j in range(13):
        z=j*h/12*.92
        for i in range(33):c.line_to(*back(-w+i*w/16,z))
        c.stroke()
        for s in(-1,1):c.move_to(*P(s*w,35,j*h/12));c.line_to(*P(s*w,37,z));c.stroke()
    for i in range(5):
        for s in(-1,1):c.move_to(*P(s*w,35+i*.5,0));c.line_to(*P(s*w,35+i*.5,h-.04*i));c.stroke()
    c.restore();line(c,[P(-w,35,0),P(-w,35,h),P(w,35,h),P(w,35,0)],.13*cam.k(35),WH,cap=0)
def fig(c,cam,x,y,sh,so,sk,back=False,arms='down',lean=0,a=1,sock=WH,run=0,z=0):
    k=cam.k(y);d=y-cam.a[1]
    if d<1.5:return
    a*=cl((d-2)/2)
    if a<=0:return
    X,Y=cam.p(x,y,0);c.save();c.translate(X,Y)
    g=C.RadialGradient(0,0,0,0,0,.6*k);c.save();c.scale(1,.25);c.set_source_rgba(0,0,0,.4*a);c.arc(0,0,.5*k,0,7);c.fill();c.restore()
    if a<1:c.push_group()
    c.translate(0,-z*k);c.scale(k,-k);c.rotate(-lean)
    def ln(P,w,col):line(c,P,w,col)
    hair=(.1,.07,.06)
    s=math.sin(run)*.28
    ln([(-.13,.85),(-.16+s*.3,.48),(-.17+s*.4,.1+max(0,s)*.7)],.15,sk);ln([(.13,.85),(.16-s*.3,.48),(.17-s*.4,.1+max(0,-s)*.7)],.15,sk)
    ln([(-.163+s*.3,.40),(-.17+s*.4,.1+max(0,s)*.7)],.155,sock);ln([(.163-s*.3,.40),(.17-s*.4,.1+max(0,-s)*.7)],.155,sock)
    ln([(-.17+s*.4,.05+max(0,s)*.7),(-.2+s*.4,.05+max(0,s)*.7)],.11,(.06,.06,.08));ln([(.17-s*.4,.05+max(0,-s)*.7),(.2-s*.4,.05+max(0,-s)*.7)],.11,(.06,.06,.08))
    ln([(-.11,.84),(-.13,.64)],.23,so);ln([(.11,.84),(.13,.64)],.23,so)
    if arms=='down':A=[(-.25,1.38),(-.36,1.1),(-.3,.85)]
    elif arms=='wall':A=[(-.25,1.38),(-.32,1.08),(-.04,.86)]
    else:A=[(-.25,1.38),(-.5,1.12),(-.62,1.35)]
    for m in(-1,1):
        q=[(m*-u,v) for u,v in A] if m>0 else A
        ln(q,.11,sk);ln([q[0],((q[0][0]+q[1][0])/2,(q[0][1]+q[1][1])/2)],.16,sh)
        if arms=='up':c.arc(*q[2],.09,0,7);c.set_source_rgb(1,1,1);c.fill()
    rr(c,-.25,.82,.5,.66,.12);c.set_source_rgb(*sh);c.fill()
    ln([(0,1.44),(0,1.56)],.13,sk)
    c.arc(0,1.67,.125,0,7);c.set_source_rgb(*(hair if back else sk));c.fill()
    if not back:c.arc(0,1.69,.128,0,math.pi);c.set_source_rgb(*hair);c.fill()
    if a<1:c.pop_group_to_source();c.paint_with_alpha(a)
    c.restore()
SK=[(.93,.76,.62),(.45,.3,.22),(.8,.6,.45)]
def wall(c,cam,t):
    for i,x in enumerate((-1.25,-.62,.02)):fig(c,cam,x,9.15,(.13,.25,.75),WH,SK[i],arms='wall',sock=(.8,.15,.2))
def flyball(c,cam,x,y,z,spin,trail=None,ghost=0):
    P=cam.p
    if trail is not None and len(trail)>1:
        tq=[q for q in trail if q[1]-cam.a[1]>1.2];n=len(tq)
        if n>1:
            A=[];B_=[]
            for i,q in enumerate(tq):
                X,Y=P(*q);w=max(3,.075*cam.k(q[1]))*(.35+.65*i/n);A.append((X-w,Y));B_.append((X+w,Y))
            c.new_path()
            for q in A+B_[::-1]:c.line_to(*q)
            c.close_path();e0,e1=P(*tq[0]),P(*tq[-1]);g=C.LinearGradient(0,e0[1],0,min(e1[1],e0[1]-5));g.add_color_stop_rgba(0,*YEL,.0);g.add_color_stop_rgba(.35,*YEL,.55);g.add_color_stop_rgba(1,*YEL,.9);c.set_source(g);c.set_fill_rule(C.FILL_RULE_WINDING);c.fill()
    k=cam.k(y);X,Y=P(x,y,0);c.save();c.translate(X,Y);c.scale(1,.3);c.arc(0,0,.14*k,0,7);c.set_source_rgba(0,0,0,.45);c.fill();c.restore()
    X,Y=P(x,y,z);sprite(c,SP[int(spin/(2*math.pi)*40)%40],X,Y,max(13,.125*k))
def boot(c,x,y,s,a=0,col=(.12,.14,.2),right=False):
    # top view, toe up, left foot
    c.save();c.translate(x,y);c.rotate(a);c.scale(-s if right else s,s)
    c.rectangle(-.33,.75,.66,3);c.set_source_rgb(.95,.95,.97);c.fill()
    c.move_to(-.36,1);c.curve_to(-.42,.3,-.52,-.3,-.44,-.75);c.curve_to(-.36,-1.12,-.02,-1.2,.2,-1.1);c.curve_to(.46,-.98,.44,-.5,.38,-.1);c.curve_to(.34,.3,.4,.6,.36,1);c.curve_to(.3,1.3,-.3,1.3,-.36,1);c.close_path()
    c.set_source_rgb(*col);c.fill_preserve();c.set_line_width(.05);c.set_source_rgb(.45,.5,.62);c.stroke()
    for i in range(5):line(c,[(-.14,-.45+i*.2),(.16,-.45+i*.2)],.05,WH)
    line(c,[(-.45,-.35),(-.38,.5)],.07,YEL)
    c.restore()
def grass(c,off=0,st=320):
    c.set_source_rgb(.08,.36,.17);c.paint()
    for i in range(-1,8):
        c.rectangle(0,(i*2)*st/1+off%(2*st)-st,W,st)
    c.set_source_rgb(.1,.42,.2);c.fill()
    g=C.RadialGradient(540,860,300,540,860,1250);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(1,0,.02,.06,.6);c.set_source(g);c.paint()
