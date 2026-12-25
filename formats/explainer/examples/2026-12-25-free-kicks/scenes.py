from lib import *
def tmap(K):
    tt=np.arange(K[0][0]-1,K[-1][0]+4,1/60);v=np.interp(tt,[a for a,_ in K],[b for _,b in K]);w=np.hanning(25);w/=w.sum()
    s=np.convolve(np.pad(v,12,'edge'),w,'valid');return lambda t:float(np.interp(t,tt,s))
def flight(c,t,y,hit,kick=None,labels=None):
    x,yy,z=pos(y);sh=max(0,1-(t-hit)/.35)*14 if t>hit else 0
    f=min(y,35);cam=Cam(.35+.5*pos(f)[0],-7+.5*f)
    c.save();c.translate(sh*math.sin(t*90),sh*math.cos(t*77));world(c,cam,t)
    inn=y>35;nh=ez(t,hit+.12,.15)*(1-.6*ez(t,hit+.3,.6))
    g=[]
    goal(c,cam,nh,x)
    fig(c,cam,.2,34.4,(.95,.75,.1) if 0 else (.2,.75,.5),(.1,.12,.16),SK[0],arms='up',lean=.1*ez(t,hit-.5,.5),sock=(.1,.12,.16))
    if labels:labels(c,cam,y)
    tr=[pos(q) for q in np.arange(max(0,y-26),min(y,35)+.01,.35)]
    if inn:tr+=[pos(q) for q in np.arange(35.1,y,.2)]
    front=y<9.15
    if not front:flyball(c,cam,x,yy,z,t*22,tr)
    wall(c,cam,t)
    if front:flyball(c,cam,x,yy,z,t*22 if y>0 else 0,tr)
    if kick:kick(c,cam)
    c.restore();return cam
def ghost(c,cam,y,a,lab=True):
    P=[cam.p(math.tan(TH)*q,q,.02) for q in np.arange(max(1,cam.a[1]+1.5),40,.5)];line(c,P,9,RED,a,[26,22],0)
def flash(c,t,a):
    u=1-cl((t-a)/.18)
    if t>=a and u>0:c.set_source_rgba(1,1,1,.6*u);c.paint()
hook0=T[1]+1.35
M0=tmap([(0,1.),(.6,5),(T[1]-.05,21),(hook0,35),(hook0+.35,36.7),(9,36.7)])
def s_hook(c,t):
    y=min(M0(t),36.75)
    def lb(c,cam,y):ghost(c,cam,y,.9*ez(t,.5,.3)*(1-ez(t,T[1],.3)))
    flight(c,t,y,hook0,labels=lb);flash(c,t,hook0)
    text(c,'HEADING WIDE',540,300,88,RED,out=20,sc=pop(t,.35,.3)*(1-ez(t,T[1]-.05,.12)))
    text(c,'GOAL!',540,320,180,YEL,out=28,sc=pop(t,hook0+.05,.3)*(1-ez(t,E[1]-.42,.12)))
    text(c,'HOW?',540,340,220,WH,out=30,sc=pop(t,E[1]-.32,.3))
def s_strike(c,t):
    b=T[3]-.12
    if t<b:
        k=T[2]+1.05;u=max(0,t-k);yb=1120-1500*u;grass(c)
        line(c,[(540,1120),(540,-20)],7,WH,.35,[20,20],0)
        if u>0:line(c,[(540,1120),(540,yb)],26,YEL,.6)
        by=1120+150*1.05+ (260*(1-ez(t,k-.5,.5))) ;boot(c,540,by+(-60*ez(t,k,.12)),150)
        topball(c,540,yb,120,0)
        text(c,'DEAD CENTRE',540,300,96,WH,out=20,sc=pop(t,T[2]+.1));text(c,'= straight',540,410,72,YEL,out=16,sc=pop(t,k+.1))
        flash(c,t,k)
    else:
        k=T[3]+.95;u=max(0,t-k);grass(c);R=900
        def Q(u):
            s=640*u;a=.36-s/R*.95;x=520+sum(math.sin(.36-q/R*.95) for q in np.arange(0,s,12))*12;y=1080-sum(math.cos(.36-q/R*.95) for q in np.arange(0,s,12))*12;return x,y
        X,Y=Q(u)
        line(c,[(520,1080),(520+1200*math.sin(.36),1080-1200*math.cos(.36))],7,WH,.35,[20,20],0)
        if u>0:line(c,[Q(q) for q in np.arange(0,u+.001,.04)]+[(X,Y)],26,YEL,.6)
        d=1-ez(t,k-.5,.5);boot(c,635+70*d,1255+250*d-60*ez(t,k,.12),150,-.12,right=True)
        sp=u*13;topball(c,X,Y,120,sp)
        if t<k:
            c.arc(520+82,1080+82,20,0,7);c.set_source_rgb(*YEL);c.fill()
        if u>.05:
            for o in(0,math.pi):
                c.save();c.translate(X,Y);c.rotate(-sp*.6+o);c.arc_negative(0,0,165,0,-1.7);c.set_line_width(15);c.set_source_rgba(*CY,.95);c.stroke()
                a=-1.7;c.translate(165*math.cos(a),165*math.sin(a));c.rotate(a);c.move_to(-34,8);c.line_to(34,8);c.line_to(0,-40);c.close_path();c.fill();c.restore()
        text(c,'OFF TO ONE SIDE',540,300,88,WH,out=20,sc=pop(t,T[3]+.1));text(c,'= spin!',540,410,84,CY,out=16,sc=pop(t,k+.1));flash(c,t,k)
# --- streamlines round a ball spinning anticlockwise, air coming down the frame
BR=1.
def vel(x,y):
    r2=x*x+y*y;r=math.sqrt(r2);u=-(-2*x*y/r2/r2);v=-(1-(y*y-x*x)/r2/r2)  # up = +y
    G=1.15*(1 if y<0 else math.exp(-y*.55));u+=-G*y/r2;v+=G*x/r2
    return u,v
def stream(x0):
    x,y=x0,5.2;P=[(x,y)];
    for i in range(1500):
        u,v=vel(x,y);m=.012;x+=u*m;y+=v*m
        r=math.hypot(x,y)
        if r<1.04:x*=1.04/r;y*=1.04/r
        if i%2==0:P.append((x,y))
        if y<-6 or abs(x)>5:break
    return np.array(P)
ST=[stream(x) for x in np.linspace(-2.6,4.4,27)]
def s_mag(c,t):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,.03,.08,.2);g.add_color_stop_rgb(1,.02,.04,.1);c.set_source(g);c.paint()
    psh=ez(t,T[8]-.05,.9);cx=540-130*psh;cy=880;R=185
    hl=ez(t,T[5],.3)*(1-ez(t,T[6]-.1,.25));hr=ez(t,T[6],.3)*(1-ez(t,T[7]-.1,.25));wk=ez(t,T[7]+.2,.5)
    for col,h,x in((CY,hl,0),(OR,hr,cx)):
        if h>0:
            g=C.LinearGradient(0,380,0,1420);[g.add_color_stop_rgba(o,*col,v*h) for o,v in((0,0),(.3,.2),(.7,.2),(1,0))];c.rectangle(x,380,cx if not x else W-cx,1040);c.set_source(g);c.fill()
    for j,P in enumerate(ST):
        n=len(P);mid=P[np.argmin(np.abs(P[:,1]))][0];side=CY if mid<0 else OR
        b=.5+.45*(hl if mid<0 else hr)
        line(c,[(cx+R*q[0],cy-R*q[1]) for q in P[::8]],3,side,.16)
        for q in range(5):
            i=int(((t*88+q*n/5+j*47)%n));k=max(0,i-26);seg=P[k:i+1:3]
            if len(seg)>1:
                w=wk*cl(-P[i][1]-.6);col=tuple(side[z]*(1-w)+YEL[z]*w for z in range(3));line(c,[(cx+R*a,cy-R*d) for a,d in seg],8+3*w,col,min(1,b+.45*w))
    c.arc(cx,cy,R*1.16,0,7);c.set_source_rgba(.6,.8,1,.14);c.fill()
    topball(c,cx,cy,R,t*5.2)
    for s,h,col in((-1,max(hl,.25),CY),(1,max(hr,.25),OR)):
        # surface direction, anticlockwise: left goes down, right goes up
        c.save();c.set_line_width(20);c.set_source_rgba(*col,h);a0,a1=(math.pi+.55,math.pi-.45) if s<0 else (.55,-.45)
        c.arc_negative(cx,cy,R+44,a0,a1);c.stroke();c.translate(cx+(R+44)*math.cos(a1),cy+(R+44)*math.sin(a1));c.rotate(a1);c.move_to(-42,6);c.line_to(42,6);c.line_to(0,-50);c.close_path();c.fill();c.restore()
    al=1-ez(t,T[5]-.2,.2)
    text(c,'AIR RUSHING PAST',540,440,58,WH,al*ez(t,T[4]+.2),out=12)
    for x in(300,540,780):arrow(c,x,480,x,480+110*al*ez(t,T[4]+.2),20,WH,.9*al)
    text(c,'WITH THE AIR',540,330,92,CY,out=18,sc=pop(t,T[5]+.9)*(1-ez(t,T[6]-.15,.15)))
    text(c,'AGAINST THE AIR',540,330,92,OR,out=18,sc=pop(t,T[6]+.5)*(1-ez(t,T[7]-.1,.15)))
    a=ez(t,T[7]+.7,.5);arrow(c,cx+60,cy+290,cx+60+330*a,cy+390,34,YEL,a)
    text(c,'AIR GOES RIGHT',540,330,92,YEL,out=18,sc=pop(t,T[7]+.6)*(1-ez(t,T[8]-.1,.15)))
    a=ez(t,T[8]+.2,.5);arrow(c,cx-R-20,cy,cx-R-20-190*a,cy,60,WH,a)
    text(c,'BALL GOES LEFT',540,330,92,WH,out=18,sc=pop(t,T[8]+.3)*(1-ez(t,T[9]-.1,.15)))
    text(c,'THE MAGNUS',540,300,112,YEL,out=22,sc=pop(t,T[9]+.35));text(c,'EFFECT',540,420,112,YEL,out=22,sc=pop(t,T[9]+.6))
hit=T[15]+1.95
M1=tmap([(T[13]-.35,0.),(T[13]+1.1,9.5),(T[14],19),(T[15]+.1,26),(hit,35),(hit+.4,36.7),(hit+9,36.7)])
BRZ=((1,.85,.1),(.1,.3,.75),(.4,.26,.18))
def kicker(c,cam,x,y,run=0):fig(c,cam,x,y,*BRZ,back=True,arms='down',run=run)
def s_carlos(c,t):
    if t<T[12]-.1:
        q=ez(t,T[10]-.2,4.8);cam=Cam(.1,-9.2+1.9*q,2.2+.5*(1-q));world(c,cam,t);goal(c,cam);fig(c,cam,.2,34.4,(.2,.75,.5),(.1,.12,.16),SK[0],arms='up',sock=(.1,.12,.16));wall(c,cam,t)
        a=ez(t,T[11]+1.0,.8)
        if a>0:
            line(c,[cam.p(1.2,.3),cam.p(1.2,.3+34.7*a)],12,YEL,1,[30,16],0)
            text(c,'35 m',860,1090,120,YEL,out=22,sc=pop(t,T[11]+1.1))
        flyball(c,cam,0,0,.11,0);kicker(c,cam,-.95,-.5)
        o=1-ez(t,T[11]-.15,.2)
        text(c,'1997',540,300,210,YEL,out=30,sc=pop(t,T[10]+1.5)*o)
        text(c,'FRANCE v BRAZIL',540,420,80,WH,out=18,sc=pop(t,T[10]+2.9)*o)
        text(c,'ROBERTO CARLOS',540,320,90,YEL,out=22,sc=pop(t,T[11]+.05))
    elif t<T[13]-.35:
        k=T[12]+2.05;u=max(0,t-k);grass(c);d=1-ez(t,k-.9,.9)
        a=TH;X,Y=500+math.sin(a)*1500*u,980-math.cos(a)*1500*u
        z=1.25;c.save();c.translate(540,980);c.scale(z,z);c.translate(-540,-980)
        line(c,[(500,980),(500+math.sin(a)*1100,980-math.cos(a)*1100)],7,WH,.35,[20,20],0)
        # left foot, toe turned in: the outer (left) edge meets the ball's right side
        boot(c,672+90*d-40*ez(t,k,.15),1105+260*d-80*ez(t,k,.15),150,.35);topball(c,X,Y,120,u*16)
        g=ez(t,T[12]+1.2,.3)
        if t<k:c.arc(500+88,980+72,17+5*math.sin(t*14),0,7);c.set_source_rgba(*YEL,g);c.fill()
        c.restore();text(c,'OUTSIDE OF',540,290,100,WH,out=20,sc=pop(t,T[12]+1.0));text(c,'THE LEFT FOOT',540,400,100,YEL,out=20,sc=pop(t,T[12]+1.3));flash(c,t,k)
    else:
        y=min(M1(t),36.75)
        def lb(c,cam,y):ghost(c,cam,y,.9*ez(t,T[13]+.8,.4))
        def kk(c,cam):kicker(c,cam,-.75,.1,run=1.2)
        cam=flight(c,t,y,hit,kk,lb);flash(c,t,hit)
        text(c,'PAST THE WALL',540,300,96,WH,out=20,sc=pop(t,T[13]+.35)*(1-ez(t,T[13]+1.45,.12)))
        text(c,'HEADING WIDE',540,300,96,RED,out=20,sc=pop(t,T[13]+1.6)*(1-ez(t,T[14]-.05,.12)))
        o=pop(t,T[14]+.05)*(1-ez(t,T[15],.15))
        if o>0:
            X,Y=cam.p(.2,34.4,1);c.arc(X,Y,85*o,0,7);c.set_line_width(9);c.set_source_rgb(*YEL);c.stroke();text(c,'BARELY MOVED',540,300,96,YEL,out=20,sc=o)
        text(c,'SWINGS BACK',540,300,100,CY,out=20,sc=pop(t,T[15]+.3)*(1-ez(t,hit-.12,.12)))
        text(c,'OFF THE POST!',540,300,112,YEL,out=22,sc=pop(t,hit+.02,.25))
LONG=sim(TH,CW,330)
def s_spiral(c,t):
    zo=ez(t,T[18]+.2,1.7);k=30*(1-zo)+7.2*zo;ox=(430*(1-zo)+675*zo);oy=1350*(1-zo)+1130*zo
    P=lambda x,y:(ox+x*k,oy-y*k)
    c.set_source_rgb(.08,.36,.17);c.paint()
    for i in range(-30,60,2):
        a,b=P(0,i*5.5+3),P(0,i*5.5+8.5)
        if b[1]<H and a[1]>0:c.rectangle(0,b[1],W,a[1]-b[1])
    c.set_source_rgb(.1,.42,.2);c.fill()
    def box(x0,y0,x1,y1):
        a,b=P(x0,y0),P(x1,y1);c.rectangle(a[0],b[1],b[0]-a[0],a[1]-b[1]);c.set_line_width(5);c.set_source_rgba(1,1,1,.7);c.stroke()
    box(-20.16,18.5,20.16,35);box(-9.16,29.5,9.16,35);line(c,[P(-34,35),P(34,35)],5,WH,.7)
    a,b=P(-3.66,37.2),P(3.66,35);c.rectangle(a[0],a[1],b[0]-a[0],b[1]-a[1]);c.set_source_rgba(1,1,1,.35);c.fill();line(c,[P(-3.66,35),P(-3.66,37.2),P(3.66,37.2),P(3.66,35)],8,WH)
    for x in(-1.25,-.62,.02):c.arc(*P(x,9.15),max(5,.33*k),0,7);c.set_source_rgb(.2,.35,.9);c.fill()
    c.arc(*P(.2,34.4),max(5,.35*k),0,7);c.set_source_rgb(.2,.8,.5);c.fill()
    d=T[17]+1.9;u=cl((t-T[16]-.9)/(d-T[16]-.9));s=35.6*(1-(1-u)**1.25)
    line(c,[P(0,0),P(math.tan(TH)*50,50)],6,RED,.85*(1-zo),[18,16],0)
    n=int(s/.05);Q=LONG[:max(2,n)]
    for i in range(0,len(Q)-1,14):
        q=(Q[i][2]-24)/14;col=tuple(cl(CY[j]*(1-q)+YEL[j]*q) for j in range(3));line(c,[P(e[0],e[1]) for e in Q[i:i+16:5]],14,col)
    if zo>0:
        s2=35.6+294*ez(t,T[18]+.6,2.2);m=int(s2/.05);line(c,[P(e[0],e[1]) for e in LONG[710:m:12]],9,CY,.95,[22,14],0);bx=LONG[min(m,len(LONG)-1)]
    else:bx=Q[-1]
    topball(c,*P(bx[0],bx[1]),30,t*18)
    fa=1-ez(t,T[18]-.1,.3)
    if fa>0:
        v=bx[2]
        for yy,lab,val,col in((1030,'SPEED',v/38,YEL),(1160,'SPIN',1-.03*u,CY)):
            text(c,lab,700,yy-14,44,WH,fa,al='l',out=8);rr(c,700,yy,280,34,17);c.set_source_rgba(0,0,0,.5*fa);c.fill();rr(c,700,yy,280*val,34,17);c.set_source_rgba(*col,fa);c.fill()
    text(c,'WHY SO LATE?',540,250,100,WH,out=20,sc=pop(t,T[16]+.05)*(1-ez(t,T[17]-.1,.15)))
    text(c,'TIGHTER & TIGHTER',540,250,82,CY,out=18,sc=pop(t,T[17]+.9)*(1-ez(t,T[18]-.05,.15)))
    text(c,"IT'S A SPIRAL",540,250,110,YEL,out=22,sc=pop(t,T[18]+1.6));text(c,'if nothing got in the way',540,325,42,WH,ez(t,T[18]+1.9),font='Inter ExtraBold',out=10)
def s_end(c,t):
    q=(t-T[19])/4;cam=Cam(2.1,12+3.5*q);world(c,cam,t);goal(c,cam,.15,2.4);fig(c,cam,-.3,34.5,(.2,.75,.5),(.1,.12,.16),SK[0],arms='down',sock=(.1,.12,.16))
    flyball(c,cam,2.3,36.6,.11,0)
    m=T[19]+1.35
    text(c,'NOT A FLUKE',540,300,120,WH,out=22,sc=pop(t,T[19]+.35));text(c,'PHYSICS',540,450,170,YEL,out=28,sc=pop(t,m+.35))
    text(c,'Could you score it?',540,1270,70,WH,out=14,sc=pop(t,E[19]-.9),font='Archivo Black')
B=[0,T[2]-.12,T[4]-.12,T[10]-.12,T[16]-.12,T[19]-.12,E[19]+.75]
SC=[s_hook,s_strike,s_mag,s_carlos,s_spiral,s_end]
def frame(t,surf):
    c=C.Context(surf);c.scale(S,S);i=max(j for j in range(6) if t>=B[j]);c.save();SC[i](c,t);c.restore();caption(c,t)
def png(t,fn):
    s=C.ImageSurface(C.FORMAT_ARGB32,W*S,H*S);frame(t,s);s.write_to_png(fn);return s
if __name__=='__main__':
    import sys,time,subprocess
    print(B,CW,VZ,F[:,0].max(),hit)
    ts=[.7,hook0-.4,E[1]-.1,T[2]+.6,T[6]+1.2,T[7]+1.8,T[9]+1.2,T[11]+2.2,T[12]+2.2,T[13]+.2,T[13]+.9,T[15]+.9,hit+.3,T[16]+2.5,T[18]+1.2,E[19]-.3]
    im=[]
    for i,t in enumerate(ts):
        a=time.time();s=C.ImageSurface(C.FORMAT_ARGB32,W*S,H*S);frame(t,s);print(round(time.time()-a,2),end=' ')
        im.append(cv2.resize(np.frombuffer(s.get_data(),np.uint8).reshape(H*S,W*S,4)[...,:3],(480,853),interpolation=cv2.INTER_AREA))
    for k in range(2):cv2.imwrite(f'sheet{k}.jpg',np.vstack([np.hstack(im[k*8:k*8+4]),np.hstack(im[k*8+4:k*8+8])]))
