from lib import *
def out(t,a,d=.14):return 1-ez(t,a-d,d)
STR=dict(sk=SK3,hair=(.12,.07,.06))
KP=dict(sk=SK1,hair=(.45,.22,.10))
def pitch(c,t,gy):
    rect(c,0,0,W,gy,SKY)
    for i in range(5):poly(c,[(540,gy),(i*270-140,-20),(i*270-5,-20)],SKY2)
    cloud(c,190+t*8,560,.9);cloud(c,860-t*6,460,1.1)
    for i in range(-1,12):                                   # paper stand
        rect(c,i*100,gy-110,92,110,(TOM,MUS,TEAL,LAV)[i%4])
        for k in range(2):disc(c,i*100+26+k*42,gy-112+5*math.sin(t*6+i+k),17,(SK1,SK2,SK3)[(i+k)%3])
    rect(c,0,gy-26,W,26,PAPER)
    n=9
    for i in range(n):                                        # stripes widening towards us
        a=(i/n)**1.8;b=((i+1)/n)**1.8;rect(c,0,gy+a*(H-gy),W,(b-a)*(H-gy)+1,GRASS if i%2 else GRASS2)
def net(c,o=1,bul=None):
    """goal seen from behind: we look out through the net"""
    x0,x1,y0,y1=40,1040,420,1385
    def f(x,y):
        if bul:
            bx,by,g=bul;d=math.exp(-((x-bx)**2+(y-by)**2)/26000);return x+(x-bx)*.25*g*d,y+(y-by)*.25*g*d
        return x,y
    for i in range(17):line(c,[f(x0+(x1-x0)*i/16,y0+(y1-y0)*j/24) for j in range(25)],4,WH,.55*o)
    for j in range(16):line(c,[f(x0+(x1-x0)*i/24,y0+(y1-y0)*j/15) for i in range(25)],4,WH,.55*o)
    line(c,[(x0,y1+10),(x0,y0),(x1,y0),(x1,y1+10)],34,INK,.25);line(c,[(x0,y1),(x0,y0),(x1,y0),(x1,y1)],26,WH)
KICK=.12;HIT=3.12
KN=[(KICK,345),(.55,420),(1.25,235),(2.02,850),(2.85,215),(HIT,235)]      # (time, x): the swerves land on the spoken words
def path(q):
    """ball seen coming at us at time q: x, y, radius"""
    q=cl(q,KICK,HIT);u=(q-KICK)/(HIT-KICK)
    for (t0,x0),(t1,x1) in zip(KN,KN[1:]):
        if q<=t1:break
    z=(q-t0)/(t1-t0);x=x0+(x1-x0)*z*z*(3-2*z);return x,L(1010,745,u)-90*math.sin(u*math.pi),L(20,140,u**1.8)
def s_hook(c,t):
    a,b,d=T[0:3];gy=930;pitch(c,t,gy)
    line(c,[(150,gy+70),(930,gy+70)],8,WH);line(c,[(150,gy+70),(20,gy+260)],10,WH);line(c,[(930,gy+70),(1060,gy+260)],10,WH)
    u=cl((t-KICK)/(HIT-KICK))
    kd=ez(t,KICK-.1,.12);man(c,310,1050,230,TOM,view='f',legs=((0,0),(.12*(1-ez(t,.5,.3)),.12*(1-ez(t,.5,.3)))),arms=(1.1,1.1) if t<HIT else (2.8,2.8+.2*math.sin(t*12)),**STR)
    x,y,r=path(t)
    kx=L(740,560+.55*(path(t-.28)[0]-560),ez(t,.5,.6));lean=-.35*cl((x-kx)/200,-1,1)
    if t>HIT:kx=L(kx,680,ez(t,HIT-.05,.35))
    P=[path(q)[:2] for q in np.linspace(KICK,cl(t,KICK,HIT),60)]
    c.save();c.translate(kx,1360);c.rotate(-lean*.5);man(c,0,0,560,MUS,view='b',num='1',arms=((2.3,1.2) if x<kx-30 else (1.2,2.3)) if u>.15 else (.9,.9),**KP);c.restore()
    if len(P)>2:
        for i in range(len(P)-1):line(c,P[i:i+2],5+15*(i/60),TOM)
    pball(c,x,y,r,'trad',.3)
    net(c,1,(x,y,1.0*ez(t,HIT-.02,.1)*(1-.5*ez(t,HIT+.2,.6))) if t>HIT-.05 else None)
    # word tags for the swerves, timed to the voice
    tag(c,'WOBBLE SHOT?!',330,(.86+.14*pop(t,-.1,.2))*out(t,1.0),INK,MUS,104)
    for s,tm,xx in(('LEFT!',1.02,270),('RIGHT!',1.68,810),('LEFT!',2.45,270)):tag(c,s,330,pop(t,tm,.2)*out(t,tm+.62 if tm<2.4 else HIT+.05),TOM if s=='LEFT!' else TEAL,WH,120,xx,460,-.05)
    tag(c,'GOAL!',330,pop(t,HIT)*out(t,b+.5),MUS,INK,150)
    tag(c,"HE DIDN'T BEND IT",330,pop(t,b+.55)*out(t,d),INK,WH,92)
    if t>d-.05:rect(c,0,0,W,H,NAV,.6*ez(t,d-.05,.2));text(c,"WHAT'S PUSHING",540,770,104,WH,out=24,sc=pop(t,d));text(c,'THE BALL?',540,930,158,MUS,out=30,sc=pop(t,d+.5)*(1+.03*math.sin(t*9)))
HM=T[4]+1.55
def s_spin(c,t):
    a,b=T[3],T[4]
    if t<b-.08:
        bg(c,(.98,.62,.28),(1,.67,.35),t);tag(c,'THE KNUCKLEBALL',330,pop(t,a+.45),INK,MUS,96)
        n=a+1.75;rect(c,95,500,890,400,PAPER);rect(c,95,940,890,400,PAPER)
        pball(c,330,700,140,'trad',t*9);
        for q in(0,math.pi):
            P=[(330+185*math.cos(q+t*5+i*.1),700+185*math.sin(q+t*5+i*.1)) for i in range(15)];line(c,P,14,TOM);
        text(c,'SPIN',735,690,96,INK);text(c,'BENDS ONE WAY',735,765,46,INK)
        o=pop(t,n);pball(c,330,1140,140*max(.6,1 if t>a+1 else pop(t,a+.9)),'trad',.3)
        text(c,'NO SPIN',735,1130,96,TOM,sc=o);text(c,'WOBBLES!',735+10*math.sin(t*20),1215,58,INK,sc=pop(t,n+.45))
        k=ez(t,n-.1,.25);line(c,[(200,570),(200+260*k,570+260*k)],26,BAD,1 if k>0 else 0);line(c,[(460,570),(460-260*k,570+260*k)],26,BAD,1 if k>0 else 0)
    else:
        bg(c,LAV,(.84,.81,.97),t);rect(c,0,1290,W,H,TEAL);rect(c,0,1290,W,12,PAPER)
        tag(c,'THE KICKING MACHINE',330,pop(t,b+.4)*out(t,HM+.75),INK,WH,84);v=max(0,t-HM);u=cl(v/2.2)
        q=L(1.15,-.35,cl((t-HM+.22)/.36)**2) if t>HM-.22 else 1.15
        # machine: motor, arm swinging from left to right
        px,py=300,700
        poly(c,[(110,1290),(170,1290),(px+15,py),(px-15,py)],NAV);poly(c,[(430,1290),(490,1290),(px+15,py),(px-15,py)],NAV);rect(c,120,1190,360,26,NAV)
        ex,ey=px-500*math.sin(q),py+500*math.cos(q);line(c,[(px,py),(ex,ey)],44,INK);line(c,[(px,py),(ex,ey)],24,(.65,.70,.80))
        c.save();c.translate(ex,ey);c.rotate(q);rr(c,10,-75,40,150,10);c.set_source_rgb(*TOM);c.fill();c.restore();disc(c,px,py,80,INK);disc(c,px,py,60,MUS);c.save();c.translate(px,py);c.rotate(t*3)
        for i in range(6):c.rotate(math.pi/3);rect(c,-9,-54,18,30,INK)
        c.restore()
        if v<=0:pball(c,440,1210,80,'trad',0,True);line(c,[(440,1290),(440,1288)],30,INK)
        else:
            # close-up follows the ball: only a tenth of a turn by the end
            for i in range(7):
                yy=760+i*75;xx=1100-((t*1500+i*310)%1500);line(c,[(xx,yy),(xx+150,yy)],10,WH,.8)
            r=L(80,200,ez(v,0,.35));X=L(440,745,ez(v,0,.35));Y=L(1210,930,ez(v,0,.35));w=2*math.pi*.09*u
            pball(c,X,Y+10*math.sin(t*14),r,'trad',w,True)
            if v>.5:
                yy=Y+10*math.sin(t*14);c.new_path();c.move_to(X,yy);c.arc(X,yy,r*1.32,-math.pi/2,-math.pi/2+w);c.close_path();c.set_source_rgba(*MUS,.65);c.fill();line(c,[(X,yy-r*1.05),(X,yy-r*1.36)],10,INK)
            tag(c,'UNDER 1/10 OF A TURN',330,pop(t,HM+1.35),TOM,WH,84);label(c,'START',X,Y-r*1.36-30,44,pop(v,.6),INK)
            if v<.18:
                for i in range(8):
                    z=i*math.pi/4;line(c,[(440+100*math.cos(z),1210+100*math.sin(z)),(440+170*math.cos(z),1210+170*math.sin(z))],14,MUS)
WZ=2*math.pi/.95                                  # one full left-right wobble; matched to "left, right, left"
PH0=T[7]+1.29
def s_air(c,t):
    """seen from above, ball flying up the screen, air streaming down past it"""
    a,b,d=T[5:8];rect(c,0,0,W,H,NAV)
    for i in range(9):rect(c,i*130-20,0,60,H,(.19,.28,.56))
    amp=ez(t,b+.5,.5);wob=ez(t,d-.1,.4)
    th=lambda q:WZ*(q-PH0)
    # displacement x = -A sin(th): starts by going left. acceleration (the shove) is +sin(th)
    A=95*wob;disp=lambda q:-math.sin(th(q))
    X=540+A*disp(t);Y=800;R=165;push=math.sin(th(t))*amp if t>d-.3 else math.sin((t-b)*WZ)*amp
    # trail: where the ball has just been
    if wob>0:
        P=[(540+95*ez(t-k*.03,d-.1,.4)*disp(t-k*.03),Y+k*.03*560) for k in range(40) if t-k*.03>d-.3];
        if len(P)>2:line(c,P,16,TOM,1,[4,30])
    # air peels later on the side the ball is pushed towards, so the wake leans the other way
    hug=ez(t,a+.6,.6)
    for s in(-1,1):
        late=.30*s*push
        for k,off in enumerate((18,60,110,170)):
            th1=math.pi*(.60+late*.62)                       # angle from the front where the air lets go
            r=R+18+off*.55;Q=[(X+s*(off+6)*1.0,-20),(X+s*(off+6),Y-R*1.9)]
            for j in range(15):
                q0=math.asin((off+14)/r);q=q0+(th1-q0)*j/14;Q.append((X+s*r*math.sin(q),Y-r*math.cos(q)))
            ex,ey=Q[-1];lean=-push*150
            for j in range(1,14):
                z=j/13;Q.append((ex+lean*z*z*1.2-s*30*z+10*math.sin(z*9-t*14+k)*z,ey+z*(560-off*.5)))
            Q[1:2]=[(X+s*(off+8),Y-R*3),(X+s*(off+14),Y-R*1.9)]
            for _ in range(3):Q=[Q[0]]+[(p0[0]*(1-w)+p1[0]*w,p0[1]*(1-w)+p1[1]*w) for p0,p1 in zip(Q,Q[1:]) for w in(.25,.75)]+[Q[-1]]
            line(c,Q,9,SKY,.35+.5*hug);dd=[34,46];c.save();c.set_dash(dd,-t*520);c.set_line_width(9);c.set_line_cap(1);c.set_source_rgb(*WH)
            for p in Q:c.line_to(*p)
            c.stroke();c.restore()
    for i in range(16):                                      # messy wake swirls
        z=((t*1.1+i/16)%1);x=X-push*150*z*z*1.2+math.sin(i*2.4)*(40+60*z);y=Y+R+30+z*480
        c.new_path();c.arc(x,y,12+22*z,t*9+i,t*9+i+4.4);c.set_line_width(7);c.set_source_rgba(*MUS,.85*(1-z));c.stroke()
    pball(c,X,Y,R,'trad',.3)
    # shove arrow
    if t>d-.05 and abs(push)>.18:
        s=1 if push>0 else -1;arrow(c,X+s*(R+18),Y,X+s*(R+18+230*abs(push)),Y,46,TOM)
    tag(c,'AIR HUGS THE BALL',330,pop(t,a+.05)*0+pop(t,a+1.3)*out(t,a+2.55),INK,WH,92);tag(c,'BALL FROM ABOVE',330,pop(t,a+.05)*out(t,a+1.28),INK,MUS,92);tag(c,'THEN PEELS AWAY',330,pop(t,a+2.57)*out(t,b),INK,WH,92)
    tag(c,'UNEVEN AIR',330,pop(t,b+.35)*out(t,b+1.75),TEAL,WH,110);tag(c,'SIDES SWAP!',330,pop(t,b+1.78)*out(t,d),TEAL,WH,110);tag(c,'SHOVE! SHOVE! SHOVE!',330,pop(t,d+.45),TOM,WH,90)
def hill(x,m):return math.exp(-((x-m)/12.5)**2)
GX=lambda v:120+(v/70)*840
def graph(c,t,m,o,mark=None,band=0,col=TOM,y0=1330,hh=370):
    """how much a ball wobbles (up) against its speed in mph (across)"""
    if o<=.001:return
    c.save();c.translate(540,1100);c.scale(o,o);c.translate(-540,-1100)
    rect(c,52,y0-hh-188,1000,hh+295,INK,.22);rect(c,40,y0-hh-200,1000,hh+290,PAPER)
    text(c,'HOW MUCH IT WOBBLES',75,y0-hh-142,42,INK,al='l');text(c,'(rough sketch)',75,y0-hh-98,28,INK,.75,al='l')
    if band>0:rect(c,GX(50),y0-hh-118,GX(55)-GX(50),hh+118,MUS,band);
    P=[(GX(v),y0-hh*hill(v,m)*.95-4) for v in np.linspace(0,70,90)];poly(c,[(GX(0),y0)]+P+[(GX(70),y0)],col,.85);line(c,P,10,INK)
    line(c,[(GX(0),y0),(GX(70),y0)],10,INK)
    for v in range(10,71,10):text(c,str(v),GX(v),y0+58,46,INK)
    if band>0:text(c,'SHOTS',GX(52.5),y0-hh-135,38,INK,cl(band))
    if mark is not None:
        yy=y0-hh*hill(mark,m)*.95-4;w=hill(mark,m);pball(c,GX(mark)+26*w*math.sin(t*26),yy-48,46,'trad' if col==TOM else 'smooth',.3)
    c.restore()
def s_speed(c,t):
    a,b,d=T[8:11];bg(c,TEAL,(.09,.60,.63),t);v=L(4,30,ez(t,b+1.2,1.0));v=L(v,52.5,ez(t,d+.55,.8))
    graph(c,t,30,pop(t,a+.25,.4),v,.75*ez(t,d+.5,.3))
    sp=L(L(0,30,ez(t,b+1.2,1.0)),52.5,ez(t,d+.55,.8))
    text(c,'%d'%round(sp),500,640,230,PAPER,out=30,sc=pop(t,a+.35),al='c');text(c,'MPH',800,640,90,MUS,out=20,sc=pop(t,a+.5))
    tag(c,'SPEED MATTERS',330,pop(t,a+.1)*out(t,b+1.7),INK,WH,100);tag(c,'PEAK WOBBLE: 30 MPH',330,pop(t,b+1.75)*out(t,d+.6),TOM,WH,84);tag(c,'REAL SHOTS: LESS WOBBLE',330,pop(t,d+1.0),INK,WH,76)
def bunting(c,t,y):
    P=[(x,y+50*math.sin(math.pi*x/1080)) for x in range(-20,1121,95)];line(c,P,6,INK)
    for i,(x,yy) in enumerate(P[:-1]):poly(c,[(x+8,yy),(x+82,yy+3),(x+45,yy+85+6*math.sin(t*5+i))],(TOM,MUS,TEAL,NAV)[i%4])
def s_jab(c,t):
    a,b,d,e=T[11:15]
    if t<b-.08:
        bg(c,MUS,(1,.81,.32),t);bunting(c,t,60);tag(c,'2010 WORLD CUP',360,pop(t,a+.5),INK,WH,104)
        for i in range(14):q=i*math.pi/7+t*.25;line(c,[(540+330*math.cos(q),830+330*math.sin(q)),(540+410*math.cos(q),830+410*math.sin(q))],20,TOM,ez(t,a+.7,.3))
        poly(c,[(330,1390),(750,1390),(700,1130),(380,1130)],NAV);rect(c,340,1100,400,44,PAPER);text(c,'JABULANI',540,1270,54,WH,sc=pop(t,a+2.3))
        pball(c,540,L(-300,860,pop(t,a+.05,.55)),245,'smooth',.2)
    elif t<e-.08:
        bg(c,TEAL,(.09,.60,.63),t);m=L(30,50,ez(t,b+1.5,1.0));graph(c,t,m,1,52.5 if t>d-.05 else m,.75,(.98,.55,.20))
        pball(c,250,600,125,'smooth',.2);text(c,'SMOOTHER',680,570,88,PAPER,out=20,sc=pop(t,b+.35));text(c,'BALL',680,665,88,PAPER,out=20,sc=pop(t,b+.5))
        tag(c,'WOBBLE MOVES UP TO 50',330,pop(t,b+1.6)*out(t,d),INK,WH,80);tag(c,'UH-OH!',330,pop(t,d+.1),BAD,WH,140,rot=-.04)
    else:
        rect(c,0,0,W,H,GRASS2);poly(c,[(0,0),(W,0),(W,760),(0,960)],MUS);poly(c,[(0,960),(W,760),(W,H),(0,H)],NAV);line(c,[(-10,960),(W+10,758)],20,WH)
        man(c,300,850,470,TOM,arms=(2.75+.2*math.sin(t*14),2.75-.2*math.sin(t*14)),**STR);text(c,'STRIKERS',750,500,84,INK,sc=pop(t,e+.05));text(c,'LOVED IT',750,600,84,TOM,out=0,sc=pop(t,e+.4))
        g=ez(t,e+1.15,.35);man(c,L(1500,800,g),1400,470,KEEP,face='sad',arms=(.9,2.1),**KP);text(c,'KEEPERS',310,1130,90,WH,sc=pop(t,e+1.25));text(c,'HATED IT',310,1235,90,MUS,sc=pop(t,e+1.65))
        x=760+230*math.sin(t*5);pball(c,L(1400,x,g),1000-50*abs(math.cos(t*5))-40,44,'smooth',.2)
def s_fix(c,t):
    a=T[15];z=ez(t,a+1.3,.5);bg(c,SKY,SKY2,t);bunting(c,t,60)
    R=L(330,300,z);pball(c,540,880,R,'bumpy',.15+.02*math.sin(t*2))
    tag(c,'2014: A NEW BALL',350,pop(t,a+.35)*out(t,a+1.45),INK,MUS,96);tag(c,'ROUGHER = CALMER',350,pop(t,a+3.3,.3),GRN,WH,96)
    q=pop(t,a+1.55)
    if q>.05:label(c,'DEEP SEAMS',250,560,52,q,TOM);arrow(c,290,585,432,655,18,INK)
    q=pop(t,a+2.45)
    if q>.05:label(c,'TINY BUMPS',820,1290,52,q,TEAL);arrow(c,800,1220,690,1060,18,INK)
def s_end(c,t):
    a=T[16];rect(c,0,0,W,H,TOM);poly(c,[(W,0),(W,H),(330,H),(750,0)],TEAL);line(c,[(750,-10),(330,H+10)],22,WH)
    tag(c,'YOU DECIDE!',320,pop(t,a+.02)*(1+.02*math.sin(t*8)),INK,MUS,120)
    pball(c,265+45*math.sin(t*9),830+22*math.sin(t*13),165,'smooth',.2)
    for s in(-1,1):line(c,[(265+s*235,760),(265+s*255,830),(265+s*235,900)],12,WH,.6+.4*math.sin(t*9)*s)
    label(c,'WOBBLE!',250,560,68,pop(t,a+.3),INK);k=ez(t,a+1.4,.3);man(c,800,1400,L(560,600,k),KEEP,face='o' if k<.5 else 'smile',arms=(L(.4,2.7,k),L(.4,2.7,k)),**KP);label(c,'SAVE ME!',830,680,68,pop(t,a+1.5),INK)
B=[0,T[3]-.12,T[5]-.12,T[8]-.12,T[11]-.12,T[15]-.12,T[16]-.12,E[16]+.75]
SC=[s_hook,s_spin,s_air,s_speed,s_jab,s_fix,s_end]
def frame(t,surf):
    c=C.Context(surf);c.scale(S,S);i=max(j for j in range(len(SC)) if t>=B[j]);c.save();SC[i](c,t);c.restore();caption(c,t)
if __name__=='__main__':
    print(B,len(T))
    ts=[.03,.5,1.2,1.6,2.0,2.4,2.85,3.4,T[1]+1.2,T[2]+1.1,T[3]+1,T[3]+2.7,T[4]+.8,HM-.05,HM+.1,HM+.6,
        HM+2.2,T[5]+.8,T[5]+2,T[5]+3.5,T[6]+.8,T[6]+1.4,T[6]+2.3,T[7]+.7,T[7]+1.82,T[7]+2.08,T[7]+2.35,T[7]+2.62,T[7]+2.9,T[8]+.8,T[9]+1.7,T[9]+3,
        T[10]+.9,T[10]+2,T[11]+.25,T[11]+2.7,T[12]+1,T[12]+2.2,T[13]+.8,T[14]+.7,T[14]+2.2,T[15]+.8,T[15]+2.2,T[15]+4,T[16]+.6,T[16]+1.9,E[16]+.5,T[10]+.3]
    im=[]
    for t in ts:
        s=C.ImageSurface(C.FORMAT_ARGB32,W*S,H*S);frame(t,s)
        im.append(cv2.resize(np.frombuffer(s.get_data(),np.uint8).reshape(H*S,W*S,4)[...,:3],(450,800),interpolation=cv2.INTER_AREA))
    for k in range(6):cv2.imwrite(f'sheet{k}.jpg',np.vstack([np.hstack(im[k*8:k*8+4]),np.hstack(im[k*8+4:k*8+8])]))
