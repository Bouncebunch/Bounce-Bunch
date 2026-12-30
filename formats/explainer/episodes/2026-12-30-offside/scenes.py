from lib import *
def out(t,a,d=.14):return 1-ez(t,a-d,d)
def draw(c,m,items):
    for y,f in sorted(items,key=lambda q:q[0]):f()
def P(c,m,x,y,col,**k):return (y,lambda:at(c,m,x,y,col,**k))
def Bl(c,m,x,y,z=0,spin=0):return (y+.05,lambda:wball(c,m,x,y,z,spin))
DEF=[(-11.3,31,SK2,(.08,.05,.05)),(-4.5,29.5,SK1,(.80,.52,.20)),(5,30.5,SK3,(.10,.07,.06)),(11.3,31.5,SK1,(.35,.18,.08))]
ST=dict(sk=SK3,hair=(.12,.07,.06))
def arc(a,b,u,h):return (L(a[0],b[0],u),L(a[1],b[1],u),h*4*u*(1-u))
def gap(c,m,o,a=11,b=28):
    if o<=0:return
    x0,y0=m.p(-.6,b);x1,y1=m.p(-.6,a);ym=(y0+y1)/2;arrow(c,x0,ym,x0,L(ym,y0,o),20,CREAM);arrow(c,x0,ym,x0,L(ym,y1,o),20,CREAM)
def bubble(c,t,o,up=0,y=1130):
    if o<=0:return
    c.save();c.translate(540,y);c.scale(o,o);disc(c,0,0,262,INK);disc(c,0,0,246,KEEP);c.new_path();c.arc(0,0,246,0,7);c.clip()
    for i in range(8):
        a=i*math.pi/4+t*.3;poly(c,[(0,0),(400*math.cos(a),400*math.sin(a)),(400*math.cos(a+.39),400*math.sin(a+.39))],(1,.86,.35))
    man(c,-20,250,470,(.16,.16,.22),sk=SK1,hair=(.55,.55,.60),face='smile',arms=(.3,.55+.05*math.sin(t*5)),flag=t*4,shorts=(.10,.10,.14),look=math.sin(t*6));c.restore()
A1,A2,A3=1.35,1.95,2.45                       # ball arrives, shot, goal
def s_hook(c,t):
    m=Cam();pitch(c,m,t,A3<t<T[2]);f=T[2]-.05;tt=min(t,f)
    goal(c,m,ez(tt,A3-.03,.1)*(1-.6*ez(tt,A3+.1,.5)),4.2)
    s0=(-26,24);s1=(3,10)
    if tt<A1:b=arc(s0,s1,cl((tt+.35)/(A1+.35)),7)
    elif tt<A2:b=(3,10,0)
    elif tt<A3:u=(tt-A2)/(A3-A2);b=(L(3,4.2,u),L(10,-1.6,u),2.6*u)
    else:b=(4.2,-1.6,2.6*(1-ez(tt,A3,.35)))
    dv=ez(tt,A2+.1,.35);it=[]
    sh=A2-.15<tt<A2+.25
    st=dict(view='b',num='9') if A1-.1<tt<A3 else dict(view='f',face='smile')
    arms=(2.7+.25*math.sin(tt*13),2.7-.25*math.sin(tt*13)) if tt<A1-.1 or tt>A3 else (.8,.8)
    it.append(P(c,m,2.2 if tt>A1-.1 else 2.6,11,COR,arms=arms,legs=((0,0),(.08,.14)) if sh else None,**st,**ST))
    kx=-1.6*dv;it.append(P(c,m,kx,1.6,KEEP,sk=SK1,face='o',arms=(1.7,1.7) if dv<.1 else (2.5,2.3)))
    for i,(x,y,sk,h) in enumerate(DEF):
        r=cl((tt-.5)/2.);it.append(P(c,m,x,y-1.6*r,BLU,view='b',sk=sk,hair=h,num=str(i+2),run=tt*12+i if tt>.5 else None))
    bb=Bl(c,m,*b,spin=tt*12)
    if b[1]<0:bb[1]();draw(c,m,it)
    else:draw(c,m,it+[bb])
    gap(c,m,ez(t,.35,.35)*out(t,A2))
    text(c,'OFFSIDE?',540,350,170,WH,out=28,sc=(.85+.15*pop(t,-.1,.25))*out(t,A3-.05))
    text(c,'GOAL!',540,350,200,KEEP,out=30,sc=pop(t,A3)*out(t,T[2]))
    bubble(c,t,pop(t,T[1]+.05)*out(t,T[2]+.05));label(c,'FLAG STAYS DOWN',540,1385,50,pop(t,T[1]+.55)*out(t,T[2]+.05))
    if t>f:
        rect(c,0,0,W,H,DKP,.45*ez(t,f,.2));text(c,"WHY ISN'T HE",540,740,112,WH,out=24,sc=pop(t,T[2]+.05));text(c,'OFFSIDE?',540,920,172,KEEP,out=30,sc=pop(t,T[2]+.65)*(1+.03*math.sin(t*9)))
def chip(c,t,n,s,a,e=1e9):
    q=pop(t,a)*out(t,e)
    if q<=0:return
    c.save();c.translate(540,300);c.scale(q,q);c.select_font_face('Archivo Black');c.set_font_size(86);w=c.text_extents(s)[4]+150;k=min(1,960/w);c.scale(k,k)
    rr(c,-w/2-20,-88,w+40,150,75);c.set_source_rgb(*INK);c.fill();disc(c,-w/2+55,-13,58,KEEP);text(c,n,-w/2+55,20,92,INK);text(c,s,-w/2+135,18,86,WH,al='l');c.restore()
def s_half(c,t):
    m=Cam(0,12);pitch(c,m,t);a=T[3];b=T[4];g=ez(t,a+1.7,.4);bk=ez(t,b+.0,1.1)
    band(c,m,0,HALF,COR,.7*g*(1-.6*bk));band(c,m,HALF,75,GRN,.55*ez(t,b+.1,.4));goal(c,m)
    seg(c,m,(-20,HALF),(20,HALF),.6,WH)
    y=L(41,51,bk);r=0<bk<1
    X,Y=m.p(0,20)
    text(c,"OPPONENTS' HALF",540,690,80,WH,out=20,sc=pop(t,a+1.85)*out(t,b))
    draw(c,m,[P(c,m,0,1.6,KEEP,sk=SK1),P(c,m,0,y,COR,view='f' if t>b-.05 else 'b',num='9',run=t*13 if r else None,face='smile',arms=(2.7,2.7) if bk>=1 else (.35,.35),**ST)])
    chip(c,t,'1','WHICH HALF?',a+1.1,b+.75);q=pop(t,a+2.4)*out(t,b)
    label(c,'COULD BE OFFSIDE',*[540,1118],50,q,BAD)
    stamp(c,'SAFE!',540,320,150,GRN,pop(t,b+.85,.28));text(c,'THREE CHECKS',540,320,110,WH,out=24,sc=pop(t,a+.02)*out(t,a+1.1))
D2=(-7.5,17)
def crowd2(c,m,t,sx,sy,**k):
    return [P(c,m,-1,1.8,KEEP,sk=SK1),P(c,m,*D2,BLU,sk=SK2,hair=(.08,.05,.05)),P(c,m,12.3,23,BLU,sk=SK1,hair=(.80,.52,.20)),P(c,m,-12.8,24,BLU,sk=SK3)]
def badge(c,m,x,y,n,s,o,col):
    X,Y=m.p(x,y,PH+1.6)
    if o>0:disc(c,X,Y-20,46*o,WH);disc(c,X,Y-20,39*o,col);text(c,n,X,Y+4,64,WH,sc=o)
    return X,Y
def s_line(c,t):
    m=Cam();pitch(c,m,t);a,b,d,e=T[5:9];bk=ez(t,e+.0,.75);sy=L(9.5,D2[1],bk);on=bk>.97
    yb=ez(t,a+1.0,.4)*out(t,b);z=ez(t,b+.8,.35)
    if yb>0:band(c,m,0,34.5,KEEP,.28*yb)
    if z>0:band(c,m,0,D2[1],GRN if on else BAD,(.4 if on else .62)*z)
    goal(c,m);beam(c,m,34.5,KEEP,yb);beam(c,m,D2[1],GRN if on else BAD,z)
    it=crowd2(c,m,t,0,0)+[P(c,m,7,sy,COR,view='f' if t>e-.1 and not on else 'b',num='9',run=t*13 if 0<bk<1 else None,**ST),P(c,m,-1.6,36.5,COR,view='b',num='8',sk=SK1,hair=(.75,.30,.12)),Bl(c,m,1.2,34.5)]
    draw(c,m,it)
    chip(c,t,'2','WHERE IS HE?',a-.05,b+.1);chip(c,t,'2','PAST THE LINE?',b+.1,d+.0)
    q=pop(t,b+1.3)*out(t,e)
    if q>0:X,Y=m.p(7,9.5);label(c,'OFFSIDE POSITION',X-50,Y+62,40,q,BAD)
    o=pop(t,d+.35);X,Y=badge(c,m,-1,1.8,'1','',o*out(t,e+.1),INK);label(c,'LAST',X+130,Y,40,o*out(t,e+.1))
    o=pop(t,d+2.6);X,Y=badge(c,m,*D2,'2','',o,INK);label(c,'2nd LAST',X+8,m.p(*D2)[1]+70,42,o)
    text(c,'FIND THE LAST TWO',540,320,86,WH,out=20,sc=pop(t,d+.1)*out(t,e))
    stamp(c,'LEVEL = ONSIDE',540,320,96,GRN,pop(t,e+.8,.28))
KT=T[10]+1.35
def s_time(c,t):
    m=Cam();pitch(c,m,t);a,b,d=T[9:12];go=d+.45
    # his run-up is timed so that he is exactly level at the pass
    tr=t if t<KT else KT if t<go else KT+(t-go)
    u=cl((tr-a)/(KT-a));fr=KT<=t<go;v=max(0,tr-KT)
    sy=L(23,D2[1],u) if v<=0 else max(6,D2[1]-9*v);sx=7
    dy=D2[1]-max(0,v-.35)*4.5
    k=cl(v/1.15);bx=L(1.2,7,k);by=L(34.5,8.2,k) if v>0 else 34.5
    if v>1.15:by=sy-1.6;bx=7
    col=GRN
    if t>=KT:beam(c,m,D2[1],GRN,1);goal(c,m)
    else:goal(c,m)
    it=[P(c,m,-1,1.8,KEEP,sk=SK1,face='o' if v>0 else 'smile',arms=(1.4,1.4) if v>0 else (.35,.35)),P(c,m,D2[0],dy,BLU,view='f' if v<.35 else 'b',num='2',sk=SK2,hair=(.08,.05,.05),run=tr*12 if v>.35 else None,face='o' if v>0 else 'smile'),
        P(c,m,12.3,23,BLU,sk=SK1,hair=(.80,.52,.20)),P(c,m,-12.8,24,BLU,sk=SK3),P(c,m,sx,sy,COR,view='b',num='9',run=tr*13,**ST),
        P(c,m,-.9,36.5,COR,view='b',num='8',sk=SK1,hair=(.75,.30,.12),legs=((0,0),(.10,.14)) if KT-.08<=tr<KT+.25 else None,arms=(.9,.9) if KT-.08<=tr<KT+.25 else (.35,.35)),Bl(c,m,bx,by,3.2*4*k*(1-k)*(v>0),tr*9)]
    if v>.15:it.append(P(c,m,7,D2[1]+.02,COR,view='b',num='9',a=.35,**ST))
    draw(c,m,it)
    if v>.5:X,Y=m.p(7,D2[1]);label(c,'HE WAS HERE',X-35,Y+62,40,pop(v,.5),GRN)
    chip(c,t,'3','WHEN?',a-.05,KT)
    if fr:
        o=ez(t,KT,.12);line(c,[(70,470),(1010,470),(1010,1405),(70,1405),(70,470)],16*o,WH,1,None,0)
        rect(c,0,0,W,462,DKP,.35);rect(c,0,1413,W,H,DKP,.35)
        text(c,'FREEZE!',540,330,170,KEEP,out=28,sc=pop(t,KT));X,Y=m.p(7,D2[1]);label(c,'LEVEL',X,Y+62,44,pop(t,KT+.35),GRN)
        X,Y=m.p(1.2,34.5);ring(c,X,Y-20,60+6*math.sin(t*12),9,KEEP)
        rect(c,0,0,W,H,WH,.9*(1-ez(t,KT,.22)))
    stamp(c,'STILL ONSIDE',540,320,108,GRN,pop(t,go+1.1,.28))
def s_body(c,t):
    a,b=T[12],T[13];rect(c,0,0,W,H,PEACH)
    for i in range(12):
        q=i*math.pi/6+t*.05;poly(c,[(540,900),(540+1500*math.cos(q),900+1500*math.sin(q)),(540+1500*math.cos(q+.26),900+1500*math.sin(q+.26))],(1,.85,.70))
    f=b+1.2;g=b+3.0;sl=ez(t,f-.05,.35);h=880;x=L(540,400,sl);y=1370
    pt=ez(t,f+.15,.3)*out(t,g+.12,.25);to=ez(t,g+.2,.25);lx=x+.30*h
    if t>f:
        rect(c,lx,470,W-lx,920,BAD if to>.8 else GRN,.22*sl);line(c,[(lx,470),(lx,1390)],14,BAD if to>.8 else GRN,sl,[34,20],0)
        text(c,'GOAL',895,560,60,INK,sl);arrow(c,825,615,965,615,20,INK,sl)
    red=t>b-.02
    man(c,x,y,h,COR,arms=(L(.55,.3,sl),L(L(.55,.15,ez(t,g,.25)),1.5,pt) if t>f else .55),legs=((0,0),(.17*to,.03*to)),finger=pt>.2,armcol=(.72,.70,.78) if red else None,face='smile' if to<.6 else 'o',look=1 if t>f else 0,**ST)
    for i,(s,yy,tm,xx) in enumerate((('HEAD',-.82,1.15,165),('BODY',-.47,1.55,165),('FEET',-.04,2.05,165))):
        q=pop(t,a+tm)*out(t,f)
        if q>0:
            Y=y+yy*h;label(c,s,xx,Y+18,54,q,GRN);
            if q>.6:arrow(c,xx+115,Y,x-(.20,.11,.20)[i]*h,Y,18,GRN)
    q=pop(t,b+.35)*out(t,f)
    if q>0:label(c,'ARMS',925,880,54,q,BAD);arrow(c,900,912,800,985,18,BAD)
    text(c,'WHAT COUNTS?',540,320,104,WH,out=26,sc=pop(t,a+.05)*out(t,b));text(c,"ARMS DON'T COUNT",540,320,84,WH,out=24,sc=pop(t,b+.1)*out(t,f))
    stamp(c,'FINGER: ONSIDE',540,330,92,GRN,pop(t,f+.45,.28)*out(t,g+.05));stamp(c,'TOE: OFFSIDE',540,330,100,BAD,pop(t,g+.35,.25))
def s_inv(c,t):
    m=Cam();a,b=T[14],T[15];Z=1.25;two=t>=b-.08;s=b+1.45 if two else a+1.35;e=s+.5
    c.save();c.translate(540,500);c.scale(Z,Z);c.translate(-540,-540);pitch(c,m,t,e<t and not two)
    gx=4.4;goal(c,m,ez(t,e-.03,.1)*(1-.6*ez(t,e+.1,.5)),gx);D=16
    band(c,m,0,D,BAD,.6);beam(c,m,D,BAD,.999)
    S0=(4,24)
    if t<s:p=(*S0,0)
    elif t<e:u=(t-s)/(e-s);p=(L(S0[0],gx,u),L(S0[1],-1.6,u),2.8*u)
    else:p=(gx,-1.6,2.8*(1-ez(t,e,.35)))
    kd=ez(t,s+.12,.3) if not two else 0
    it=[P(c,m,-1.4*0+2.2*kd,1.6,KEEP,sk=SK1,face='o',arms=(1.3,1.3+kd),look=(-1 if math.sin(t*9)<0 else 1) if two else 0),P(c,m,11,D,BLU,sk=SK2,hair=(.08,.05,.05),view='f'),
        P(c,m,2.4,25.5,COR,view='b',num='8',sk=SK1,hair=(.75,.30,.12),legs=((0,0),(.10,.14)) if s-.1<t<s+.25 else None)]
    if two:it.append(P(c,m,.9,6,COR,view='b',num='9',arms=(1.55+.1*math.sin(t*8),1.55-.1*math.sin(t*8)),**ST))
    else:it.append(P(c,m,-10,8,COR,view='f',face='smile',arms=(.35,2.65+.3*math.sin(t*8)),**ST))
    bb=Bl(c,m,*p,spin=t*11)
    if p[1]<0:bb[1]();draw(c,m,it)
    else:draw(c,m,it+[bb])
    c.restore()
    if not two:
        text(c,'JUST STANDING?',540,320,100,WH,out=24,sc=pop(t,a+.05)*out(t,e+.05));stamp(c,'NO OFFENCE',540,330,120,GRN,pop(t,e+.1,.28))
        X,Y=m.p(-10,8);X=540+(X-540)*Z;Y=500+(Y-540)*Z;label(c,'HELLO MUM!',X+30,Y+70,40,pop(t,a+.6))
    else:
        text(c,'GETTING INVOLVED',540,320,84,WH,out=24,sc=pop(t,b+.05)*out(t,e+.0));stamp(c,'OFFSIDE!',540,330,140,BAD,pop(t,e+.05,.28))
        X,Y=m.p(0,1.6,PH);X=540+(X-540)*Z;Y=500+(Y-540)*Z;label(c,"CAN'T SEE!",X-235,Y+40,44,pop(t,b+.7)*out(t,e+.05),KEEP,INK)
TH=T[17]+1.15
def s_ans(c,t):
    a,b,d=T[16:19]
    if t<d-.08:
        m=Cam(L(0,-9,ez(t,b-.1,.45)));pitch(c,m,t);goal(c,m);u=cl((t-TH)/.95)
        S0=(-19.8,25.2);it=[P(c,m,-1,1.6,KEEP,sk=SK1)]
        for i,(x,y,sk,h) in enumerate(DEF):it.append(P(c,m,x if i else -9.5,y,BLU,view='b' if t<TH+.3 else 'b',sk=sk,hair=h,num=str(i+2)))
        w=pop(t,b-.05,.2);up=2.95 if t<TH else L(2.95,1.9,ez(t,TH,.2))
        it.append(P(c,m,3,10,COR,view='f',face='smile',arms=(2.7+.25*math.sin(t*13),2.7-.25*math.sin(t*13)),**ST))
        X,Y=m.p(-20.9,25);it.append((25,lambda:man(c,X,Y,PH*m.k(25)*1.15,COR,view='f',look=1,sk=SK1,hair=(.75,.30,.12),arms=(up,up))))
        z0=PH*1.15+.2
        if u<1:p=(L(-20.9,3,u),L(25,10,u),z0*(1-u)+6*4*u*(1-u)*.8)
        else:p=(3.2,11.2,0)
        draw(c,m,it+[(p[1]+.1,lambda:wball(c,m,*p,spin=t*9 if 0<u<1 else 1))])
        gap(c,m,ez(t,a+.9,.35)*out(t,b))
        text(c,'WAY PAST THEM!',540,320,98,WH,out=24,sc=pop(t,a+1.0)*out(t,b));text(c,'OUR STRIKER',540,320,112,KEEP,out=24,sc=pop(t,a+.05)*out(t,a+.98))
        text(c,'IT CAME FROM...',540,320,100,WH,out=24,sc=pop(t,b+.05)*out(t,TH-.02));text(c,'A THROW-IN!',540,330,128,KEEP,out=28,sc=pop(t,TH))
    else:
        rect(c,0,0,W,H,LIL)
        for i in range(-3,14):poly(c,[(i*170,0),(i*170+85,0),(i*170-415,H),(i*170-500,H)],(.54,.46,.86))
        stamp(c,'NO OFFSIDE',540,330,130,GRN,pop(t,d+2.05,.28));text(c,'STRAIGHT FROM...',540,320,92,WH,out=22,sc=pop(t,d+.02)*out(t,d+2.05))
        for i,(s,tm) in enumerate((('THROW-IN',.1),('GOAL KICK',.75),('CORNER',1.35))):
            q=pop(t,d+tm)
            if q<=0:continue
            c.save();c.translate(540,585+i*300);c.scale(q,q);rr(c,-450,-130,900,260,40);c.set_source_rgb(*CREAM);c.fill();c.save();rr(c,-430,-110,290,220,28);c.clip();rect(c,-440,-120,310,240,PI)
            if i==0:rect(c,-440,60,310,12,WH);man(c,-285,96,165,COR,sk=SK1,hair=(.75,.30,.12),arms=(2.95,2.95));sball(c,-285,-92+0,20,1)
            elif i==1:
                line(c,[(-440,20),(-190,20),(-190,-130)],10,WH);man(c,-330,85,150,KEEP,sk=SK1,view='b',legs=((0,0),(.12,.12)));sball(c,-265,60,22,1)
            else:
                line(c,[(-390,-130),(-390,70),(-100,70)],10,WH);c.new_path();c.arc(-390,70,85,-math.pi/2,0);c.set_line_width(8);c.set_source_rgb(*WH);c.stroke();line(c,[(-390,72),(-390,-70)],9,INK);poly(c,[(-390,-72),(-310,-45),(-390,-18)],COR);sball(c,-345,46,22,1)
            c.restore();text(c,s,-105,26,76,INK,al='l');c.restore()
            k=pop(t,d+2.1+i*.1)
            if k>0:X,Y=930,480+i*300;disc(c,X,Y,46*k,GRN);line(c,[(X-20*k,Y+2),(X-5*k,Y+18*k),(X+22*k,Y-16*k)],12,WH)
def s_end(c,t):
    a=T[19];rect(c,0,0,W,H,KEEP)
    for i in range(16):
        q=i*math.pi/8+t*.12;poly(c,[(540,930),(540+1600*math.cos(q),930+1600*math.sin(q)),(540+1600*math.cos(q+.2),930+1600*math.sin(q+.2))],(1,.85,.33))
    up=ez(t,a+.75,.3)*(1-ez(t,a+1.75,.3));disc(c,540,1450,420,PI)
    man(c,570,1400,L(700,720,up),(.16,.16,.22),sk=SK1,hair=(.55,.55,.60),face='o' if up>.5 else 'smile',arms=(.35,L(.3,2.95,up)),flag=t*5,shorts=(.10,.10,.14),look=math.sin(t*3))
    text(c,'FLAG UP?',540,330,170,WH,out=30,sc=pop(t,a+.05)*(1+.02*math.sin(t*8)))
    label(c,'UP',165,760,66,pop(t,a+.8),BAD);label(c,'DOWN',165,900,66,pop(t,a+1.75),GRN)
B=[0,T[3]-.12,T[5]-.12,T[9]-.12,T[12]-.12,T[14]-.12,T[16]-.12,T[19]-.12,E[19]+.75]
SC=[s_hook,s_half,s_line,s_time,s_body,s_inv,s_ans,s_end]
def frame(t,surf):
    c=C.Context(surf);c.scale(S,S);i=max(j for j in range(len(SC)) if t>=B[j]);c.save();SC[i](c,t);c.restore();caption(c,t)
if __name__=='__main__':
    print(B,len(T))
    ts=[.03,.9,1.8,2.6,T[1]+1.2,T[2]+1.3,T[3]+.8,T[3]+2.8,T[4]+.6,T[4]+1.8,T[5]+1.7,T[6]+1.9,T[7]+1.2,T[7]+3.3,T[8]+.4,T[8]+1.4,
        T[9]+1,KT-.1,KT+.7,T[11]+1.1,T[11]+2.3,T[12]+2.4,T[13]+.8,T[13]+2.4,T[13]+4.1,T[14]+1.1,T[14]+2.4,T[15]+1.3,T[15]+2.6,T[16]+1.8,TH-.2,TH+.5,T[18]+.4,T[18]+2.7,T[19]+.5,T[19]+1.4,E[19],T[8]+1.75,A1+.1,T[10]+.3]
    im=[]
    for t in ts:
        s=C.ImageSurface(C.FORMAT_ARGB32,W*S,H*S);frame(t,s)
        im.append(cv2.resize(np.frombuffer(s.get_data(),np.uint8).reshape(H*S,W*S,4)[...,:3],(450,800),interpolation=cv2.INTER_AREA))
    for k in range(5):cv2.imwrite(f'sheet{k}.jpg',np.vstack([np.hstack(im[k*8:k*8+4]),np.hstack(im[k*8+4:k*8+8])]))
