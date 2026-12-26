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
KEY={'NOT','GOAL.','GOAL','12','MILLIMETRES.','TELL?','WHOLE','LINE.','NO','THIS.','GRASS','HANGING','OVER','2010','BAR.','OUT.','IN.','CAMERAS','ONE','DIRECTION','SECOND,','CROSS.','MORE','BUZZES','SECOND.','2019.','CLEAR.','11.7','2-1,','POINT.','CAMERAS,','EYES?'}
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


# ---- world for this episode: bright daylight, seen from above and from the side
INK=(.05,.09,.20);GR=(.36,.74,.33);GR2=(.41,.79,.37);SKY=(.56,.84,.98);LEM=(1,.88,.22);HOT=(.95,.22,.30);LIME=(.62,1,.35);PAPER=(.98,.96,.90);DK=(.03,.10,.14)
CBLUE=(.45,.74,.94);LRED=(.86,.16,.20);SKN=(.95,.75,.59);BRN=(.50,.32,.22)
mix=lambda a,b,u:tuple(p*(1-u)+q*u for p,q in zip(a,b))
L=lambda a,b,u:a+(b-a)*u
def rect(c,x,y,w,h,col,a=1):c.rectangle(x,y,w,h);c.set_source_rgba(*col,a);c.fill()
def disc(c,x,y,r,col,a=1):c.new_path();c.arc(x,y,max(.001,r),0,7);c.set_source_rgba(*col,a);c.fill()
def ring(c,x,y,r,w,col,a=1):c.new_path();c.arc(x,y,max(.001,r),0,7);c.set_line_width(w);c.set_source_rgba(*col,a);c.stroke()
def poly(c,P,col,a=1):
    c.new_path()
    for q in P:c.line_to(*q)
    c.close_path();c.set_source_rgba(*col,a);c.fill()
def shadow(c,x,y,r,a=.3):
    c.save();c.translate(x,y);c.scale(1,.2);disc(c,0,0,r,(0,.05,.05),a);c.restore()
def sball(c,x,y,r,spin=0):sprite(c,SP[int(spin/(2*math.pi)*40)%40],x,y,r)
rng=np.random.default_rng(5)
BL=[(rng.uniform(0,W),rng.uniform(0,H),rng.uniform(-9,9),rng.uniform(16,34),rng.random()) for _ in range(420)]
def turf(c,off=0,sh=0):
    rect(c,0,0,W,H,GR)
    for i in range(0,6,2):rect(c,i*216-108,0,216,H,GR2)
    for x,y,dx,h,q in BL:
        c.move_to(x,y);c.line_to(x+dx,y-h);c.set_line_width(4);c.set_source_rgba(*((.24,.60,.26) if q<.5 else (.55,.88,.46)),.55);c.stroke()
def topline(c,yl,h,net=True):
    """goal line from above: goal side at the top. yl = the line's goal-side edge, h = its width in px"""
    if net:
        rect(c,0,0,W,yl,DK,.30)
        for i in range(-2,16):line(c,[(i*78,0),(i*78,yl-150)],5,WH,.30)
        for j in range(1,12):
            if yl-150-j*78>-10:line(c,[(0,yl-150-j*78),(W,yl-150-j*78)],5,WH,.30)
    rect(c,0,yl,W,h,WH);
    for x,y,dx,q,z in BL[:130]:
        yy=yl+(y/H)*h
        if yy-q*.5>yl:line(c,[(x,yy),(x+dx*.5,yy-q*.5)],3,(.80,.88,.84),.9)
def stamp(c,s,x,y,sz,col,o,tilt=-.08):
    if o<=0:return
    c.save();c.translate(x,y);c.scale(o,o);c.rotate(tilt);c.select_font_face('Archivo Black');c.set_font_size(sz);w=c.text_extents(s)[4]
    rr(c,-w/2-40,-sz*.92,w+80,sz*1.5,22);c.set_source_rgb(*col);c.fill();rr(c,-w/2-28,-sz*.92+12,w+56,sz*1.5-24,14);c.set_line_width(6);c.set_source_rgb(*WH);c.stroke()
    text(c,s,0,sz*.22,sz,WH);c.restore()
def label(c,s,x,y,sz,o=1,bg=INK,col=WH,al='c'):text(c,s,x,y,sz,col,min(1,o),bg=bg,sc=max(0,o),al=al)
def camera(c,x,y,s,a,col=INK,on=1):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);rr(c,-62,-34,92,68,14);c.set_source_rgb(*col);c.fill();poly(c,[(26,-18),(62,-34),(62,34),(26,18)],col)
    rr(c,-50,-22,56,44,8);c.set_source_rgb(*mix(col,WH,.25));c.fill();disc(c,60,0,12,CY);disc(c,-22,0,10,HOT if on else INK);c.restore()
def limb(x,y,a,b,l1,l2):
    k=(x+l1*math.sin(a),y+l1*math.cos(a));return [(x,y),k,(k[0]+l2*math.sin(b),k[1]+l2*math.cos(b))]
def man(c,x,y,s,legs,arms=((.7,1.6),(-.7,.5)),lean=0,d=1,sh=LRED,sk=SKN,so=None,hair=(.28,.16,.09),face='smile',lift=0,shorts=None,hold=None):
    """simple cartoon player from the side, facing d. y = ground. angles from straight down, + = forward. legs=((thigh,shin) far,(..) near)"""
    shadow(c,x,y,.42*s);so=so or sh;shorts=shorts or mix(sh,INK,.6)
    c.save();c.translate(x,y-(.90+lift)*s);c.scale(d*s,s)
    def leg(q,far):
        P=limb(0,0,q[0],q[1],.42,.42);f=lambda k:mix(k,INK,.22) if far else k
        line(c,P,.15,f(sk));line(c,[P[0],(L(P[0][0],P[1][0],.62),L(P[0][1],P[1][1],.62))],.22,f(shorts))
        line(c,[(L(P[1][0],P[2][0],.3),L(P[1][1],P[2][1],.3)),P[2]],.16,f(so))
        a=q[1];line(c,[P[2],(P[2][0]+.17*math.cos(a),P[2][1]-.17*math.sin(a)+.02)],.12,INK)
    def arm(q,far):
        f=lambda k:mix(k,INK,.22) if far else k
        P=limb(lean*.55,-.52,q[0],q[1],.27,.27);line(c,P,.11,f(sk));line(c,P[:2],.16,f(sh))
        if hold and not far:hold(*P[2])
    arm(arms[1],1);leg(legs[0],1);leg(legs[1],0)
    line(c,[(0,-.04),(lean*.55,-.48)],.36,sh)
    hx,hy=lean*.8+.03,-.92;line(c,[(lean*.6,-.6),(hx,hy+.1)],.14,sk);disc(c,hx,hy,.215,sk)
    c.new_path();c.arc(hx-.02,hy-.02,.225,math.pi*.86,math.pi*1.86);c.close_path();c.set_source_rgb(*hair);c.fill()
    disc(c,hx+.10,hy,.055,WH);disc(c,hx+.12,hy,.032,INK);disc(c,hx-.06,hy+.03,.045,mix(sk,INK,.12))
    c.set_line_width(.028);c.set_line_cap(1);c.set_source_rgb(*INK);c.new_path()
    if face=='smile':c.arc(hx+.10,hy+.07,.055,.2,2.2);c.stroke()
    elif face=='o':c.arc(hx+.13,hy+.115,.036,0,7);c.fill()
    else:c.arc(hx+.13,hy+.16,.05,3.5,5.9);c.stroke()
    arm(arms[0],0);c.restore()
def run(q):
    a=math.sin(q);b=math.sin(q+math.pi);f=lambda u,v:(.75*u,.75*u-.35-.75*max(0,-v));return (f(b,math.cos(q+math.pi)),f(a,math.cos(q)))
def sidegoal(c,x,gy,k,t=0,far=520,rip=0):
    """goal from the side: line strip at x (goal-side edge), net to the right. k = px per metre"""
    h=2.44*k;pts=lambda u,v:(x+u*(1.5*k)*(1-.32*(1-v))+rip*40*math.sin(math.pi*v)*u,gy-h+v*h+(1-v)*u*14)
    for i in range(13):line(c,[pts(i/12,j/10) for j in range(11)],4,WH,.6)
    for j in range(11):line(c,[pts(i/12,j/10) for i in range(13)],4,WH,.6)
    w=.12*k;line(c,[pts(1,j/10) for j in range(11)],7,WH);rr(c,x-w,gy-h-w,w,h+w,w*.3);c.set_source_rgb(*WH);c.fill();rect(c,x-w,gy-h,w*.25,h,(.75,.80,.86))
def ground(c,gy,x,w,sky=SKY):
    rect(c,0,0,W,gy,sky)
    for i,(cx,cy,r) in enumerate(((180,520,60),(260,490,85),(350,525,60),(800,400,50),(870,380,70),(945,405,50))):disc(c,cx,cy,r,WH,.75)
    rect(c,0,gy,W,H-gy,(.30,.68,.30));rect(c,0,gy,W,26,GR2)
    for i in range(0,7,2):poly(c,[(i*180-60,gy+26),(i*180+120,gy+26),(i*300-420,H),(i*300-720,H)],GR,.7)
    rect(c,x-w,gy,w,26,WH)
