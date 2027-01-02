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
KEY={'OVER','BAR.','MIDDLE','UNDER','IT!','WHAT?','BALANCE','POINT,','POINT','CENTRE','MASS.','BELLY','BUTTON.','BANANA,','OUTSIDE','THIN','AIR!','BACKWARDS,','CURLING','HEAD','FIRST.','BACK.','LEGS.','ONE','BIT','SNEAK','UNDERNEATH.','BRILLIANT,','LIFT.','SAME','HIGHER','BAR!','FACE','DOWN.','SOFT','FOAM.','1968,','BACKWARDS','GOLD!','28','40','COPYING','FOSBURY','FLOP.','MAT','DARE','BACKWARDS?'}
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
    wt=[sum(len(w)+(3 if w[-1] in '.,?!' else 1)+(8 if w=='1968,' else 0) for w in q) for q in ch];tt=i['t'];tot=sum(wt)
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





# ---- world for this episode: a 1960s screen-printed sports poster. Flat ink, bands, paper grain, slanted strips.
INK=(.15,.09,.17);CRE=(.97,.91,.79);ORG=(.93,.38,.15);MUS=(.97,.69,.17);TEAL=(.07,.47,.48);DTE=(.04,.29,.33);ROSE=(.84,.22,.35);SAND=(.86,.72,.48);SEP=(.47,.32,.22);SKY=(.55,.80,.78);GRN=(.45,.62,.30)
SHOE=(.95,.95,.92);SKA=(.55,.34,.22);SKB=(.94,.74,.57)
mix=lambda a,b,u:tuple(p*(1-u)+q*u for p,q in zip(a,b))
L=lambda a,b,u:a+(b-a)*u
TF='Anton'
def rect(c,x,y,w,h,col,a=1):c.rectangle(x,y,w,h);c.set_source_rgba(*col,a);c.fill()
def disc(c,x,y,r,col,a=1):c.new_path();c.arc(x,y,max(.001,r),0,7);c.set_source_rgba(*col,a);c.fill()
def oval(c,x,y,rx,ry,col,a=1):c.save();c.translate(x,y);c.scale(rx,ry);disc(c,0,0,1,col,a);c.restore()
def rrect(c,x,y,w,h,r,col,a=1):rr(c,x,y,w,h,r);c.set_source_rgba(*col,a);c.fill()
def poly(c,P,col,a=1):
    c.new_path()
    for q in P:c.line_to(*q)
    c.close_path();c.set_source_rgba(*col,a);c.fill()
def bands(c,cols,cx,cy,w,t,sp=26):
    """rings of flat ink growing slowly out of (cx,cy)"""
    n=int(2300/w)+2;o=t*sp/w;k=int(o);f=o-k
    for i in range(n,-1,-1):disc(c,cx,cy,(i+f)*w,cols[(i-k)%len(cols)])
def rays(c,c1,c2,cx,cy,n,t):
    rect(c,0,0,W,H,c1)
    for i in range(n):
        z=i*2*math.pi/n+t*.08;d=math.pi/n;poly(c,[(cx,cy),(cx+2400*math.cos(z),cy+2400*math.sin(z)),(cx+2400*math.cos(z+d),cy+2400*math.sin(z+d))],c2)
_g=np.random.default_rng(7);_n=np.zeros((512,512,4),np.uint8);_q=_g.random((512,512));_q=cv2.GaussianBlur(_q,(3,3),.8);_hi=_q>.68;_lo=_q<.32
_n[_hi]=(20,20,20,20);_n[_lo]=(0,0,0,16);GR=C.ImageSurface.create_for_data(bytearray(_n.tobytes()),C.FORMAT_ARGB32,512,512,2048)
def grain(c):
    p=C.SurfacePattern(GR);p.set_extend(C.EXTEND_REPEAT);c.save();c.scale(1/S,1/S);c.set_source(p);c.paint();c.restore()
def tag(c,s,y,o,bg=INK,col=CRE,sz=120,x=540,mw=940,rot=-.035):
    """slanted strip of cut paper"""
    if o<=.01:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(o,o);c.select_font_face(TF,0,1);c.set_font_size(sz);w=c.text_extents(s)[4]+sz*.75;k=min(1,mw/w);c.scale(k,k);h=sz*1.42
    for d,q in((14,MUS if bg!=MUS else INK),(0,bg)):poly(c,[(-w/2+d+12,-h*.72+d),(w/2+d+14,-h*.72+d-6),(w/2+d-12,h*.28+d),(-w/2+d-14,h*.28+d+6)],q)
    text(c,s,0,0,sz,col,font=TF);c.restore()
def dot(c,x,y,r,t=0,o=1):
    """centre-of-mass symbol: a quartered disc"""
    if o<=.01:return
    r*=o;p=1+.06*math.sin(t*8);disc(c,x,y,r*1.75*p,(1,.95,.45),.35);disc(c,x,y,r*1.22,CRE);disc(c,x,y,r,INK)
    for k in(0,2):c.new_path();c.move_to(x,y);c.arc(x,y,r,k*math.pi/2,(k+1)*math.pi/2);c.close_path();c.set_source_rgb(1,.85,.05);c.fill()
# ---- the jumper: a jointed figure with real body-part weights, so the dot is always in the right place. Metres, y up, angles in degrees.
SEG=dict(t1=.19,t2=.19,t3=.17,nk=.19,th=.45,sh=.47,ua=.29,fa=.28)
MS=dict(t1=.17,t2=.17,t3=.17,hd=.08,th=.10,sh=.06,ua=.03,fa=.02)
KEYS=('t1','t2','t3','nk','thA','shA','thB','shB','uaA','faA','uaB','faB','fc')   # A = near side; fc = which way he faces (+1 = left of spine)
def P_(**k):return k
def lerp(p,q,u):return {k:L(p[k],q[k],u) for k in KEYS}
STAND=P_(t1=90,t2=90,t3=90,nk=90,thA=-86,shA=-89,thB=-95,shB=-92,uaA=-80,faA=-68,uaB=-102,faB=-90,fc=-1)
def joints(p):
    v=lambda a,l:np.array([math.cos(math.radians(a)),math.sin(math.radians(a))])*l
    J={};J['hip']=np.zeros(2);J['w1']=v(p['t1'],SEG['t1']);J['w2']=J['w1']+v(p['t2'],SEG['t2']);J['nek']=J['w2']+v(p['t3'],SEG['t3']);J['hd']=J['nek']+v(p['nk'],SEG['nk'])
    for s in'AB':
        J['kn'+s]=v(p['th'+s],SEG['th']);J['ft'+s]=J['kn'+s]+v(p['sh'+s],SEG['sh']);sh=J['w2']+(J['nek']-J['w2'])*.75;J['so']=sh;J['el'+s]=sh+v(p['ua'+s],SEG['ua']);J['ha'+s]=J['el'+s]+v(p['fa'+s],SEG['fa'])
    m=[(MS['t1'],J['w1']/2),(MS['t2'],(J['w1']+J['w2'])/2),(MS['t3'],(J['w2']+J['nek'])/2),(MS['hd'],J['hd'])]
    for s in'AB':m+=[(MS['th'],J['kn'+s]/2),(MS['sh'],(J['kn'+s]+J['ft'+s])/2),(MS['ua'],(sh+J['el'+s])/2),(MS['fa'],(J['el'+s]+J['ha'+s])/2)]
    J['com']=sum(a*b for a,b in m)/sum(a for a,b in m);return J
def man(c,X,Y,k,p,at='com',vest=TEAL,shorts=ORG,sk=SKA,hair=INK,ghost=None,smile=True,sil=None):
    """draw with the joint called `at` at pixel (X,Y), k px per metre. ghost = flat colour and alpha"""
    J=joints(p);o=J[at];q={n:(X+(v[0]-o[0])*k,Y-(v[1]-o[1])*k) for n,v in J.items()}
    if ghost:c.push_group();vest=shorts=sk=hair=ghost[0]
    sh=lambda col,u:col if ghost else mix(col,INK,u)
    def limb(s,u):
        line(c,[q['hip'],q['kn'+s]],.138*k,sh(sk,u));line(c,[q['kn'+s],q['ft'+s]],.115*k,sh(sk,u))
        a,b=q['hip'],q['kn'+s];line(c,[a,(L(a[0],b[0],.42),L(a[1],b[1],.42))],.185*k,sh(shorts,u),cap=0)
        kx,fx=np.array(q['kn'+s]),np.array(q['ft'+s]);d=(fx-kx)/max(1,np.linalg.norm(fx-kx));n=np.array([d[1],-d[0]])*(-p['fc'])
        fx=fx+d*.02*k;line(c,[tuple(fx-n*.015*k),tuple(fx+n*.13*k)],.10*k,sh(SHOE if not ghost else ghost[0],u));disc(c,*(fx-d*.03*k),.066*k,sh(SHOE if not ghost else ghost[0],u))
    def arm(s,u):line(c,[q['so'],q['el'+s],q['ha'+s]],.088*k,sh(sk,u));disc(c,*q['ha'+s],.058*k,sh(sk,u))
    arm('B',.28);limb('B',.25)
    hx,hy=q['hd'];d=np.array([hx-q['nek'][0],hy-q['nek'][1]]);d/=max(1e-6,np.linalg.norm(d));f=np.array([d[1],-d[0]])*p['fc']   # f = where the nose points
    line(c,[q['nek'],q['hd']],.10*k,sh(sk,.12))
    line(c,[q['hip'],q['w1'],q['w2'],tuple(np.array(q['nek'])*.8+np.array(q['w2'])*.2)],.265*k,vest)
    disc(c,*q['hip'],.118*k,shorts)
    if not ghost:
        m=np.array(q['w2']);c.save();c.translate(*m);c.rotate(math.atan2(d[1],d[0])*0+math.atan2(q['nek'][1]-q['w1'][1],q['nek'][0]-q['w1'][0])+math.pi/2);rrect(c,-.075*k,-.07*k,.15*k,.14*k,.02*k,CRE);text(c,'7',0,.05*k,.13*k,INK,font=TF);c.restore()
    limb('A',0);disc(c,*q['hip'],.10*k,shorts)
    R=.135*k;h=np.array([hx,hy]);disc(c,*(h-f*.035*k+d*.035*k),R*1.06,hair);disc(c,*(h+f*.012*k-d*.012*k),R*.93,sk)
    if not ghost:
        b=h-f*.02*k+d*.10*k;line(c,[tuple(b-f*.10*k),tuple(b+f*.12*k-d*.02*k)],.04*k,MUS)      # headband
        for g in(.085,.035):
            e=h+f*g*k+d*.02*k;disc(c,*e,.021*k,INK)
        disc(c,*(h+f*.135*k-d*.012*k),.025*k,sk)
        a=math.atan2(f[1],f[0]);mo=h+f*.065*k-d*.055*k
        c.new_path();c.set_line_width(.016*k);c.set_line_cap(1);c.set_source_rgb(*INK);z=math.atan2(-d[1],-d[0])
        if smile:c.arc(*(mo+d*.012*k),.035*k,z-1.1,z+1.1);c.stroke()
        else:c.arc(*(mo-d*.01*k),.026*k,0,7);c.fill()
    arm('A',.10)
    if ghost:c.pop_group_to_source();c.paint_with_alpha(ghost[1])
    return q
# ---- the flop. The body threads over a smooth hill round the bar; the weight itself rises and falls like any thrown object.
AA,RR=92,.33
def hill(s):return -AA*math.tanh(s/RR)
def snake(s0):
    g=lambda o:hill(s0+o);a=g(-.22)+180;b=g(-.68)+180
    return P_(t1=g(.09),t2=g(.28),t3=g(.46),nk=g(.66),thA=a+2,shA=b+8,thB=a-4,shB=b,uaA=g(.1)+172,faA=g(-.1)+176,uaB=g(.1)+190,faB=g(-.1)+186,fc=1)
_s=np.linspace(-3,3,1201);_th=np.radians([hill(x) for x in _s]);_hx=np.cumsum(np.cos(_th))*.005;_hy=np.cumsum(np.sin(_th))*.005;_hx-=_hx[600];_hy-=_hy[600]
BAR=2.05;CLR=.17                                                  # bar height; gap from bar to the middle of his body
def onhill(s0):return np.array([np.interp(s0,_s,_hx),np.interp(s0,_s,_hy)+BAR+CLR])
_c=[];
for x in np.linspace(-1.75,1.2,300):
    q=joints(snake(x));_c.append((x,*(onhill(x)+q['com'])))
_c=np.array(_c);_ap=int(_c[:,2].argmax());APX=_c[_ap];COMTOP=APX[2]
LAND=P_(t1=-12,t2=-8,t3=0,nk=28,thA=100,shA=72,thB=112,shB=84,uaA=212,faA=192,uaB=196,faB=184,fc=1)
TAKE=P_(t1=92,t2=90,t3=86,nk=88,thA=200,shA=278,thB=266,shB=268,uaA=70,faA=95,uaB=100,faB=100,fc=1)
H0=1.10;LH=.98
CP,CM,LS,LD=1.6,.5,.60,.36
XV=1.9                                                            # steady sideways speed, like any thrown object
def flight(u):
    """u 0..1 -> pose, x, y of the centre of mass (bar at x=0). Top at u=.5"""
    h=(u-.5)*2
    if h<=0:
        y=COMTOP-(COMTOP-H0)*h*h;i=np.interp(y,_c[:_ap+1,2],np.arange(_ap+1));r=[np.interp(i,np.arange(len(_c)),_c[:,j]) for j in range(3)]
        p=snake(r[0]+CM*h);p=lerp(TAKE,p,ez(u,.0,.34));return p,XV*h*.5,y
    y=COMTOP-(COMTOP-LH)*h*h
    i=min(len(_c)-1,np.interp(-y,-_c[_ap:,2],np.arange(_ap,len(_c))));s=np.interp(i,np.arange(len(_c)),_c[:,0]);x0=np.interp(i,np.arange(len(_c)),_c[:,1])
    p=lerp(snake(s+CP*h),LAND,ez(u,LS,LD));return p,XV*h*.5,y
def run(ph,lean=0):
    """running to the right; ph in strides"""
    z=ph*2*math.pi;a=math.sin(z);b=-a;k=lambda w:-90+38*math.sin(w);n=lambda w:k(w)-20-62*max(0,math.cos(w))
    return P_(t1=82-lean,t2=82-lean,t3=80-lean,nk=86-lean,thA=k(z),shA=n(z),thB=k(z+math.pi),shB=n(z+math.pi),uaA=-90-40*a,faA=-10-40*a,uaB=-90+40*a,faB=-10+40*a,fc=-1)
class V:
    """side view: bar end at px (x,y=ground), k px per metre"""
    def __init__(s,x,g,k):s.x,s.g,s.k=x,g,k
    def p(s,x,y):return s.x+x*s.k,s.g-y*s.k
DX,DY=.24,.11
def mat3(c,v,x0=.32,x1=2.75,h=.68,col=TEAL,sq=0):
    A=lambda x,y,s:v.p(x+s*DX,y+s*DY);h2=h-sq
    poly(c,[A(x0,0,-1),A(x1,0,-1),A(x1,h,-1),A(x0,h,-1)],mix(col,INK,.35));poly(c,[A(x0,h,-1),A(x1,h,-1),A(x1,h,1),A(x0,h,1)],mix(col,CRE,.18))
    poly(c,[A(x1,0,-1),A(x1,0,1),A(x1,h,1),A(x1,h,-1)],mix(col,INK,.5));a,b=A(x0,h*.5,-1),A(x1,h*.5,-1);line(c,[a,b],.02*v.k,mix(col,INK,.55))
def bar3(c,v,part,hb=BAR,col=ROSE):
    """part 'far' goes behind the jumper, 'near' in front"""
    k=v.k;s=1 if part=='far' else -1;e=v.p(s*DX,hb+s*DY);m=v.p(0,hb);f=v.p(s*DX,s*DY)
    line(c,[f,v.p(s*DX,hb+.25+s*DY)],.05*k,INK if s<0 else mix(INK,CRE,.25));oval(c,*f,.16*k,.05*k,INK if s<0 else mix(INK,CRE,.25))
    line(c,[m,e],.09*k,INK,cap=0);n=3
    for i in range(n):line(c,[(L(m[0],e[0],i/n),L(m[1],e[1],i/n)),(L(m[0],e[0],(i+1)/n),L(m[1],e[1],(i+1)/n))],.062*k,(col,CRE)[i%2] if s>0 else (col,CRE)[i%2],cap=0)
    if s<0:disc(c,*e,.036*k,col)
def compath(c,v,u0,u1,w=9,col=(1,.87,.1),a=1):
    P=[v.p(*flight(u)[1:]) for u in np.linspace(u0,u1,40)] if u1>u0+.01 else []
    line(c,P,w*2,INK,a);line(c,P,w,col,a,dash=[w*2.2,w*2.4])
def floor(c,g,col,col2=None):
    rect(c,0,g,W,H-g,col)
    if col2:
        for i in range(4):rect(c,0,g+60+i*i*26+i*50,W,10+i*4,col2)
