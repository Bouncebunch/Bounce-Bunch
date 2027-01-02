from lib import *
def out(t,a,d=.14):return 1-ez(t,a-d,d)
def fly(c,v,u,vest=TEAL,shorts=ORG,sk=SKA,hb=BAR,mat=TEAL,r=17,dt=0,show=1,smile=True,ghosts=(),path=None,matx=2.75,near=True):
    """mat, bar, jumper and dot at moment u of the flop"""
    sq=.16*max(0,1-abs(u-1)/.05) if u<1 else 0
    if mat:mat3(c,v,x1=matx,col=mat,sq=sq)
    bar3(c,v,'far',hb)
    for g in ghosts:p,x,y=flight(g);man(c,*v.p(x,y),v.k,p,ghost=(mix(vest,CRE,.35),.38))
    p,x,y=flight(u);X,Y=v.p(x,y);man(c,X,Y,v.k,p,vest=vest,shorts=shorts,sk=sk,smile=smile)
    if near:bar3(c,v,'near',hb)
    if path:compath(c,v,*path)
    if show:dot(c,X,Y,r,dt,show)
    return X,Y
# ---- 1 hook
def s_hook(c,t):
    b,w=T[1],T[2];bands(c,[MUS,ORG,(.96,.80,.42),CRE],540,760,150,t)
    u=L(.02,.47,1-(1-cl(t/1.9))**1.7)+.035*ez(t,2.0,3.);k=L(335,455,ez(t,b-.3,1.2))
    k+=18*ez(t,w,.25);cx,cy=L(540,500,ez(t,b-.3,1.2)),L(1340,800+2.0*k,ez(t,b-.3,1.2));v=V(cx,cy,k)
    if cy<H+60:floor(c,cy,DTE,mix(DTE,INK,.25))
    q=pop(t,b+1.15)
    if q>0:
        y=v.p(0,BAR)[1];line(c,[(0,y),(W*ez(t,b+.9,.4),y)],6,INK,.75,dash=[26,16])
    X,Y=fly(c,v,u,show=q,r=19+5*ez(t,w,.2),dt=t,smile=t<w,path=(.05,L(.05,u,ez(t,b+1.1,.7))) if q>0 else None)
    if q>0:
        text(c,'BAR',60,v.p(0,BAR)[1]-20,64,INK,font=TF,al='l',sc=pop(t,b+1.3))
    tag(c,'OVER THE BAR...',330,(.9+.1*pop(t,-.1,.2))*out(t,b+.9),INK,CRE,140);tag(c,'...OR UNDER IT?!',330,pop(t,b+.95)*out(t,w),ROSE,CRE,140)
    tag(c,'WAIT, WHAT?',330,pop(t,w)*(1+.03*math.sin(t*22)),INK,MUS,170)
# ---- 2 balance points
def bowed(A=88,R=.48):
    g=lambda o:-A*math.tanh(o/R)
    return P_(t1=g(-.02),t2=g(.17),t3=g(.35),nk=g(.5),thA=g(-.3)+181,shA=g(-.75)+182,thB=g(-.3)+174,shB=g(-.75)+176,uaA=g(.62),faA=g(.95),uaB=g(.55)+8,faB=g(.9)+6,fc=1)
def s_bal(c,t):
    a,s,b=T[3:6]
    if t<s-.12:
        rays(c,TEAL,mix(TEAL,DTE,.5),540,900,14,t)
        # a hammer balanced on one fingertip: the balance point is close to the heavy head
        q=pop(t,a-.1);w=.13*math.sin((t-a)*5.5)*math.exp(-(t-a)*.55);px,py=540,900
        c.save();c.translate(px,py+900*(1-min(1,q)));
        rrect(c,-70,360,440,760,90,SKB);rrect(c,-62,46,124,500,60,SKB);[rrect(c,64+i*100,330+i*16,96,210-i*12,46,mix(SKB,INK,.06+.03*i)) for i in range(3)];c.save();c.translate(-20,600);c.rotate(-.5);rrect(c,-40,-60,330,104,52,mix(SKB,CRE,.18));c.restore()
        rect(c,-90,720,480,500,ROSE);rect(c,-90,720,480,26,CRE);c.rotate(w)
        rrect(c,-130,-12,620,56,26,(.80,.52,.27));rrect(c,230,-20,262,72,32,INK);rrect(c,-240,-112,130,240,24,(.55,.58,.62));rrect(c,-262,86,174,64,16,(.42,.45,.50));poly(c,[(-240,-100),(-110,-100),(-150,-205),(-205,-205)],(.42,.45,.50))
        dot(c,0,16,42,t,pop(t,a+.95));c.restore()
        tag(c,'BALANCE POINT',330,pop(t,a+.55)*out(t,a+1.95),INK,MUS,140)
        tag(c,'CENTRE OF MASS',330,pop(t,a+1.98),CRE,INK,140);tag(c,'= THE BALANCE POINT',490,pop(t,a+2.4),INK,MUS,76)
        return
    k=ez(t,b+.15,.75);bands(c,[ROSE,mix(ROSE,INK,.22),ORG,mix(ORG,ROSE,.5)],540,820,170,t)
    sw=3*math.sin(t*2.2);bow=bowed();p=lerp(STAND|dict(fc=1,thA=266,shA=270,thB=273,shB=269,uaA=-102,faA=-110,uaB=-80,faB=-92),bow,k)
    J=joints(p);K=L(455,400,k);hx,hy=540,930
    if k<1:rect(c,0,1390+560*k,W,600,DTE)
    off=J['com']-J['hip'];X=540;Y=L(1390-(.98+off[1])*K*.985,700,k)
    man(c,X,Y,K,p,vest=TEAL,shorts=MUS,smile=True)
    o=pop(t,s+2.0) if t<b else 1
    if s+1.9<t<b+.2:
        z=pop(t,s+2.2)*out(t,b+.1);arrow(c,X+390,Y-10,X+390-290*z,Y-10,28,CRE);text(c,'HERE!',X+400,Y-60,84,CRE,font=TF,sc=z,out=18)
    dot(c,X,Y,30,t,o)
    tag(c,'STANDING UP',330,pop(t,s+.1)*out(t,b),CRE,INK,130)
    # the banana, with its own balance point worked out from its shape
    z=pop(t,b+.75)
    if z>0:
        c.save();c.translate(540,1235);c.scale(z,z);c.rotate(.05*math.sin(t*3));O=[(330*math.cos(q),300*math.sin(q)) for q in np.linspace(math.pi+.25,2*math.pi-.25,40)];I=[(268*math.cos(q),38+236*math.sin(q)) for q in np.linspace(2*math.pi-.25,math.pi+.25,40)]
        c.translate(0,115);poly(c,O+I,(1,.82,.14));M=[(300*math.cos(q),18+264*math.sin(q)) for q in np.linspace(math.pi+.3,2*math.pi-.3,40)];line(c,M,9,(.84,.60,.06))
        rrect(c,O[0][0]-22,O[0][1]-10,46,54,12,(.40,.27,.12));rrect(c,O[-1][0]-30,O[-1][1]-12,52,46,14,(.40,.27,.12))
        Q=np.array(O+I);x,y=Q[:,0],Q[:,1];x2,y2=np.roll(x,-1),np.roll(y,-1);cr=x*y2-x2*y;A=cr.sum()/2;gx,gy=((x+x2)*cr).sum()/6/A,((y+y2)*cr).sum()/6/A
        dot(c,gx,gy,26,t+1,pop(t,b+1.5));c.restore()
    tag(c,'BEND LIKE A BANANA',330,pop(t,b+.1)*out(t,b+1.75),CRE,INK,120);tag(c,"IT'S OUTSIDE YOU!",330,pop(t,b+1.8),INK,MUS,126)
# ---- 3 the flop, one bit at a time
F0=T[6]+1.45;F1=T[7]-.25
UH,UBK,ULG=.335,.47,.60
def track(c,t,v,sky=SKY):
    rect(c,0,0,W,H,sky)
    disc(c,860,640,170,CRE);
    for i,(x,w_,h) in enumerate(((-40,420,250),(330,380,180),(640,520,290))):oval(c,x+w_/2-t*3,v.g-40,w_*.75,h,mix(GRN,DTE,.18*i))
    floor(c,v.g-70,ORG,mix(ORG,CRE,.5))
def s_flop(c,t):
    a,b,d=T[6:9]
    if t<b-.1:
        v=V(500,1330,250);track(c,t,v)
        if t<F0:
            z=cl((t-a+.14)/(F0-a+.14));x=L(-2.95,-.80,z);mat3(c,v,x1=1.9);bar3(c,v,'far')
            p=run(z*2.75+.1,6*(1-z));k=ez(t,F0-.16,.16);pf=flight(0)[0];q=pf|dict(thA=200-360,shA=278-360,thB=266-360,shB=268-360,uaA=70,uaB=100);p=lerp(p,q,k)
            J=joints(p);lo=min(J['ftA'][1],J['ftB'][1]);yc=J['com'][1]-lo+.085+.05*abs(math.sin(z*17))*(1-k);man(c,*v.p(L(x,flight(0)[1],k),L(yc,flight(0)[2],k)),v.k,p);bar3(c,v,'near')
        else:
            u=(t-F0)/(F1-F0);fly(c,v,cl(u),show=0,matx=1.9)
        tag(c,'GO OVER BACKWARDS!',330,pop(t,a+.5)*out(t,F0+.95),INK,CRE,124);tag(c,'FLOP!',330,pop(t,F0+1.0),ROSE,CRE,170)
    elif t<d-.12:
        rays(c,MUS,mix(MUS,ORG,.35),560,760,16,t);v=V(520,1640,430)
        s1,s2=b+.72,b+1.45;u=L(L(UH,UBK,ez(t,s1-.1,.3)),ULG,ez(t,s2-.1,.3))+.008*math.sin(t*3);u=max(.2,min(u,L(.2,UH,cl((t-b+.1)/.3)) if t<b+.3 else 1))
        fly(c,v,u,show=0,mat=None);x,y=v.p(0,BAR+.2)
        for tm,te,s,bg in((b,s1,'1. HEAD',INK),(s1,s2,'2. BACK',TEAL),(s2,99,'3. LEGS',ROSE)):
            o=pop(t,tm)*out(t,te,.1)
            if o>0:tag(c,s,330,o,bg,CRE,190);c.new_path();c.arc(x+10,y,150*o,0,7);c.set_line_width(14);c.set_source_rgba(*CRE,1);c.stroke();arrow(c,x+10,y-330,x+10,y-330+150*o,30,bg)
    else:
        bands(c,[DTE,TEAL,mix(TEAL,SKY,.35),TEAL],560,700,170,t);v=V(430,1400,318)
        if v.g<H:floor(c,v.g,mix(DTE,INK,.4))
        u=.06+.92*cl((t-d+.1)/(E[8]-d+.15))**1.0;G=[g for g in(.1,.28,.44,.62,.78) if g<u-.09]
        y=v.p(0,BAR)[1];line(c,[(0,y),(W,y)],6,CRE,.6,dash=[26,16]);text(c,'BAR',1020,y-22,58,CRE,font=TF,al='r')
        fly(c,v,u,vest=ORG,shorts=MUS,mat=ROSE,ghosts=G,path=(.02,u),r=21,dt=t,matx=1.7)
        tag(c,'ONE BIT AT A TIME',330,pop(t,d+.2)*out(t,d+2.45),CRE,INK,128);tag(c,'THE DOT SNEAKS UNDER!',330,pop(t,d+2.5),INK,MUS,116)
# ---- 4 same height for the dot, different height for the bar
SIT=P_(t1=78,t2=84,t3=88,nk=92,thA=8,shA=-6,thB=-4,shB=-22,uaA=150,faA=100,uaB=30,faB=70,fc=-1)
def s_lift(c,t):
    a,b=T[9:11];rect(c,0,0,540,H,ROSE);rect(c,540,0,540,H,TEAL)
    for i in range(9):
        for x0,q in((0,mix(ROSE,INK,.12)),(540,mix(TEAL,INK,.15))):c.save();c.rectangle(x0,0,540,H);c.clip();poly(c,[(x0-300+i*190,H),(x0-210+i*190,H),(x0+500+i*190,0),(x0+410+i*190,0)],q);c.restore()
    g,k=1370,262;floor(c,g,INK);rect(c,534,0,12,H,CRE)
    h=ez(t,a+.55,1.5);h=h if t<99 else 1;top=1.86;y0=1.07
    yd=L(y0,top,h);Yd=g-yd*k;bob=.0
    lb=top-.56;rb=top+(BAR-COMTOP)                            # left bar sits under a sitting jumper; right bar is just above the dot
    for x,hb,dx in((270,lb,0),(810,rb,0)):
        o=pop(t,b-.05);v=V(x,g,k)
        c.save();c.rectangle(0 if x<540 else 546,0,534,H);c.clip()
        if o<=0:
            pass
        bar3(c,V(x,g,k),'far',hb)
        if x<540:p=lerp(STAND|dict(thA=-60,shA=-115,thB=-70,shB=-110,t1=80,t2=78,t3=82),SIT,ez(t,a+.5,.9))
        else:p=lerp(TAKE|dict(thA=230,shA=290),flight(.5)[0],ez(t,a+.5,1.3))
        man(c,x-14 if x>540 else x,Yd,k,p,vest=MUS if x<540 else ORG,shorts=INK if x<540 else MUS,sk=SKB if x<540 else SKA,hair=(.45,.22,.10) if x<540 else INK)
        bar3(c,V(x,g,k),'near',hb);c.restore()
    for x in(270,796):
        z=ez(t,a+.55,1.5);X=x-190 if x<540 else x+206;arrow(c,X,g-20,X,g-20-(g-20-Yd)*z,30,(1,.85,.05),1 if z>.02 else 0);dot(c,x,Yd,24,t)
    if h>.9:line(c,[(0,Yd),(W*ez(t,a+2.0,.4),Yd)],7,(1,.87,.1),1,dash=[24,16])
    tag(c,'YOUR LEGS LIFT THE DOT',330,pop(t,a+.9)*out(t,b),INK,MUS,108)
    if t>b-.05:
        for x,hb,s in((270,lb,'OLD BAR'),(810,rb,'NEW BAR')):
            pass
        q=pop(t,b+.05);tag(c,'SAME JUMP...',330,q*out(t,b+.72),CRE,INK,140);tag(c,'...HIGHER BAR!',330,pop(t,b+.75),INK,MUS,150)
        z=pop(t,b+.8)
        if z>0:
            for x,hb in((270,lb),(810,rb)):
                y=g-hb*k;rect(c,0 if x<540 else 546,y-5,534*min(1,z),10,CRE)
            y1,y2=g-lb*k,g-rb*k;arrow(c,540,y1-6,540,L(y1,y2,min(1,z))+4,40,MUS)
# ---- 5 the story
def crowd(c,t,y,col1,col2,rows=3,a=1):
    for r in range(rows):
        for i in range(13):
            h=(i*37+r*53)%7;x=-20+i*92+(r%2)*46;yy=y+r*74-abs(math.sin(t*5+h))*16
            rrect(c,x-36,yy,72,130,34,mix(col1,col2,(h%3)/2));disc(c,x,yy-20,30,(SKA,SKB,mix(SKA,SKB,.5))[h%3])
            if h%2:line(c,[(x-32,yy+30),(x-48,yy-52-10*math.sin(t*9+h))],15,(SKA,SKB,mix(SKA,SKB,.5))[h%3])
ROLL=P_(t1=4,t2=0,t3=-6,nk=-8,thA=184,shA=196,thB=170,shB=150,uaA=-95,faA=-70,uaB=-60,faB=-25,fc=-1)
def grid(c,t,a):
    for i in range(40):
        x,y=132+(i%8)*116.5,560+(i//8)*164;o=pop(t,a+.15+i*.014);on=i<28;f=ez(t,a+.95+i*.042,.16) if on else 0
        if o<=0:continue
        c.save();c.translate(x,y);c.scale(o*(1+.25*math.sin(math.pi*f)),o*(1+.25*math.sin(math.pi*f)));rrect(c,-52,-72,104,144,18,mix(mix(DTE,CRE,.14),MUS,f))
        if f>.5:line(c,[(-30,36),(-26,4),(-8,-22),(16,-18),(28,8)],19,INK);disc(c,31,30,13,INK);disc(c,2,16,7,ROSE)
        else:line(c,[(0,-22),(0,14)],22,mix(CRE,DTE,.35));line(c,[(-6,14),(-9,50)],11,mix(CRE,DTE,.35));line(c,[(6,14),(9,50)],11,mix(CRE,DTE,.35));disc(c,0,-46,13,mix(CRE,DTE,.35))
        c.restore()
def s_hist(c,t):
    a,b,d,e,f=T[11:16]
    if t<b-.12:                                                # seen from the front: he rolls over along the bar, face down
        rays(c,SAND,mix(SAND,CRE,.5),540,760,18,t);rect(c,0,1190,W,800,mix(SEP,SAND,.25));oval(c,540,1330,500,120,(.93,.83,.60));oval(c,540,1345,440,90,(.88,.76,.52))
        u=cl((t-a-1.35)/2.1);yb=800
        for x in(120,960):rect(c,x-13,yb-90,26,460,SEP);oval(c,x,yb+372,70,20,SEP)
        bar=lambda:(line(c,[(120,yb),(960,yb)],26,INK),line(c,[(120,yb),(960,yb)],16,CRE))
        if t>a+1.25:
            h=(u-.5)*2;Y=(yb-95)+430*h*h;X=L(470,600,u);Z=L(330,430,u);rot=L(50,-14,u)
            p={k:(v+rot if k!='fc' else v) for k,v in ROLL.items()}
            if u>=.42:bar()
            c.save()
            if u<.42:c.rectangle(0,0,W,1190);c.clip()                # still behind the bar, beyond the pit
            man(c,X,Y,Z,p,vest=(.80,.72,.55),shorts=SEP,sk=SKB,hair=(.35,.22,.13),smile=False)
            c.restore()
            if u<.42:bar()
            if u>.96:[disc(c,X+math.cos(i*.7)*260*ez(t,a+3.35,.4),Y+110-abs(math.sin(i*.7))*120*ez(t,a+3.35,.4),22,(.95,.86,.64),1-ez(t,a+3.5,.4)) for i in range(10)]
        else:bar()
        tag(c,'THE OLD WAY',330,pop(t,a+.1)*out(t,a+2.0),SEP,CRE,140);tag(c,'ROLL OVER, FACE DOWN',330,pop(t,a+2.05),INK,CRE,112)
    elif t<d-.12:                                              # hard pit turns to foam
        k=pop(t,b+1.25,.5);bands(c,[SKY,mix(SKY,CRE,.4),CRE,mix(SKY,CRE,.7)],540,1250,160,t);rect(c,0,1330,W,700,GRN);rect(c,0,1330,W,14,mix(GRN,DTE,.4))
        hh=430*k;im=b+.55
        if k<=0:rrect(c,110,1290,860,70,18,(.80,.66,.42));[disc(c,140+i*41,1296+(i*17)%22,7,mix(SAND,SEP,.4)) for i in range(20)]
        else:
            sq=46*math.exp(-max(0,t-b-2.0)*5)*abs(math.cos((t-b-2.0)*13)) if t>b+2.0 else 0;y=1340-hh+sq
            rrect(c,110,y,860,1345-y,60,TEAL);rrect(c,110,y,860,64,32,mix(TEAL,CRE,.35))
            for i in range(3):line(c,[(170,y+130+i*90*k),(910,y+130+i*90*k)],9,mix(TEAL,INK,.3))
        # he drops twice: thud, then boing
        p=LAND|dict(t1=-4,t2=-2,t3=4,nk=14,thA=62,shA=40,thB=74,shB=52)
        if t<b+1.2:
            u=cl((t-b+.1)/.65);y=L(420,1215,u*u);man(c,520,y,330,p|dict(nk=14+18*u),smile=False)
            if t>im:[line(c,[(540+math.cos(z)*330,1240+math.sin(z)*200),(540+math.cos(z)*420,1240+math.sin(z)*270)],16,ROSE,out(t,b+1.15)) for z in(-2.9,-2.4,-.8,-.3)]
            tag(c,'HARD PIT: OUCH!',330,pop(t,im)*out(t,b+1.25),ROSE,CRE,130)
        else:
            u=t-b-2.0;y=L(520,820,cl((t-b-1.35)/.65)**2) if u<0 else 820-210*abs(math.sin(u*4.2))*math.exp(-u*1.6)
            man(c,520,y-20,330,{q:(v+(0 if q=='fc' else 6*math.sin(t*7))) for q,v in p.items()})
            tag(c,'DEEP, SOFT FOAM!',330,pop(t,b+1.5),INK,MUS,130)
    elif t<e-.12:                                              # 1968
        rays(c,ORG,MUS,540,820,20,t);tx='1968'
        o=pop(t,d+.15);text(c,tx,540,1120,520,ROSE,font=TF,sc=o,out=34);text(c,tx,540,1120,520,DTE,font=TF,sc=o)
        crowd(c,t,1215,TEAL,ROSE);rect(c,0,1410,W,600,INK)
        v=V(500,1640,385);z=cl((t-d-1.35)/2.9);w=t>d+1.2
        if t<d+4.3:
            fly(c,v,.03+.95*z,vest=CRE,shorts=ROSE,sk=SKB,mat=None,show=0)
        tag(c,'AT THE OLYMPICS',330,pop(t,d+.25)*out(t,d+1.5),INK,CRE,124);tag(c,'BACKWARDS?!',330,pop(t,d+1.55)*out(t,d+4.0),ROSE,CRE,150);
        g=pop(t,d+4.05)
        if g>0:
            tag(c,'GOLD!',330,g,INK,(1,.85,.1),190);c.save();c.translate(540,830);c.rotate(.12*math.sin(t*6));c.scale(g,g);poly(c,[(-150,-320),(-50,-320),(40,-120),(-50,-100)],ROSE);poly(c,[(150,-320),(50,-320),(-40,-120),(50,-100)],TEAL)
            disc(c,0,60,212,INK);disc(c,0,60,196,(1,.80,.12));disc(c,0,60,156,(.93,.62,.08));text(c,'1',0,145,240,(1,.93,.5),font=TF);c.restore()
    elif t<f-.1:
        bands(c,[DTE,mix(DTE,TEAL,.35)],540,1000,190,t);grid(c,t,e)
        n=int(round(28*cl((t-e-.95)/1.25)));tag(c,'THE NEXT GAMES',330,pop(t,e+.05)*out(t,e+.95),CRE,INK,130);tag(c,f'{n} OUT OF 40!',330,pop(t,e+1.0),MUS,INK,160)
    else:
        rays(c,ROSE,mix(ROSE,ORG,.6),540,880,16,t);v=V(520,1670,410);fly(c,v,.42+.16*ez(t,f,1.9),vest=CRE,shorts=TEAL,sk=SKB,mat=None,show=0)
        tag(c,'THE FOSBURY',300,pop(t,f+.15),INK,CRE,140);tag(c,'FLOP!',525,pop(t,f+1.0),MUS,INK,170)
# ---- 6 would you?
def s_end(c,t):
    a=T[16];bands(c,[MUS,(.99,.79,.36),CRE,(.99,.79,.36)],760,900,170,t);v=V(640,1380,262);floor(c,v.g-60,DTE,mix(DTE,TEAL,.4))
    mat3(c,v,x1=1.45,col=ROSE,h=.8+.02*math.sin(t*5));bar3(c,v,'far')
    q=math.sin((t-a)*6);p=STAND|dict(uaA=-60+12*q,faA=40+25*q,uaB=-120,faB=-60,nk=90+6*math.sin(t*3),thA=-82-3*q,shA=-96+3*q)
    J=joints(p);lo=min(J['ftA'][1],J['ftB'][1]);man(c,*v.p(-1.42,J['com'][1]-lo+.085+.03*abs(q)),262,p);bar3(c,v,'near')
    if t>a+.4:
        for i,(x,y,s,bg,col) in enumerate(((270,620,'YES!',TEAL,CRE),(790,620,'NO WAY!',INK,CRE))):
            tag(c,s,y,pop(t,a+2.35+i*.35)*(1+.05*math.sin(t*9+i*3)),bg,col,120,x,420,-.07 if i==0 else .06)
    tag(c,'WOULD YOU DARE?',330,pop(t,a+.05)*(1+.012*math.sin(t*8)),ROSE,CRE,146)
    tag(c,'BIG SOFT MAT = A MUST!',1310,pop(t,a+.8),CRE,INK,58,800,480,0)
B=[0,T[3]-.14,T[6]-.14,T[9]-.14,T[11]-.14,T[16]-.14,E[16]+.8]
SC=[s_hook,s_bal,s_flop,s_lift,s_hist,s_end]
def frame(t,surf):
    c=C.Context(surf);c.scale(S,S);i=max(j for j in range(len(SC)) if t>=B[j]);c.save();SC[i](c,t);c.restore();grain(c);caption(c,t)
def sheets(ts,name='sheet'):
    im=[]
    for t in ts:
        s=C.ImageSurface(C.FORMAT_ARGB32,W*S,H*S);frame(t,s)
        m=cv2.resize(np.frombuffer(s.get_data(),np.uint8).reshape(H*S,W*S,4)[...,:3],(450,800),interpolation=cv2.INTER_AREA).copy();cv2.putText(m,'%.1f'%t,(5,25),0,.7,(0,0,0),2);im.append(m)
    while len(im)%8:im.append(im[0]*0)
    for k in range(len(im)//8):cv2.imwrite(f'{name}{k}.jpg',np.vstack([np.hstack(im[k*8:k*8+4]),np.hstack(im[k*8+4:k*8+8])]))
if __name__=='__main__':
    import sys
    sheets([float(x) for x in sys.argv[1:]] or [.03,.9,1.8,3.0,4.3,5.4,T[3]+.7,T[3]+2.8, T[4]+1,T[4]+2.6,T[5]+.5,T[5]+1.3,T[5]+3,T[6]+.3,T[6]+1,F0-.03,
      F0+.5,F0+.95,T[7]-.2,T[7]+.5,T[7]+1.2,T[7]+2,T[8]+1,T[8]+2.3, T[8]+3.6,T[9]+.3,T[9]+1.3,T[9]+3,T[10]+.4,T[10]+1.4,T[11]+.5,T[11]+1.8,
      T[11]+2.4,T[11]+3.2,T[12]+.3,T[12]+.9,T[12]+2.1,T[12]+2.6,T[13]+.8,T[13]+2.2, T[13]+3,T[13]+4.6,T[14]+.8,T[14]+2.8,T[15]+.5,T[15]+1.4,T[16]+1,T[16]+3.4])
