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
KEY={'LEFT.','RIGHT.','AGAIN!',"DIDN'T",'BEND','PUSHING','KNUCKLEBALL,','NO','SPIN.','MACHINE','TENTH','AIR','HUGS','PEELS','UNEVENLY,','SWAPPING.','SHOVE.','LEFT,','RIGHT,','SPEED','30','50','55.','50.','2010','JABULANI.','SMOOTHER,','SHOOTING!','LOVED','HATED','2014','BUMPS,','WOBBLY','SAVE','KEEPERS?'}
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
    wt=[sum(len(w)+(3 if w[-1] in '.,?!' else 1)+(6 if w in('2010','2014') else 5 if w=='55.' else 3 if w in('30','50','50.') else 0) for w in q) for q in ch];tt=i['t'];tot=sum(wt)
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



# ---- world for this episode: a sunny cut-paper poster, bold flat shapes with paper shadows
INK=(.13,.13,.24);PAPER=(.99,.95,.85);SKY=(.36,.74,.93);SKY2=(.46,.80,.95);TOM=(.95,.34,.24);MUS=(1,.76,.18);GRASS=(.35,.72,.34);GRASS2=(.41,.77,.39);TEAL=(.05,.55,.58);NAV=(.16,.24,.50);LAV=(.80,.76,.95);CREAM=PAPER;COR=TOM;KEEP=MUS;GRN=(.10,.60,.34);BAD=(.88,.16,.26);BLU=NAV;SK1=(.96,.76,.60);SK2=(.55,.35,.24);SK3=(.80,.57,.40)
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

def shadowed(c,f,dx=10,dy=14,a=.22):
    c.save();c.translate(dx,dy);c.push_group();f(INK);c.pop_group_to_source();c.paint_with_alpha(a);c.restore();f(None)
def pball(c,x,y,r,kind='trad',ang=0,mark=False):
    """trad = classic panels, smooth = nearly bare, bumpy = deep seams and dots"""
    if r<=0:return
    disc(c,x+r*.08,y+r*.12,r,INK,.22)
    if kind=='trad':topball(c,x,y,r,-ang)
    else:
        c.save();c.translate(x,y);c.rotate(ang);disc(c,0,0,r,(.98,.98,.96));c.new_path();c.arc(0,0,r,0,7);c.clip()
        if kind=='smooth':
            for q in range(3):
                c.save();c.rotate(q*2.094);c.new_path();c.arc(0,-r*1.25,r*.85,0,7);c.set_line_width(max(1,r*.018));c.set_source_rgba(.45,.48,.58,.8);c.stroke();c.restore()
        else:
            for i in range(-14,15):
                for j in range(-14,15):
                    X,Y=(i+.5*(j%2))*r*.085,j*r*.075
                    if X*X+Y*Y<r*r:disc(c,X,Y,r*.020,(.60,.64,.72))
            for q in range(6):
                c.save();c.rotate(q*1.0472);c.new_path();c.move_to(0,0);c.curve_to(r*.35,r*.25,r*.45,-r*.25,r*1.05,r*.05);c.set_line_width(r*.075);c.set_source_rgb(*(TEAL if q%2 else TOM));c.stroke_preserve();c.set_line_width(r*.03);c.set_source_rgb(*INK);c.stroke();c.restore()
        c.restore()
        g=C.RadialGradient(x-r*.35,y-r*.4,r*.1,x,y,r*1.02);g.add_color_stop_rgba(0,1,1,1,.5);g.add_color_stop_rgba(.5,1,1,1,0);g.add_color_stop_rgba(1,.1,.1,.3,.38)
        c.new_path();c.arc(x,y,r,0,7);c.set_source(g);c.fill()
    if mark:
        c.save();c.translate(x,y);c.rotate(ang);line(c,[(0,-r*.15),(0,-r*.92)],r*.12,TOM);c.restore()
    ring(c,x,y,r,max(2,r*.035),INK)
def bg(c,a,b,t,n=7):
    rect(c,0,0,W,H,a)
    for i in range(n):
        y=i*300+20*math.sin(t*.8+i);c.new_path();c.move_to(-10,y)
        for x in range(0,1101,60):c.line_to(x,y+34*math.sin(x/120+i*1.7+t*.5))
        c.line_to(1100,y+150);
        for x in range(1080,-61,-60):c.line_to(x,y+150+34*math.sin(x/120+i*1.7+t*.5))
        c.close_path();c.set_source_rgb(*b);c.fill()
def cloud(c,x,y,s):
    for dx,dy,r in((-60,0,46),(0,-24,62),(62,0,48),(0,16,50)):disc(c,x+dx*s,y+dy*s,r*s,WH,.95)
def tag(c,s,y,o,bgc=INK,col=WH,sz=88,x=540,mw=960,rot=0):
    """paper strip title with a drop shadow"""
    if o<=0:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(o,o);c.select_font_face('Archivo Black');c.set_font_size(sz);w=c.text_extents(s)[4]+80;k=min(1,mw/w);c.scale(k,k)
    rect(c,-w/2+10,-sz*1.0+14,w,sz*1.42,INK,.25);poly(c,[(-w/2,-sz),(w/2-8,-sz*1.03),(w/2,sz*.40),(-w/2+7,sz*.42)],bgc);text(c,s,0,sz*.07,sz,col);c.restore()
