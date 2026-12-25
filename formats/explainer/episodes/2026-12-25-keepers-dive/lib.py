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
KEY={'NOTHING.','DIVE?','HALF','SECOND.','SEE','REACT,','ACROSS.','GO.','286','94%','THREE','TEN','MIDDLE.','SEVEN.','THREE.','CLUE.','WORSE.','TRIED.','ACTION','BIAS.','1976','WIN.','PANENKA','CHIPS','CORNERS.','DIVE,','STAY?'}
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
    wt=[sum(len(w)+(3 if w[-1] in '.,?!' else 1)+(9 if w in('286','1976') else 7 if w=='94%' else 0) for w in q) for q in ch];tt=i['t'];tot=sum(wt)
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

# ---- flat cartoon world for this episode
VIO=(.13,.07,.27);VI2=(.21,.12,.40);COR=(1,.40,.36);MINT=(.33,.92,.74);CREAM=(.99,.94,.84);INK=(.10,.05,.20);TEAL=(.06,.40,.40);TEA2=(.08,.46,.45)
SKN=(.96,.76,.60);BRN=(.52,.33,.22)
mix=lambda a,b,u:tuple(p*(1-u)+q*u for p,q in zip(a,b))
def rect(c,x,y,w,h,col,a=1):c.rectangle(x,y,w,h);c.set_source_rgba(*col,a);c.fill()
def disc(c,x,y,r,col,a=1):c.new_path();c.arc(x,y,max(.001,r),0,7);c.set_source_rgba(*col,a);c.fill()
rng=np.random.default_rng(7)
HEAD=[(x+rng.uniform(-14,14)+(r%2)*36,r,rng.integers(4),rng.random()*7) for r in range(9) for x in range(-40,1180,72)]
def stadium(c,t,gy=900,pal=None,cheer=0):
    a,b,cols,g1,g2=pal or (VIO,VI2,[(.30,.18,.52),(.37,.22,.58),(.26,.15,.47),(.45,.27,.60)],TEAL,TEA2)
    rect(c,0,0,W,H,a)
    for r in range(9):
        y=gy-60-(8-r)*92
        rect(c,0,y-10,W,102,mix(a,b,.3+r*.08))
        for x,q,j,p in HEAD:
            if q==r:
                yy=y+20-cheer*22*abs(math.sin(t*7+p))
                rr(c,x-27,yy+22,54,70,20);c.set_source_rgb(*mix(cols[j],a,.25));c.fill();disc(c,x,yy,22,cols[j])
    rect(c,0,gy-56,W,60,mix(a,(0,0,0),.35))
    rect(c,0,gy,W,H-gy,g1)
    y=gy;h=34;k=0
    while y<H:
        if k%2:rect(c,0,y,W,h,g2)
        y+=h;h*=1.45;k+=1
def goalf(c,cx,gy,k,rip=None,ra=0,w=3.66,h=2.44):
    """goal seen from the front; k = px per metre. rip=(x,z) metres where the net bulges"""
    P=lambda x,z:(cx+x*k,gy-z*k)
    rect(c,cx-w*k,gy-h*k,2*w*k,h*k,INK,.45)
    def N(x,z):
        if rip and ra>0:
            dx,dz=x-rip[0],z-rip[1];b=ra*.35*math.exp(-(dx*dx+dz*dz)/.35);x-=dx*b*1.6;z-=dz*b*1.6
        return P(x,z)
    n=26;m=9
    for i in range(n+1):line(c,[N(-w+2*w*i/n,h*j/18) for j in range(19)],max(2,.014*k),WH,.33)
    for j in range(m+1):line(c,[N(-w+2*w*i/52,h*j/m) for i in range(53)],max(2,.014*k),WH,.33)
    line(c,[P(-w,0),P(-w,h),P(w,h),P(w,0)],.13*k,WH,cap=0)
    rect(c,-50,gy-3,W+100,.07*k,WH,.9)
def shadow(c,x,y,r,a=.35):
    c.save();c.translate(x,y);c.scale(1,.22);disc(c,0,0,r,(0,0,.05),a);c.restore()
def keeper(c,x,y,s,dv=0,dr=1,face='smile',sh=COR,skin=SKN,sq=0,look=0,glo=MINT,hair=(.25,.12,.10),arms=0,sad=0,reach=1.75):
    """feet at x,y; s px per metre; dv 0 standing..1 full-stretch dive toward dr (+1 = viewer's right)"""
    e=dv*dv*(3-2*dv)
    hx=dr*e*reach;hz=.86-.06*sq+.42*math.sin(math.pi*min(1,dv*1.0))*.8-.50*e;rot=dr*e*1.36
    shadow(c,x+hx*s,y,.5*s*(1+.6*e))
    c.save();c.translate(x+hx*s,y-hz*s);c.rotate(rot);c.scale(s,-s)
    ln=lambda P,w,col:line(c,P,w,col)
    drk=mix(sh,INK,.65)
    for m in(-1,1):
        tr=(m==dr);ft=(m*(.27+.05*sq),-.80+.06*sq);kn=(m*(.22+.06*sq),-.42)
        if e>0:
            ft=(ft[0]*(1-e)+(m*.13-(dr*.30 if tr else 0))*e,ft[1]*(1-e)+(-.62 if tr else -.92)*e);kn=(kn[0]*(1-e)+(m*.13+(dr*.12 if tr else 0))*e,kn[1]*(1-e)+(-.34 if tr else -.46)*e)
        ln([(m*.13,-.02),kn],.20,drk);ln([kn,ft],.16,sh if 0 else drk);ln([ft,(ft[0]+m*.10,ft[1]-.01)],.13,WH)
    rr(c,-.30,-.10,.60,.74,.18);c.set_source_rgb(*sh);c.fill()
    rect(c,-.30,.20,.60,.09,WH,.85)
    u=max(e,arms)
    for m in(-1,1):
        S0=(m*.26,.52);EL=(m*(.56*(1-u)+.36*u),.24*(1-u)+.92*u);HA=(m*(.68*(1-u)+.20*u),.50*(1-u)+1.34*u)
        if sad:EL=(m*.42,.20);HA=(m*.40,-.12)
        ln([S0,EL,HA],.15,sh);disc(c,HA[0],HA[1],.145,glo)
        for q in(-1,0,1):
            a=math.atan2(HA[1]-EL[1],HA[0]-EL[0])+q*.5;ln([HA,(HA[0]+.19*math.cos(a),HA[1]+.19*math.sin(a))],.085,glo)
    ln([(0,.60),(0,.76)],.16,skin)
    disc(c,0,.94,.245,skin)
    c.new_path();c.arc(0,.97,.25,.12,math.pi-.12);c.close_path();c.set_source_rgb(*hair);c.fill()
    for m in(-1,1):
        disc(c,m*.095+look*.02,.93,.075,WH);disc(c,m*.095+look*.045,.925,.042,INK)
        if sad:ln([(m*.04,1.06),(m*.16,1.02)],.03,INK)
    c.set_line_width(.032);c.set_line_cap(1);c.set_source_rgb(*INK);c.new_path()
    if face=='smile':c.arc_negative(0,.86,.09,-.35,math.pi+.35);c.stroke()
    elif face=='o':c.arc(0,.81,.045,0,7);c.fill()
    elif face=='flat':c.move_to(-.07,.81);c.line_to(.07,.81);c.stroke()
    else:c.arc(0,.76,.075,.4,math.pi-.4);c.stroke()
    c.restore()
def taker(c,x,y,s,run=0,kick=0,sh=(1,.62,.15),skin=SKN,hair=(.28,.15,.08),amp=1):
    """player from behind. kick 0..1 swings the right leg through"""
    shadow(c,x,y,.45*s);c.save();c.translate(x,y-.88*s-abs(math.sin(run))*.05*s*amp);c.rotate(.05);c.scale(s,-s)
    ln=lambda P,w,col:line(c,P,w,col);drk=mix(sh,INK,.7);q=math.sin(run)*amp
    for m in(-1,1):
        lift=max(0,q*m);k=kick if m>0 else 0
        kn=(m*.17,-.40+.12*lift+.18*k);ft=(m*.19-(.12*k),-.82+.34*lift+.42*k)
        ln([(m*.13,-.02),kn],.20,drk);ln([kn,ft],.15,skin);ln([(kn[0]*.5+ft[0]*.5,kn[1]*.5+ft[1]*.5),ft],.16,WH);ln([ft,(ft[0]+m*.05,ft[1]-.02)],.14,INK)
    rr(c,-.29,-.10,.58,.74,.17);c.set_source_rgb(*sh);c.fill()
    for m in(-1,1):
        z=-m*q*.16;ln([(m*.25,.52),(m*.44,.24+z*.5),(m*.40,.02+z)],.13,skin);ln([(m*.25,.52),(m*.37,.35+z*.3)],.17,sh)
    ln([(0,.60),(0,.74)],.15,skin);disc(c,0,.93,.235,hair);disc(c,-.235,.90,.05,skin);disc(c,.235,.90,.05,skin)
    c.restore()
def fb(c,x,y,r,spin=0,sh=None):
    if r<=.5:return
    if sh:shadow(c,x,sh,r*1.1)
    sprite(c,SP[int(spin/(2*math.pi)*40)%40],x,y,r)
def bubble(c,s,x,y,sz,o,col=WH,tc=INK,tail=0,tilt=0):
    if o<=0:return
    c.save();c.translate(x,y);c.scale(o,o);c.rotate(tilt);c.select_font_face('Archivo Black');c.set_font_size(sz);w=c.text_extents(s)[4]
    if tail:poly(c,[(tail*20-22,sz*.4),(tail*20+22,sz*.4),(tail*70,sz*1.35)],col)
    rr(c,-w/2-34,-sz*.95,w+68,sz*1.65,sz*.6);c.set_source_rgb(*col);c.fill();text(c,s,0,sz*.25,sz,tc);c.restore()
def poly(c,P,col,a=1):
    c.new_path()
    for q in P:c.line_to(*q)
    c.close_path();c.set_source_rgba(*col,a);c.fill()
