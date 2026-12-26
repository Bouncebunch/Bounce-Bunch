from lib import *
def out(t,a,d=.14):return 1-ez(t,a-d,d)
PC=20.9;R=11*PC;LW=12*PC;OV=1.17*PC            # px per cm from above; ball radius, line width, the 11.7 mm still overlapping
YL=1010                                        # goal-side edge of the line
def sliver(c,t,a,cx,cy,r,yl,o=1):
    """red highlight on the part of the ball still above the line"""
    c.save();c.rectangle(0,yl,W,400);c.clip();disc(c,cx,cy,r,HOT,.9*o);c.restore()
def measure(c,t,a,big=1):
    """zoomed view: ball edge, line edge and the 11.7 mm between them"""
    q=pop(t,a,.35)
    if q<=0:return
    c.save();c.translate(540,1010);c.scale(q,q);c.arc(0,0,340,0,7);c.clip_preserve();c.set_source_rgb(*GR2);c.fill()
    z=6.;o=OV*z;rect(c,-400,-o/2,800,600,WH);cy=-o/2+o-R*z
    c.save();topball(c,0,cy,R*z,.6);c.restore()
    c.save();c.rectangle(-400,-o/2,800,500);c.clip();disc(c,0,cy,R*z,HOT);c.restore()
    line(c,[(-400,-o/2),(400,-o/2)],8,INK,1,[24,16],0)
    for d in(-1,1):arrow(c,0,0,0,d*(o/2-3),12,WH)
    c.restore()
    c.save();c.translate(540,1010);c.scale(q,q);ring(c,0,0,346,22,INK);ring(c,0,0,346,8,LEM);c.restore()
def s_hook(c,t):
    turf(c);z=1+.05*ez(t,0,5);c.save();c.translate(540,YL);c.scale(z,z);c.translate(-540,-YL)
    topline(c,YL,LW)
    u=cl((t+.25)/1.15);e=1-(1-u)**2.2;cy=L(YL+520,YL+OV-R,e)
    for i in range(3):disc(c,540-8,cy+14,R*(1.03+i*.03),(0,.1,.05),.12)
    topball(c,540,cy,R,(1-e)*5);
    if t>T[1]:sliver(c,t,T[1],540,cy,R,YL,ez(t,T[1]+.1,.2))
    c.restore()
    text(c,'GOAL?',540,360,190,WH,out=28,sc=pop(t,.02,.25)*out(t,.95))
    stamp(c,'NOT A GOAL',540,370,116,HOT,pop(t,.98,.28)*out(t,T[1]+.1))
    m=T[1]+.55;q=ez(t,m-.05,.3)
    if t<T[2]-.05:measure(c,t,m)
    text(c,'LESS THAN 12 mm',540,370,98,LEM,out=22,sc=pop(t,T[1]+.12)*out(t,T[2]))
    if t<T[2]-.05 and t>m+.3:label(c,'STILL ON THE LINE',540,1240,46,pop(t,m+.35),HOT)
    text(c,'HOW DO WE',540,330,118,WH,out=24,sc=pop(t,T[2]+.05));text(c,'KNOW?',540,480,160,LEM,out=26,sc=pop(t,T[2]+.6))
def s_rule(c,t):
    if t<T[4]-.08:            # rolls all the way across
        turf(c);topline(c,YL,LW);a=T[3]+.6;u=ez(t,a,2.3);cy=L(1212,YL-R-46,u)
        disc(c,532,cy+16,R*1.04,(0,.1,.05),.25);topball(c,540,cy,R,u*3)
        ok=cy+R<YL
        text(c,'WHOLE BALL',540,300,120,WH,out=24,sc=pop(t,T[3]+1.0));text(c,'WHOLE LINE',540,430,120,LEM,out=24,sc=pop(t,T[3]+2.0))
        line(c,[(0,YL),(W,YL)],10,LIME if ok else HOT,1,[34,20],0)
        for y in(YL-34,):text(c,'MUST CLEAR THIS EDGE' if not ok else 'NOW IT COUNTS',40,y,38,INK if 0 else WH,ez(t,T[3]+.3)*(1 if cy-R>YL-20 or ok else 0),al='l',out=12)
        if ok:stamp(c,'GOAL!',800,1150,92,(.12,.62,.28),pop(t,a+2.1,.25))
    elif t<T[5]-.08:          # half on, half off
        turf(c);topline(c,YL,LW);cy=YL+6
        disc(c,532,cy+16,R*1.04,(0,.1,.05),.25);topball(c,540,cy,R,.4);sliver(c,t,0,540,cy,R,YL,.65*ez(t,T[4]+.4))
        line(c,[(0,YL),(W,YL)],10,HOT,1,[34,20],0);stamp(c,'NO GOAL',540,380,140,HOT,pop(t,T[4]+.75,.28))
    else:                     # side view, cut-away
        gy=1090;r=250;xl=470;w=273;ov=r*1.17/11;cx=xl-ov+r;ground(c,gy,xl,w)
        for i in range(8):line(c,[(xl+90+i*90,560),(xl+90+i*90,gy)],5,WH,.45)
        for i in range(6):line(c,[(xl+90,560+i*95),(W,560+i*95)],5,WH,.45)
        shadow(c,cx,gy+8,190);roll=ez(t,T[5]-.05,.55);x=L(cx-420,cx,roll);sball(c,x,gy-r,r,-(1-roll)*1.7+.4)
        text(c,'SIDE VIEW',540,250,54,INK,ez(t,T[5]+.2),font='Archivo Black')
        stamp(c,'STILL NO GOAL',540,370,96,HOT,pop(t,T[5]+.45,.28))
        q=pop(t,T[5]+1.5);line(c,[(cx-8,gy+5),(cx+8,gy+5)],16,LEM,cl(q))
        if q>0:arrow(c,cx+30,gy+190*1,cx+4,gy+32,22,LEM,cl(q));label(c,'TOUCHING GRASS',710,1335-40,50,q,LEM,INK)
        label(c,'LINE',xl-w/2,gy+95,48,pop(t,T[5]+.8),WH,INK)
        h=ez(t,T[6]+.15,.35);line(c,[(xl,gy),(xl,L(gy,gy-560,h))],10,HOT,1,[30,18],0)
        if h>0:
            c.save();c.rectangle(0,0,xl,gy);c.clip();disc(c,cx,gy-r,r,HOT,.9*h);c.restore()
            g=pop(t,T[6]+.9);label(c,'OVERHANG',225,gy-r-180,56,g,HOT)
            if g>.5:arrow(c,250,gy-r-135,xl-ov-12,gy-r-15,24,HOT)
K=250;GY=1110;XL=610;BR=36;WB=T[7]+3.1        # 2010: bar hit
BAR=(XL-26,GY-2.44*K+BR-4)
def s_wc(c,t):
    if t<T[9]-.1:
        ground(c,GY,XL,.12*K,(.99,.80,.50));P1=(XL+118,GY-BR);D=WB+1.0;O=(XL-240,GY-300);t2=T[8]+2.05
        kick=T[7]+2.25;S0=(205,GY-BR)
        rip=0;sidegoal(c,XL,GY,K)
        # flight: strike, bar, down behind the line, spin back out
        if t<kick:p=S0
        elif t<WB:u=(t-kick)/(WB-kick);p=(L(S0[0],BAR[0],u),L(S0[1],BAR[1],u)-60*math.sin(math.pi*u))
        else:
            w=T[8]+.75
            # slow motion once the bar is hit, so the bounce lands on the words
            if t<w:u=(t-WB)/(w-WB);p=(L(BAR[0]+4,P1[0],u),L(BAR[1],P1[1],u**1.5))
            else:u=cl((t-w)/1.05);p=(L(P1[0],XL-330,u),GY-BR-330*4*u*(1-u)*(.55))
        X=[(q,) for q in()]
        d=GY-p[1];shadow(c,p[0],GY+10,34,.3*cl(1-d/700)+.05)
        run_=cl((t-T[7]+.1)/2.2);mx=L(-120,118,run_)
        if t<kick-.12:man(c,mx,GY+14,235,run(t*13),face='smile',lean=.12)
        else:
            k=ez(t,kick-.12,.14)*(1-ez(t,kick+.45,.3));sad=t>T[8]+2.2
            up=t>T[8]+.7 and not sad
            man(c,118,GY+14,235,((-.35,-.6),(1.15*k+.1,1.0*k-.02)),((2.7,2.9),(2.6,2.8)) if up or sad else ((.7,1.6),(-.7,-.3)),lean=-.05 if k>.3 else .05,face='sad' if sad else 'o' if not up else 'smile')
        if t<T[8]+1.9:sball(c,p[0],p[1],BR,t*11 if t>kick else 0)
        else:sball(c,p[0],p[1],BR,3)
        if WB<=t<WB+.4:
            for i in range(8):
                a=i*math.pi/4;q=(t-WB)/.4;line(c,[(BAR[0]+math.cos(a)*(50+60*q),BAR[1]-20+math.sin(a)*(50+60*q)),(BAR[0]+math.cos(a)*(75+95*q),BAR[1]-20+math.sin(a)*(75+95*q))],10,HOT,1-q)
        text(c,'2010 WORLD CUP',540,300,96,WH,out=22,sc=pop(t,T[7]+.3)*out(t,WB));text(c,'BAR!',540,330,170,HOT,out=28,sc=pop(t,WB)*out(t,T[8]+.55))
        w=T[8]+.75;q=pop(t,w-.02)
        if t>w-.1:
            line(c,[(XL,GY),(XL,GY-430)],9,HOT,1,[26,16],0);disc(c,P1[0],GY+13,20*q,LEM);ring(c,P1[0],P1[1],BR+6,8,LEM,1);label(c,'BOUNCED HERE',P1[0]+60,GY+115,46,q,LEM,INK)
            text(c,'OVER THE LINE',540,310,106,LEM,out=22,sc=pop(t,w)*out(t,T[8]+2.1))
        stamp(c,'NO GOAL GIVEN',540,330,96,HOT,pop(t,T[8]+2.2,.28))
    else:
        a=T[9];rect(c,0,0,W,H,LEM)
        for i in range(14):rect(c,0,i*140,W,70,(1,.92,.40))
        # rule book opens its door to a camera
        c.save();c.translate(540,880);c.rotate(-.04);rr(c,-300,-370,600,740,30);c.set_source_rgb(*mix(HOT,INK,.35));c.fill();rr(c,-280,-370,590,725,26);c.set_source_rgb(*PAPER);c.fill();rr(c,-300,-370,585,740,26);c.set_source_rgb(*HOT);c.fill();rect(c,-300,-370,50,740,mix(HOT,INK,.25))
        text(c,'THE LAWS',20,-235,84,WH);text(c,'OF FOOTBALL',20,-160,60,WH)
        q=pop(t,a+1.25)
        if q>0:
            c.save();c.translate(15,70);c.scale(q,q);disc(c,0,0,170,WH);camera(c,-5,0,1.75,-.15);c.restore()
        c.restore();stamp(c,'ALLOWED',560,1230,100,(.12,.62,.28),pop(t,a+1.95,.25),-.1)
        text(c,'2012',540,390,230,INK,sc=pop(t,a+.1))
CAM=[(110,1085),(970,1085),(110,560),(970,560),(540,1310)]
BP=(640,800)
def s_tech(c,t):
    rect(c,0,0,W,H,DK)
    for i in range(0,28):line(c,[(i*60,0),(i*60,H)],2,LIME,.10);line(c,[(0,i*72),(W,i*72)],2,LIME,.10)
    # goal and line from above
    yl=760;rect(c,190,yl,700,16,WH);rect(c,190,yl-150,700,6,WH,.7);
    for i in range(15):line(c,[(190+i*50,yl-150),(190+i*50,yl)],2,WH,.4)
    for x in(190,890):disc(c,x,yl+8,16,WH);line(c,[(x,yl),(x,yl-150)],6,WH,.7)
    mv=out(t,T[11]+.1,.5);bx=BP[0]+150*math.sin(t*2.2)*mv*(t<T[11]+.1);by=BP[1]+90+50*math.sin(t*3.1)*mv
    if t>=T[11]+.1:bx,by=BP[0],BP[1]+90
    def ray(i,o,col,far=1.0,stop=None):
        x,y=CAM[i];dx,dy=bx-x,by-y;n=math.hypot(dx,dy);dx/=n;dy/=n;q=1500*far if stop is None else stop
        if o>0:line(c,[(x,y),(x+dx*q*o,y+dy*q*o)],9,col,.95)
        return dx,dy,n
    ang=lambda i:math.atan2(by-CAM[i][1],bx-CAM[i][0])
    show=[pop(t,T[10]+.15+i*.16) for i in range(5)]
    if t<T[11]-.05:
        for i in range(5):
            x,y=CAM[i];a=ang(i);poly(c,[(x,y),(x+900*math.cos(a-.10),y+900*math.sin(a-.10)),(x+900*math.cos(a+.10),y+900*math.sin(a+.10))],CY,.16*cl(show[i]))
        text(c,'FAST CAMERAS',540,310,108,LIME,out=20,sc=pop(t,T[10]+.35))
        lit=[1]*5
    elif t<T[12]-.05:
        ray(0,ez(t,T[11]+.3,.5),LEM);lit=[1,0,0,0,0]
        dx,dy=math.cos(ang(0)),math.sin(ang(0))
        for i in range(5):
            o=pop(t,T[11]+1.0+i*.17)
            if o>0:
                s=210+i*165;x,y=CAM[0][0]+dx*s,CAM[0][1]+dy*s;ring(c,x,y,44*o,6,WH,.9);text(c,'?',x,y+20,56,WH,sc=o)
        text(c,'ONE CAMERA',540,300,110,LEM,out=20,sc=pop(t,T[11]+.1));text(c,'somewhere on this line',540,380,54,WH,ez(t,T[11]+1.3),font='Inter ExtraBold')
    elif t<T[13]-.05:
        ray(0,1,LEM,stop=960);ray(1,ez(t,T[12]+.35,.5),CY,stop=790);lit=[1,1,0,0,0];o=pop(t,T[12]+1.75)
        text(c,'TWO CAMERAS',540,300,110,CY,out=20,sc=pop(t,T[12]+.1)*out(t,T[12]+2.1));
        text(c,'FOUND IT!',540,310,140,LIME,out=22,sc=pop(t,T[12]+2.15))
        if o>0:
            ring(c,bx,by,72*o+10*math.sin(t*12),10,LIME)
    else:
        f=ez(t,T[13]+.45,.4);ray(0,1,LEM,stop=245);lit=[1,1,1,1,1]
        for i,col in((1,CY),(2,LIME),(3,(1,.6,.9)),(4,WH)):ray(i,1 if i==1 else ez(t,T[13]+.75+.2*i,.35),col,stop=math.hypot(bx-CAM[i][0],by-CAM[i][1]))
        x=110+245*math.cos(ang(0));y=1085+245*math.sin(ang(0));q=max(.001,pop(t,T[13]+.1))   # a player, from above, in the way
        c.save();c.translate(x,y);c.rotate(ang(0));c.scale(q,q);rr(c,-34,-82,68,164,34);c.set_source_rgb(*HOT);c.fill();disc(c,0,0,40,(.30,.17,.10));disc(c,30,0,12,SKN);c.restore()
        label(c,'BLOCKED',x-40,y+150,44,pop(t,T[13]+.55),HOT)
        text(c,'MORE CAMERAS',540,300,104,LIME,out=20,sc=pop(t,T[13]+.1));text(c,'one blocked? others still see it',540,380,52,WH,ez(t,T[13]+1.1),font='Inter ExtraBold')
        ring(c,bx,by,72,10,LIME)
    topball(c,bx,by,40,t*3 if t<T[11] else 1)
    for i in range(5):
        x,y=CAM[i]
        if show[i]>0:camera(c,x,y,1.15*show[i],ang(i),mix(WH,INK,.05) if lit[i] else (.28,.38,.42),lit[i])
def s_watch(c,t):
    a=T[14];BZ=a+2.05;rect(c,0,0,W,H,(.42,.28,.80));z=t>=BZ
    for i in range(7):ring(c,540,860,((i*170+t*(260 if z else 60))%1190)+240,34,(.52,.38,.90))
    text(c,'ALL THE WAY OVER',540,300,86,WH,out=20,sc=pop(t,a+.1)*out(t,a+1.05));text(c,"REFEREE'S WATCH",540,300,92,WH,out=20,sc=pop(t,a+1.1)*out(t,BZ-.02));text(c,'BZZZT!',540,320,150,LEM,out=26,sc=pop(t,BZ)*(1+.03*math.sin(t*60)))
    j=(9*math.sin(t*95) if z else 0)*(1-.5*ez(t,BZ+.8));c.save();c.translate(540+j,860);c.rotate(j*.002)
    line(c,[(-700,190),(700,-190)],270,SKN);line(c,[(-700,190),(-370,100)],330,INK);
    c.rotate(-.265);rr(c,-105,-330,210,660,50);c.set_source_rgb(.10,.11,.16);c.fill();disc(c,0,0,262,(.16,.18,.25));disc(c,0,0,238,(.80,.84,.90));disc(c,0,0,214,(.12,.62,.28) if z else INK);rr(c,255,-34,46,68,14);c.set_source_rgb(.80,.84,.90);c.fill();c.rotate(.265)
    if z:text(c,'GOAL',0,38,118,WH,sc=pop(t,BZ,.2))
    else:
        u=cl((t-a)/(BZ-a));c.new_path();c.arc(0,0,180,-math.pi/2,-math.pi/2+2*math.pi*u);c.set_line_width(24);c.set_source_rgb(*CY);c.stroke();text(c,'...',0,12,120,WH)
    c.restore()
    label(c,'WITHIN 1 SECOND',540,1290,66,pop(t,BZ+.45),LEM,INK)
KC=T[16]+1.95                                  # clearance
def s_city(c,t):
    if t<T[17]-.1:
        gy=1110;k=250;xl=640;w=.12*k;br=36;ground(c,gy,xl,w);sidegoal(c,xl,gy,k);xs=xl-br*1.17/11+br
        u=cl((t-T[15])/(KC-T[15]));x=L(-20,xs,1-(1-u)**1.35);y=gy-br
        # the defender chases, gets goal-side, then swings his leg back towards the pitch
        arr=KC-.45;v=cl((t-T[16]+.6)/(arr-T[16]+.6));dx=L(-150,xs+150,v)
        if t>KC:
            q=(t-KC)/.9;x=xs-900*q;y=gy-br-520*q+140*q*q
        if t<arr:man(c,L(-520,dx,1) if t>T[16]-.6 else -300,gy+14,235,run(t*14),sh=CBLUE,shorts=WH,so=CBLUE,hair=(.45,.28,.14),face='o',lean=.18)
        else:
            s=ez(t,KC-.42,.3);h=ez(t,KC-.08,.13);b=ez(t,KC+.5,.3)
            th=(L(L(0,-.55,s),1.25,h))*(1-b)
            man(c,xs+150,gy+14,235,((-.12,-.25),(th,th-.35*(1-h)-.1)),((-.9,-.3),(1.2,1.9)) if b<.5 else ((2.6,2.8),(2.7,2.9)),lean=-.16*h*(1-b),d=-1,sh=CBLUE,shorts=WH,so=CBLUE,hair=(.45,.28,.14),face='smile' if t>KC+.2 else 'o')
        shadow(c,x,gy+10,34,.25);sball(c,x,y,br,t*9)
        if t>KC-.7:
            line(c,[(xl,gy),(xl,gy-430)],9,HOT,1,[26,16],0)
        if KC<=t<KC+.35:
            for i in range(8):
                a=i*math.pi/4;q=(t-KC)/.35;line(c,[(xs+math.cos(a)*(50+60*q),y*0+gy-40+math.sin(a)*(50+60*q)),(xs+math.cos(a)*(75+95*q),gy-40+math.sin(a)*(75+95*q))],10,LEM,1-q)
        o=out(t,T[16]);text(c,'MAN CITY',540,270,112,CBLUE,out=22,sc=pop(t,T[15]+1.0)*o);text(c,'v LIVERPOOL',540,390,112,(1,.36,.38),out=22,sc=pop(t,T[15]+1.6)*o);text(c,'3 JANUARY 2019',540,480,54,WH,ez(t,T[15]+2.3)*o,out=14)
        text(c,'HEADING IN...',540,310,112,WH,out=22,sc=pop(t,T[16]+.1)*out(t,KC));text(c,'CLEARED!',540,320,150,LEM,out=26,sc=pop(t,KC+.02))
    elif t<T[18]-.1:
        turf(c);topline(c,YL,LW);cy=YL+OV-R;disc(c,532,cy+16,R*1.04,(0,.1,.05),.25);topball(c,540,cy,R,.6);sliver(c,t,0,540,cy,R,YL)
        m=T[17]+.3;measure(c,t,m)
        text(c,'11.7 mm',540,390,185,LEM,out=30,sc=pop(t,T[17]+.35))
        if t>m+.4:label(c,'THIS MUCH SHORT',540,1240,50,pop(t,m+.6),HOT)
    else:
        a=T[18];rect(c,0,0,W,H,(.10,.16,.36))
        for i in range(9):poly(c,[(i*260-600,0),(i*260-470,0),(i*260+130-600-300,H),(i*260-600-300,H)],(.13,.20,.43))
        text(c,'FINAL TABLE',540,320,112,WH,out=0,sc=pop(t,a+.1))
        for i,(n,p,col) in enumerate((('MAN CITY','98',CBLUE),('LIVERPOOL','97',(.93,.30,.33)))):
            q=pop(t,a+.45+i*.4)
            if q>0:
                c.save();c.translate(540,600+i*230);c.scale(q,q);rr(c,-460,-90,920,180,36);c.set_source_rgb(*col);c.fill();text(c,str(i+1),-390,34,96,INK);text(c,n,-310,32,86,INK,al='l');text(c,p,420,38,112,WH,al='r',out=16);c.restore()
        text(c,'1 POINT',540,1200,190,LEM,out=26,sc=pop(t,a+2.45)*(1+.03*math.sin(t*10)))
def s_end(c,t):
    a=T[19];x1=a+1.0;x2=a+1.75;rect(c,0,0,W,960,(.10,.62,.66));rect(c,0,900,W,H-900,(1,.52,.24));rect(c,0,893,W,14,WH)
    q=max(.001,pop(t,a+.05));c.save();c.translate(540,660);k=math.sin(t*2)*.12;c.scale(q,q);camera(c,0,0,2.7,k,INK);c.restore()
    c.save();c.translate(540,1230);c.scale(q,q);bl=1 if (t-a)%1.5>.12 else .08
    for s in(-1,1):
        c.save();c.translate(s*165,0);c.scale(1,bl);disc(c,0,0,140,WH);ring(c,0,0,140,14,INK);disc(c,46*math.sin(t*2),6,66,(.25,.50,.85));disc(c,46*math.sin(t*2),6,34,INK);disc(c,46*math.sin(t*2)+18,-14,13,WH);c.restore()
    c.restore()
    text(c,'WHICH DO YOU TRUST?',540,270,70,WH,out=16,sc=pop(t,a+.1))
    text(c,'CAMERAS',540,460,150,LEM,out=26,sc=pop(t,x1)*(1+.03*math.sin(t*8)));text(c,'YOUR EYES',540,1045,112,LEM,out=26,sc=pop(t,x2)*(1+.03*math.sin(t*8+3)))
B=[0,T[3]-.12,T[7]-.12,T[10]-.12,T[14]-.12,T[15]-.12,T[19]-.12,E[19]+.6]
SC=[s_hook,s_rule,s_wc,s_tech,s_watch,s_city,s_end]
def frame(t,surf):
    c=C.Context(surf);c.scale(S,S);i=max(j for j in range(7) if t>=B[j]);c.save();SC[i](c,t);c.restore();caption(c,t)
if __name__=='__main__':
    print(B,len(T))
    ts=[T[3]+.4,1.3,T[1]+1.5,T[2]+1.2,T[3]+.8,T[3]+2.9,T[4]+1.2,T[5]+2.3,T[6]+1.6,T[7]+1.2,WB-.1,WB+.15,T[8]+.8,T[8]+1.4,T[8]+2.6,T[9]+2.3,
        T[10]+1.6,T[11]+2.6,T[12]+1.2,T[12]+2.7,T[13]+2.1,T[14]+.8,T[14]+3,T[15]+2.9,T[16]+1,KC-.35,KC-.02,KC+.15,KC+.6,T[17]+2,T[18]+3,E[19]]
    im=[]
    for t in ts:
        s=C.ImageSurface(C.FORMAT_ARGB32,W*S,H*S);frame(t,s)
        im.append(cv2.resize(np.frombuffer(s.get_data(),np.uint8).reshape(H*S,W*S,4)[...,:3],(450,800),interpolation=cv2.INTER_AREA))
    for k in range(4):cv2.imwrite(f'sheet{k}.jpg',np.vstack([np.hstack(im[k*8:k*8+4]),np.hstack(im[k*8+4:k*8+8])]))
