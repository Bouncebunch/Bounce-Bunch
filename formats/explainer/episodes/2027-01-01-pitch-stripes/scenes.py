from lib import *
def out(t,a,d=.14):return 1-ez(t,a-d,d)
SKY=[LIL,PINK,PEACH]
rng=np.random.default_rng(4);JIT=rng.random((400,3))
def sky(c,hor,t):
    grad(c,SKY,0,max(10,hor))
# ---- 1 hook: the stripes vanish, then two magnifiers show identical grass
WIPE=.95
def view(c,t,cam,amt,near=False,fans=True,hz=None):
    sky(c,hz or 760,t);ground(c,hz or 760)
    if fans:stand3(c,cam,1,COB,t)
    pitch3(c,cam,amt);lines3(c,cam)
def horizon(cam):
    d=cam.d;f=np.array([d[0],0,d[2]]);f/=np.linalg.norm(f);return cam.cy-cam.f*(f@cam.u)/(f@cam.d)
def s_hook(c,t):
    a,b,d=T[0:3];z=ez(t,0,1.6);k=ez(t,b-.1,.6);e=ez(t,d-.1,.5)
    cam=Cam((L(6,0,z),L(13,19,z)+6*k,L(-44,-56,z)),(0,0,L(2,-2,z)-8*k*(1-e)),1150,960)
    w=L(-60,60,cl((t-WIPE)/.45));re=ez(t,b-.25,.35)
    view(c,t,cam,lambda x:max(re,1 if x>w else 0),hz=horizon(cam))
    if WIPE<t<WIPE+.5:
        for s in range(9):p=cam.pt(w,0,-32+s*8);p and disc(c,p[0],p[1],3*p[2]*.5,CRE,.5)
    tag(c,'SEE THESE STRIPES?',330,(.88+.12*pop(t,-.1,.2))*out(t,1.0),CRE,PLUM,100);tag(c,"THEY'RE NOT REAL!",330,pop(t,1.0)*out(t,b+.55),HOT,CRE,110,rot=-.03)
    if b<t<d+.05:
        o=out(t,d)
        for i,(x,px,tm,lean) in enumerate(((285,2,b+.45,.5),(795,3,b+.75,-.5))):
            q=pop(t,tm)*o
            if q<=.02:continue
            p=cam.pt(-52.5+SWD*(px+(7.5 if i==0 else 7.5)),0,-20) 
            line(c,[(x,1000),(p[0],p[1])],12*q,CRE);disc(c,p[0],p[1],20*q,CRE)
            c.save();c.translate(x,830);c.scale(q,q);disc(c,0,14,232,DK,.3);disc(c,0,0,228,CRE);c.new_path();c.arc(0,0,208,0,7);c.clip();rect(c,-220,-220,440,440,PEACH);rect(c,-220,120,440,120,(.45,.30,.25))
            for g in range(17):
                j=JIT[g];blade(c,-200+g*25,150+j[0]*30,230+70*j[1],lean*(.7+.4*j[2])+.05*math.sin(t*3+g),26,mix(MG,DG,.25*(g%3)))
            c.restore()
        q=pop(t,b+1.75)*o;
        if q>0:disc(c,540,830,62*q,HOT);[rrect(c,540-32*q,830+s*14*q-7*q,64*q,14*q,7*q,CRE) for s in(-1,1)]
        tag(c,'SAME GRASS',330,pop(t,b+.6)*out(t,b+1.75),CRE,PLUM,110);tag(c,'SAME GREEN!',330,pop(t,b+1.8)*o,CRE,DG,120)
    if t>d-.02:tag(c,'SO WHY CAN WE',330,pop(t,d),CRE,PLUM,100);tag(c,'SEE THEM?',512,pop(t,d+.45)*(1+.03*math.sin(t*9)),HOT,CRE,130)
# ---- 2 the lean, seen from the side
SOIL=(.45,.29,.24);SOIL2=(.38,.24,.21)
def row(c,y,lean,h=200,n=46,col=(MG,DG),w=26,x0=-10,x1=1090,t=0,soil=True):
    """a strip of grass from the side; lean and h can depend on x"""
    if soil:rect(c,x0,y-8,x1-x0,90,SOIL);[oval(c,x0+40+i*97%(x1-x0),y+30+20*(i%2),12,7,SOIL2) for i in range(11)]
    for i in range(n):
        j=JIT[i+int(y)%50];x=x0+(x1-x0)*(i+.5)/n;q=lean(x) if callable(lean) else lean;hh=h(x) if callable(h) else h
        blade(c,x,y+4+8*j[0],hh*(.85+.3*j[1]),q*(.85+.3*j[2])+.04*math.sin(t*2.6+x*.01),w,mix(col[0],col[1],(i%3)*.4))
def s_lean(c,t):
    a,b,d=T[3:6]
    if t<b-.1:
        grad(c,[LIL,(.86,.80,.97),CRE]);disc(c,540,760,430,CRE,.45)
        g=ez(t,a+1.75,.25);q=.95*math.sin((t-a-1.75)*4.4)*g
        row(c,1290,q,540,24,w=64,t=t);rect(c,0,1360,W,600,SOIL)
        tag(c,'THE SECRET...',330,pop(t,a+.1)*out(t,a+1.75),CRE,PLUM,110);tag(c,'IT LEANS!',330,pop(t,a+1.8),HOT,CRE,140,rot=.1*q)
        return
    grad(c,[(.60,.84,.96),(.86,.95,.98),PEACH]);disc(c,900,620,90,SUN,.9)
    y1,y2=850,1310;u=(t-b-.15)/(d-b-.2);x1=L(-420,1480,u);v=(t-d-.55)/(E[5]-d-.3);x2=L(1500,-480,v)
    r1=lambda x:.95*cl((x1-x)/50+.3);r2=lambda x:-.95*cl((x-x2)/50+.3)
    h1=lambda x:L(185,140,cl((x1-x)/50+.3));h2=lambda x:L(185,140,cl((x-x2)/50+.3))
    for y,lean,h,x,dd,go in((y1,r1,h1,x1,1,True),(y2,r2,h2,x2,-1,t>d)):
        rect(c,0,y-4,W,110,SOIL);row(c,y,lean,h,50,w=24,t=t,soil=False)
        if go:mower(c,x,y+4,1.0,t,dd)
        row(c,y+22,lean,(lambda x_,h=h:h(x_)*.55),44,col=(mix(MG,LT,.25),MG),w=24,t=t+1,soil=False)
    rect(c,0,y2+100,W,600,SOIL2)
    k=ez(t,d-.1,.3)
    if u>.35:
        o=pop(t,b+1.9);arrow(c,380,y1+70,380+330*o,y1+70,24,CRE)
    if v>.45:o=pop(t,d+2.0);arrow(c,710,y2+70,710-330*o,y2+70,24,CRE)
    if .3<u<.8:q=pop(t,b+1.25)*out(t,b+2.75);text(c,'ROLLER',x1+15,y1-250,58,CRE,font=TF,out=18,sc=q);line(c,[(x1+15,y1-232),(x1+15,y1-125)],10*q,CRE)
    tag(c,'THE ROLLER PUSHES IT OVER',330,pop(t,b+.2)*out(t,d),CRE,PLUM,90);tag(c,'NEXT STRIP: OTHER WAY!',330,pop(t,d+.35),HOT,CRE,90)
# ---- 3 sunlight: bright side and dark side
def ray(c,P,t,a,col=SUN,w=14):
    """a beam that travels along P; a = when it starts"""
    u=cl((t-a)/.5);tot=sum(math.dist(p,q) for p,q in zip(P,P[1:]));left=tot*u;Q=[P[0]]
    for p,q in zip(P,P[1:]):
        s=math.dist(p,q)
        if left<=0:break
        k=min(1,left/s);Q.append((L(p[0],q[0],k),L(p[1],q[1],k)));left-=s
    if len(Q)>1:
        line(c,Q,w,col,.95)
        if u>=1:
            (x0,y0),(x1,y1)=P[-2],P[-1];z=math.atan2(y1-y0,x1-x0)
            poly(c,[(x1+26*math.cos(z),y1+26*math.sin(z)),(x1+24*math.cos(z+2.2),y1+24*math.sin(z+2.2)),(x1+24*math.cos(z-2.2),y1+24*math.sin(z-2.2))],col)
def panel(c,t,y,o,lean,tb,bright,ts):
    """y = ground. The fan stands on the left and looks right; the sun is high on the left, behind the fan"""
    if o<=0:return
    c.save();c.translate(540,y-160);c.scale(o,o);c.translate(-540,-(y-160))
    rrect(c,40,y-365,1000,470,50,DK,.22);rr(c,40,y-375,1000,470,50);c.save();c.clip();grad(c,[(.55,.80,.96),(.84,.94,.99)] if bright else [(.50,.56,.80),(.76,.78,.92)],y-375,y+95)
    rect(c,40,y,1000,100,SOIL)
    s=1 if bright else -1;leanq=lean
    for i in range(8):
        x=(350 if bright else 400)+i*48;blade(c,x,y+6,215,leanq+.03*math.sin(t*2+i),44,DG,hi=None)
        # upper face of each blade: catches the sun. Facing the fan when it leans away.
        if bright:blade(c,x-3,y+6,211,leanq+.03*math.sin(t*2+i),36,mix(MG,LT,ez(t,ts,.4)))
        else:blade(c,x,y+6,214,leanq+.03*math.sin(t*2+i),40,mix(DG,DK,.22*ez(t,ts,.4)))
    bean(c,150,y+6,300,HOT if bright else HOT,sk=SK2,t=t,arms=(.3,.3),scarf=SUN,look=1,face='smile' if bright else 'o')
    c.restore()
    # what the fan sees
    q=pop(t,tb);disc(c,915,y-120,112*q,DK,.25);disc(c,915,y-130,110*q,CRE);disc(c,915,y-130,96*q,LT if bright else DG)
    if q>.1:text(c,'BRIGHT' if bright else 'DARK',915,y-118,42 if bright else 50,DK if bright else CRE,font=TF,sc=q)
    c.restore()
def s_light(c,t):
    a,b,d=T[6:9];grad(c,[(.98,.62,.45),PINK,PEACH]);k=ez(t,b-.15,.45)
    sx,sy,sr_=L(540,285,k),L(L(1500,800,pop(t,a-.05,.6)),490,k),L(250,85,k)
    for i in range(12):
        z=i*math.pi/6+t*.15;poly(c,[(sx,sy),(sx+2200*math.cos(z),sy+2200*math.sin(z)),(sx+2200*math.cos(z+.24),sy+2200*math.sin(z+.24))],CRE,.16)
    if k<1:c.save();c.translate(0,1300+700*k);row(c,0,.25*math.sin(t*3),260,30,w=44,t=t);rect(c,0,70,W,600,SOIL);c.restore()
    tag(c,'ADD SUNSHINE!',330,pop(t,a+.3)*out(t,b),CRE,ORG,120)
    y1,y2=840,1325
    sunface(c,sx,sy,sr_,t)if k<1 else None
    panel(c,t,y1,pop(t,b),.95,b+4.9,True,b+2.0)
    panel(c,t,y2,pop(t,d-.15),-.95,d+2.5,False,d+1.3) if t>d-.2 else None
    if k>=1:
        sunface(c,sx,sy,sr_*.75,t)
        if t<d+30:
            for i in range(3):                                # comes down from behind the fan, hits the flat face, bounces to the fan
                hx,hy=460+i*95,y1-95;ray(c,[(350+i*50,y1-335),(hx,hy)],t,b+3.0+i*.1,SUN,11);ray(c,[(hx,hy-6),(262,y1-198+i*16)],t,b+3.5+i*.1,CRE,11)
    if t>d:
        for i in range(3):                                    # slides off the back: most of it goes away from the fan
            hx,hy=440+i*95,y2-120;ray(c,[(350+i*50,y2-335),(hx,hy)],t,d+1.4+i*.1,SUN,11);ray(c,[(hx,hy),(hx+150,y2-262+i*6)],t,d+1.9+i*.1,CRE,7)
    tag(c,'LEANS AWAY = BRIGHT',330,pop(t,b+.3)*out(t,d),CRE,DG,92);tag(c,'LEANS TOWARDS YOU = DARK',330,pop(t,d+.3),PLUM,CRE,88)
# ---- 4 walk round the pitch: each stripe is shaded from where the viewer really stands
PINX=-52.5+SWD*9.5                                            # stripe 9 leans towards side -1, so it is dark from there
def orbit(q,r=62,h=30,ty=0,f=1020,cy=900):return Cam((r*math.sin(q),h,-r*math.cos(q)),(0,0,ty),f,cy)
def scene3(c,cam,t,top=0,pin=True,word=None):
    hz=horizon(cam);grad(c,SKY,0,max(top+10,hz));ground(c,hz)
    far=1 if cam.p[2]<0 else -1
    for s in(far,-far):
        if s==-far and abs(cam.p[2])>20:continue
        if s==far or True:stand3(c,cam,s,COB if s>0 else ORG,t)
    pitch3(c,cam,tiles=26);lines3(c,cam)
    if pin:
        p=cam.pt(PINX+SWD/2-SWD/2,0,0);h=150
        oval(c,p[0],p[1],26,9,DK,.35);line(c,[(p[0],p[1]),(p[0],p[1]-h)],12,CRE);y=p[1]-h+6*math.sin(t*6)
        disc(c,p[0],y,46,CRE);disc(c,p[0],y,36,HOT)
        return p[0],y
FL=T[10]+.55;FD=E[10]+.35-FL
def s_flip(c,t):
    a,b,d=T[9:12]
    if t<d-.1:
        q=math.pi*ez(t,FL,FD);cam=orbit(q);x,y=scene3(c,cam,t)
        s=shade(cam,PINX,0,stripe_lean(9))
        tag(c,'WATCH THIS STRIPE',330,pop(t,a+.15)*out(t,FL+.3),CRE,PLUM,100)
        tag(c,'WALKING ROUND...',330,pop(t,FL+.35)*out(t,FL+FD-.2),CRE,PLUM,100)
        tag(c,'IT SWAPPED!',330,pop(t,FL+FD-.15),HOT,CRE,140)
        o=pop(t,a+.5)*out(t,FL+.4)+pop(t,FL+FD-.1)
        text(c,'DARK' if s<0 else 'BRIGHT',x,y-70,80,CRE if s<0 else SUN,font=TF,out=22,sc=min(1.1,o))
    else:
        for i,(y0,h,q,nm,col) in enumerate(((430,470,0,'FAN 1',HOT),(930,470,math.pi,'FAN 2',COB))):
            c.save();c.rectangle(0,y0,W,h);c.clip();cam=orbit(q,58,24,-2 if q==0 else 2,1000,y0+205);x,y=scene3(c,cam,t,y0)
            s=shade(cam,PINX,0,stripe_lean(9));text(c,'DARK' if s<0 else 'BRIGHT',x+(70 if q==0 else -70),y+22,62,CRE if s<0 else SUN,font=TF,out=18,al='l' if q==0 else 'r',sc=pop(t,d+1.9))
            c.restore();o=pop(t,d+.3+.35*i)
            bean(c,140 if i==0 else 940,y0+h+60,330*o,col,sk=(SK2,SK1)[i],arms=(2.6+.25*math.sin(t*9+i),.5) if i else (.5,2.6+.25*math.sin(t*9)),scarf=SUN,legs=False,face='o' if t>d+1.9 else 'smile') if o>0 else None
        rect(c,0,0,W,430,LIL);rect(c,0,1400,W,600,PLUM);rect(c,0,892,W,38,PLUM);rect(c,0,416,W,20,PLUM)
        text(c,'FAN 1',300,880,58,CRE,font=TF,al='l',out=16,sc=pop(t,d+.4));text(c,'FAN 2',790,1380,58,CRE,font=TF,al='r',out=16,sc=pop(t,d+.75))
        tag(c,'SAME STRIPE...',310,pop(t,d+.1)*out(t,d+1.85),CRE,PLUM,110);tag(c,'OPPOSITE SHADES!',310,pop(t,d+1.9),HOT,CRE,104)
# ---- 5 the badge (an invented one: shield and star), then the ban
def star(r,x=0,z=0):return [(x+(r if i%2==0 else r*.42)*math.sin(i*math.pi/5),0,z+(r if i%2==0 else r*.42)*math.cos(i*math.pi/5)) for i in range(10)]
def shield(s):
    P=[(-1,1),(0,1.14),(1,1)]+[(math.cos(q)*1,-.1+math.sin(q)*1.05*(1+.12*abs(math.sin(q))**6)) for q in np.linspace(0,-math.pi,22)];return [(x*s,0,z*s+1) for x,z in P]
def badge(c,cam):
    cam.poly(c,shield(23),DG);cam.poly(c,shield(20.5),LT);
    for i in range(-4,5,2):pass
    cam.poly(c,shield(18.6),mix(DG,LT,.12));cam.poly(c,star(13,0,1),LT);cam.poly(c,star(7,0,1),mix(LT,CRE,.25))
def s_art(c,t):
    a,b,d=T[12:15];cam=Cam((8*math.sin((t-a)*.25),58,-52),(0,0,-3),1020,900)
    hz=horizon(cam);grad(c,SKY,0,max(10,hz));ground(c,hz);stand3(c,cam,1,(.55,.40,.80),t)
    st=ez(t,d+.1,.5);front=L(34,-36,cl((t-a-1.5)/2.3))            # mowing works from the far side towards us
    pitch3(c,cam,lambda x:st if x<L(-60,60,st)+5 else 0)
    if st<1:
        p=cam.pt(0,0,front);c.save();c.rectangle(0,0,W,p[1]);c.clip()
        if st>0:c.push_group()
        badge(c,cam)
        if st>0:c.pop_group_to_source();c.paint_with_alpha(1-st)
        c.restore()
    lines3(c,cam,.85)
    if a+1.4<t<b:
        x=19*math.sin((t-a-1.4)*7);p=cam.pt(x,0,front);mower(c,p[0],p[1],.42,t,1 if math.cos((t-a-1.4)*7)>0 else -1)
    tag(c,'MOWING BECAME ART',330,pop(t,a+.3)*out(t,a+2.2),CRE,PLUM,100);tag(c,'A WHOLE BADGE!',330,pop(t,a+2.3)*out(t,b),HOT,CRE,120)
    if t>b-.05 and t<d+.1:
        o=out(t,d+.08);rect(c,0,0,W,H,PLUM,.45*ez(t,b,.25)*o)
        tag(c,'2017',340,pop(t,b+.55)*o,SUN,PLUM,150)
        q=pop(t,b+.1)*o;c.save();c.translate(540,1480+900*(1-min(1,q)));bean(c,0,0,760,(.16,.16,.20),sk=SK3,arms=(.5,2.85+.06*math.sin(t*30)),face='o');
        if t>b+2.2:                                           # red card with a crossed-out star
            k=pop(t,b+2.2);c.translate(208,-540);c.rotate(.12);c.scale(k,k);rrect(c,-105,-250,210,290,24,(.93,.15,.20));disc(c,-4,26,40,SK3);poly(c,[(x*4.6,-z*4.6-105) for x,_,z in star(15)],SUN);line(c,[(-75,-180),(75,-30)],20,CRE);line(c,[(75,-180),(-75,-30)],20,CRE)
        c.restore();tag(c,'NO MORE PATTERNS!',530,pop(t,b+2.65)*o,HOT,CRE,100,rot=-.03)
    tag(c,'STRAIGHT LINES ONLY',330,pop(t,d+.15),CRE,DG,96)
# ---- 6 the rug test, with a helpful cat
UP0=T[15]+1.9;UP1=T[15]+2.6;DN0=T[15]+2.75;DN1=T[15]+3.5
def s_rug(c,t):
    a=T[15];grad(c,[(.55,.80,.78),(.68,.88,.84)],0,760);rect(c,0,760,W,H,(.86,.66,.48))
    for i in range(7):
        rect(c,0,760+i*120+i*i*6,W,5,(.76,.55,.38))
    for i in range(10):rect(c,i*120,0,44,760,(.60,.84,.81))
    rrect(c,690,90,260,170,20,CRE) if False else None
    # cat behind the rug
    cx,cy=540,640;bl=(t%2.3)<.12
    c.save();c.translate(cx,cy);line(c,[(150,120),(290,40),(300+20*math.sin(t*4),-90)],46,ORG);rrect(c,-170,-60,340,340,150,ORG);rrect(c,-95,40,190,240,90,CRE);rrect(c,-190,-270,380,290,130,ORG)
    for s in(-1,1):poly(c,[(s*175,-170),(s*160,-340),(s*50,-262)],ORG);poly(c,[(s*150,-205),(s*145,-300),(s*80,-255)],PINK);rrect(c,s*120-25,-60,50,12,6,mix(ORG,DK,.25)) if False else None
    for k in(-1,0,1):rrect(c,k*44-9,-268,18,62-12*abs(k),9,mix(ORG,DK,.3))
    lk=(0 if t<UP0 else L(-1,1,ez(t,UP1,.2)))*12
    for s in(-1,1):
        if bl:rrect(c,s*78-26,-132,52,8,4,DK)
        else:disc(c,s*78,-128,34,CRE);disc(c,s*78+lk,-118,22,DK);disc(c,s*78+lk+7,-126,7,CRE)
        for k in(-1,1):line(c,[(s*60,-62+k*6),(s*170,-66+k*22)],5,CRE)
    oval(c,0,-62,60,40,CRE);poly(c,[(-16,-82),(16,-82),(0,-62)],HOT);line(c,[(0,-62),(0,-50)],5,DK)
    c.restore()
    x0,x1,y0,y1=90,990,870,1380;rrect(c,x0-30,y0-18,x1-x0+60,y1-y0+60,60,DK,.25);rrect(c,x0-30,y0-30,x1-x0+60,y1-y0+60,60,(.46,.16,.40))
    ux=x0+230;dx=x1-230;uy=L(y1-20,y0+10,ez(t,UP0,UP1-UP0));dy=L(y0+10,y1-20,ez(t,DN0,DN1-DN0))
    RL,RD,RM=(1,.62,.80),(.58,.18,.46),(.80,.38,.62)
    for j in range(20):
        y=y0+12+(y1-y0-10)*j/19
        for i in range(41):
            x=x0+(x1-x0)*i/40+(j%2)*9-4;z=JIT[(i*7+j*13)%400];k=0
            if abs(x-ux)<175 and t>UP0 and y>uy-10:k=1
            if abs(x-dx)<175 and t>DN0 and y<dy+10:k=-1
            col=RL if k>0 else RD if k<0 else RM;col=mix(col,CRE if z[0]>.5 else DK,.10*z[1]);l=34+10*z[2]
            dyy=-l if k>0 else l if k<0 else -l*.25;line(c,[(x,y),(x+(z[0]-.5)*18,y+dyy)],19,col)
    # the paw
    if t<UP0:px,py=ux,L(900,y1-30,ez(t,a+1.35,.4))
    elif t<DN0:px,py=L(ux,dx,ez(t,UP1,.15)),uy
    else:px,py=dx,dy
    if t>DN1+.1:py=L(dy,y0-40,ez(t,DN1+.1,.3))
    o=ez(t,a+1.1,.3)
    if o>0:
        sx_=cx+(-110 if px<cx else 110);line(c,[(sx_,cy+120),(L(sx_,px,o),L(cy+150,py,o))],92,ORG);X,Y=L(sx_,px,o),L(cy+150,py,o);oval(c,X,Y,74,62,CRE);[line(c,[(X+k*24,Y+20),(X+k*24,Y+46)],6,mix(ORG,DK,.2)) for k in(-1,0,1)]
    if t>DN1:
        for x,s,bgc,col in((ux,'BRIGHT',CRE,HOT),(dx,'DARK',PLUM,CRE)):tag(c,s,1140,pop(t,DN1+.05+(0 if x==ux else .15)),bgc,col,74,x,300)
    tag(c,'TRY IT AT HOME!',200,pop(t,a+.1)*out(t,UP0),CRE,PLUM,110);tag(c,'ONE WAY...',200,pop(t,UP0)*out(t,DN0),CRE,PLUM,110);tag(c,'...THEN THE OTHER',200,pop(t,DN0+.02)*out(t,DN1+.25),CRE,PLUM,104);tag(c,'SAME TRICK!',200,pop(t,DN1+.3),HOT,CRE,130)
# ---- 7 the vote
def card(c,x,y,o,rot,kind,t):
    if o<=0:return
    w,h=440,600;c.save();c.translate(x,y);c.rotate(rot);c.scale(o,o);rrect(c,-w/2-16,-h/2-2,w+32,h+32,44,DK,.3);rrect(c,-w/2-16,-h/2-16,w+32,h+32,44,CRE);rr(c,-w/2,-h/2,w,h,30);c.clip()
    if kind:
        n=8
        for i in range(n):
            for j in range(11):rect(c,-w/2+i*w/n,-h/2+j*h/11,w/n+1,h/11+1,LT if (i+j)%2 else mix(DG,MG,.3))
        disc(c,0,0,150,DG);disc(c,0,0,132,LT);poly(c,[(a*7.6,-b*7.6) for a,_,b in star(15)],DG)
    else:
        for i in range(8):rect(c,-w/2,-h/2+i*h/8,w,h/8+1,LT if i%2 else DG)
        c.new_path();c.arc(0,0,95,0,7);c.set_line_width(9);c.set_source_rgb(*CRE);c.stroke();rect(c,-w/2,-5,w,10,CRE);disc(c,0,0,13,CRE)
    c.restore()
def s_end(c,t):
    a=T[16];grad(c,[COB,(.45,.55,.95),LIL])
    for i in range(12):
        z=i*math.pi/6+t*.2;poly(c,[(540,880),(540+1900*math.cos(z),880+1900*math.sin(z)),(540+1900*math.cos(z+.26),880+1900*math.sin(z+.26))],CRE,.10)
    b=a+1.95;k=ez(t,b,.3)
    card(c,290,755,pop(t,a+.15)*(1+.03*math.sin(t*7)*(1-k)),-.05,True,t);card(c,790,755,pop(t,b)*(1+.03*math.sin(t*7)*k),.05,False,t)
    tag(c,'PATTERNS',560-20,0,0);tag(c,'FANCY',1105,pop(t,a+.6),HOT,CRE,84,290,420,-.05);tag(c,'SIMPLE',1105,pop(t,b+.4),SUN,PLUM,84,790,420,.05)
    tag(c,'WHICH ONE WINS?',330,pop(t,a+.05)*(1+.015*math.sin(t*8)),CRE,PLUM,112)
    bean(c,540,1425,290,COB if False else ORG,cap=HOT,tache=True,arms=(1.9+.25*math.sin(t*6),1.9-.25*math.sin(t*6)),look=L(-1,1,ez(t,b-.1,.3)),face='smile')
B=[0,T[3]-.14,T[6]-.14,T[9]-.14,T[12]-.14,T[15]-.14,T[16]-.14,E[16]+.75]
SC=[s_hook,s_lean,s_light,s_flip,s_art,s_rug,s_end]
def frame(t,surf):
    c=C.Context(surf);c.scale(S,S);i=max(j for j in range(len(SC)) if t>=B[j]);c.save();SC[i](c,t);c.restore();caption(c,t)
def sheets(ts,name='sheet'):
    im=[]
    for t in ts:
        s=C.ImageSurface(C.FORMAT_ARGB32,W*S,H*S);frame(t,s)
        m=cv2.resize(np.frombuffer(s.get_data(),np.uint8).reshape(H*S,W*S,4)[...,:3],(450,800),interpolation=cv2.INTER_AREA).copy();cv2.putText(m,'%.1f'%t,(5,25),0,.7,(0,0,0),2);im.append(m)
    while len(im)%8:im.append(im[0]*0)
    for k in range(len(im)//8):cv2.imwrite(f'{name}{k}.jpg',np.vstack([np.hstack(im[k*8:k*8+4]),np.hstack(im[k*8+4:k*8+8])]))
if __name__=='__main__':
    import sys
    sheets([float(x) for x in sys.argv[1:]] or [.03,.8,1.15,1.6,2.5,3.5,4.5,5.8, T[3]+.8,T[3]+2.1,T[4]+1.2,T[4]+2.6,T[5]+.5,T[5]+1.6,T[5]+2.9,T[6]+.8,
      T[7]+.9,T[7]+3.3,T[7]+5.4,T[8]+.8,T[8]+1.9,T[8]+3,T[9]+.9,T[10]+.9, FL+FD*.4,FL+FD*.5,FL+FD*.7,T[11]-.4,T[11]+.9,T[11]+2.6,T[12]+1,T[12]+2.2,
      T[12]+3.9,T[13]+1,T[13]+3.2,T[14]+.3,T[14]+1.1,T[15]+.8,UP0+.3,DN0+.4, T[15]+4.2,T[16]+1,T[16]+2.6,E[16]+.5])
