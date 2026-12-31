from lib import *
def out(t,a,d=.14):return 1-ez(t,a-d,d)
HE=dict(sk=SK3,hair=(.10,.06,.06))
A=dict(sk=SK2,hair=(.06,.04,.04))
def launch(t,t0,slow=1):
    """set -> drive -> run after time t0; returns pose and distance covered"""
    v=max(0,t-t0)*slow
    if v<=0:return SET,0
    if v<.22:return lp(SET,PUSH,ez(v,0,.22)),v*.25
    p=2.6+(v-.22)*13;return lp(PUSH,runpose(p,.55-.3*cl((v-.2)/1.2)),ez(v,.22,.18)),.055+(v-.22)*.9+(v-.22)**2*.7
BANG=1.12;MOVE=BANG+.75        # hook: shown in slow motion so the gap can be seen
def s_hook(c,t):
    a,b,d=T[0:3];gy=1010;f=d-.1;tt=min(t,b+1.35)
    pose,dx=launch(tt,MOVE,.62)
    if tt>b+.95:pass
    dx=min(dx,.95);h=720;cam=dx*h*.98;night(c,t,gy,cam*.6)
    x0=430-cam
    speaker(c,x0-370,1310,220,1-cl((t-BANG)/.8) if t>BANG else 0);waves(c,x0-370,1200,t,BANG,AQ,4,900,w=16)
    blocks(c,x0,1345,h);sprinter(c,x0+dx*h,1345,h,pose,PINK,face='focus' if tt<b+1.2 else 'o',**HE)
    burst(c,x0-240,960,190,pop(t,BANG,.18)*out(t,BANG+.75));text(c,'BANG!',x0-240,988,84,INK,sc=pop(t,BANG,.18)*out(t,BANG+.75))
    text(c,'TOO FAST?!',540,340,150,WH,out=28,sc=(.86+.14*pop(t,-.1,.25))*out(t,BANG))
    q=pop(t,BANG+.12)*out(t,MOVE+.05);chip(c,'STILL WAITING...',330,q)
    chip(c,'MOVES AFTER THE BANG',330,pop(t,MOVE+.08)*out(t,b+1.35),INK,LIME,ln=LIME)
    card(c,905,760,400,ez(t,b+1.3,.22));stamp(c,"YOU'RE OUT!",480,340,118,BAD,pop(t,b+1.4,.28)*out(t,f+.05))
    if t>f:
        rect(c,0,0,W,H,INK,.62*ez(t,f,.2));text(c,'WHAT DID HE',540,760,122,WH,out=24,sc=pop(t,d+.02));text(c,'DO WRONG?',540,930,142,KEEP,out=30,sc=pop(t,d+.5)*(1+.03*math.sin(t*9)))
def rays(c,t,x,y,a,b,n=16):
    rect(c,0,0,W,H,a)
    for i in range(n):
        q=i*2*math.pi/n+t*.06;poly(c,[(x,y),(x+1900*math.cos(q),y+1900*math.sin(q)),(x+1900*math.cos(q+math.pi/n),y+1900*math.sin(q+math.pi/n))],b)
def s_rule(c,t):
    """a dial that covers two tenths of a second: top = the bang, bottom = one tenth"""
    a,b=T[3],T[4];X,Y,R=540,850,370;rays(c,t,X,Y,NIGHT,NIGHT2)
    disc(c,X,Y,R+42,INK);rz=ez(t,b+.3,.5);gz=ez(t,b+2.9,.4)
    disc(c,X,Y,R,mix(STEEL,WH,.55))
    c.new_path();c.move_to(X,Y);c.arc(X,Y,R,-math.pi/2,-math.pi/2+math.pi*rz);c.close_path();c.set_source_rgb(*BAD);c.fill()
    if gz>0:c.new_path();c.move_to(X,Y);c.arc(X,Y,R,math.pi/2,math.pi/2+math.pi*gz);c.close_path();c.set_source_rgb(*GRN);c.fill()
    for i in range(20):
        q=i*math.pi/10-math.pi/2;r0=R-(52 if i%10==0 else 30);line(c,[(X+r0*math.cos(q),Y+r0*math.sin(q)),(X+(R-8)*math.cos(q),Y+(R-8)*math.sin(q))],14 if i%10==0 else 8,INK)
    # needle: idles quickly at first, then sweeps with the words
    q=-math.pi/2+(cl((t-a)/1.0)*2*math.pi if t<b else math.pi*rz+ math.pi*gz*.999)
    line(c,[(X-60*math.cos(q),Y-60*math.sin(q)),(X+(R-70)*math.cos(q),Y+(R-70)*math.sin(q))],22,KEEP);disc(c,X,Y,34,INK);disc(c,X,Y,16,KEEP)
    label(c,'BANG',540,440,54,pop(t,b+.1),KEEP,INK);label(c,'0.1 SECONDS',540,1300,54,pop(t,b+.75),INK,WH)
    text(c,'FALSE',735,835,66,WH,sc=pop(t,b+2.3));text(c,'START',735,905,66,WH,sc=pop(t,b+2.4));text(c,'FINE',355,875,84,WH,sc=pop(t,b+3.15))
    text(c,'TOO QUICK?!',540,320,132,WH,out=26,sc=pop(t,a+.05)*out(t,a+1.7));chip(c,"THERE'S A LIMIT",320,pop(t,a+1.72)*out(t,b+.05),INK,KEEP,ln=KEEP)
    chip(c,'THE 0.1 SECOND RULE',320,pop(t,b+.1))
def along(P,u):
    d=[math.hypot(P[i+1][0]-P[i][0],P[i+1][1]-P[i][1]) for i in range(len(P)-1)];s=cl(u)*sum(d);o=[P[0]]
    for i,q in enumerate(d):
        if s<=q:o.append((L(P[i][0],P[i+1][0],s/q),L(P[i][1],P[i+1][1],s/q)));break
        o.append(P[i+1]);s-=q
    return o
def s_body(c,t):
    a,b,d,e=T[5:9];rect(c,0,0,W,H,(.05,.10,.26))
    for i in range(12):rect(c,i*100-10,0,3,H,AQ,.10)
    for i in range(20):rect(c,0,i*100,W,3,AQ,.10)
    h=900;x,y=430,1345;ph=ez(t,d+.55,.35);guess=t>e+2.4
    rect(c,0,y+8,W,8,AQ,.6);blocks(c,x,y,h,ph)
    pose=lp(SET,PUSH,.45*ph);ear,head=sprinter(c,x,y,h,pose,(.24,.36,.66),sk=(.40,.55,.80),hair=(.16,.24,.48),shoe=(.75,.85,1),shorts=(.14,.22,.44),shadow=0)
    hip=(x+pose[0][0]*h,y+pose[0][1]*h);sh=(x+pose[1][0]*h,y+pose[1][1]*h);k,F=ik(pose[0],pose[2],.27,.27,1);k=(x+k[0]*h,y+k[1]*h);F=(x+F[0]*h,y+F[1]*h)
    t1=b+.15;t2=b+1.95;t3=d+.1
    sx,sy=130,810;speaker(c,sx,sy,230,out(t,t1+.8,.5) if t>t1 else 0);waves(c,sx+20,sy-90,t,t1,KEEP,4,720,-.5,.9,14,1.25)
    br=(head[0]+10,head[1]-55);e1=ez(t,t1+.85,.25);e2=ez(t,t2,.3)
    disc(c,*ear,46*e1,KEEP,.9)
    if e2>0:
        line(c,along([ear,br],e2),20,KEEP);g=1+.08*math.sin(t*22)
        for ox,oy,r in((-46,6,42),(-8,-20,48),(38,-4,42),(-10,22,40),(26,28,34)):disc(c,br[0]+ox*g*e2,br[1]+oy*g*e2,r*e2*g,PINK)
        line(c,[(br[0]-40,br[1]),(br[0]-10,br[1]-18),(br[0]+8,br[1]+8),(br[0]+36,br[1]-6)],8,WH,e2)
    n=ez(t,t3,.5);path=[br,sh,hip,k,F]
    if t>t3:line(c,along(path,n),40,LIME,.3);line(c,along(path,n),18,LIME);q=along(path,(t*1.6)%1 if n>=1 else n)[-1];disc(c,*q,26,WH)
    text(c,'WHY?',540,330,170,KEEP,out=28,sc=pop(t,a+.05)*out(t,a+.75));chip(c,'REACTING TAKES TIME',320,pop(t,a+.78)*out(t,b))
    for i,(s,tm) in enumerate((('1 HEAR IT',t1+.65),('2 NOTICE IT',t2),('3 PUSH!',t3+.4))):
        q=pop(t,tm)*out(t,e+2.35);X=(172,525,890)[i];text(c,s,X,330,46,INK,bg=(KEEP,PINK,LIME)[i],sc=q)
    if t>e:
        # a bar that fills: all three steps have to fit in one tenth
        o=ez(t,e+.05,.3)*out(t,e+2.35);rr(c,90,430,900,84,30);c.set_source_rgba(*INK,o);c.fill();u=ez(t,e+.4,1.2)
        c.save();rr(c,102,442,876,60,22);c.clip()
        for i,q in enumerate((KEEP,PINK,LIME)):
            w=876/3;rect(c,102+i*w,442,w*cl(u*3-i),60,q,o)
        c.restore();text(c,'UNDER 0.1 SECONDS?',540,490,48,WH,o,out=12)
    stamp(c,'"JUST A GUESS"',540,345,96,BAD,pop(t,e+2.45,.28))
def s_block(c,t):
    """close-up of one shoe on the pedal, with the push drawn as a graph"""
    a=T[9];rays(c,t,300,1100,(.20,.10,.42),(.24,.13,.48));rect(c,0,1330,W,H,TRK);rect(c,0,1330,W,14,CREAM)
    p=ez(t,a+2.0,.45);j=8*math.sin(t*60)*p*(1-ez(t,a+2.5,.4))
    rr(c,60,1275,860,60,24);c.set_source_rgb(*STEEL);c.fill()
    poly(c,[(150,1280),(430,1280),(330,850),(250,850)],mix(STEEL,INK,.45));line(c,[(440,1275),(318,850)],60,mix(STEEL,WH,.5));line(c,[(440,1275),(318,850)],26,mix(AQ,BAD,p),1)
    line(c,[(440,1275),(318,850)],100,BAD,.35*p)
    c.save();c.translate(-10*p+j,0)
    line(c,[(1130,560),(560,900)],150,SK3)                       # shin, heel off the ground
    poly(c,[(395,905),(440,860),(610,800),(690,900),(640,1010),(560,1190),(520,1240),(470,1240)],KEEP)
    line(c,[(405,905),(485,1235)],34,WH);line(c,[(505,1240),(590,1240)],26,WH)
    for i in range(4):line(c,[(560+i*18,880+i*62-10),(640-i*8,905+i*62)],13,WH)
    line(c,[(585,790),(705,905)],50,WH)
    c.restore()
    for i in range(3):
        q=ez(t,a+2.0+i*.06,.2)*(1-ez(t,a+2.9,.4));arrow(c,300-i*0,930+i*120,300-170*q,930+i*120+48*q,26,BAD,q)
    text(c,'NOT BY EYE',540,320,130,WH,out=26,sc=pop(t,a+.1)*out(t,a+1.45));chip(c,'SENSORS IN THE BLOCKS',320,pop(t,a+1.5))
    # graph panel
    o=pop(t,a+1.55)
    if o>0:
        c.save();c.translate(640,590);c.scale(o,o);rr(c,-370,-170,740,330,30);c.set_source_rgb(*INK);c.fill();rr(c,-370,-170,740,330,30);c.set_line_width(8);c.set_source_rgb(*AQ);c.stroke()
        text(c,'PUSH',-335,-105,46,AQ,al='l');line(c,[(-330,115),(330,115)],6,STEEL);line(c,[(-330,20),(330,20)],6,KEEP,1,[20,14],0)
        u=cl((t-a-1.6)/1.5);P=[(-330+660*i/90,115-6*math.sin(i*.9)-210*(lambda z:z*z*(3-2*z))(cl((i/90-.38)/.3))) for i in range(int(90*u)+1)];line(c,P,14,BAD if u>.5 else LIME)
        if P:disc(c,*P[-1],16,WH)
        c.restore();label(c,'HE MOVED!',860,820,54,pop(t,a+2.5),BAD)
def top(c,x,y,s,col,sk,go=0,ph=0):
    """runner from straight above, facing right"""
    c.save();c.translate(x,y);c.scale(s,s)
    for q in(-1,1):line(c,[(0,q*.20),(.34,q*.24)],.12,sk);line(c,[(-.25,q*.10),(-.62-.12*(q<0),q*.10)],.15,sk);line(c,[(-.62-.12*(q<0),q*.10),(-.52-.12*(q<0),q*.10)],.16,KEEP)
    c.save();c.scale(1,.62);disc(c,-.05,0,.36,col);c.restore();disc(c,.22,0,.17,(.12,.07,.07));disc(c,.33,0,.07,sk);c.restore()
LC=[PINK,AQ,KEEP,VIO,LIME,(1,.55,.20),(.35,.60,1),CREAM]
def s_lanes(c,t):
    a,b,d=T[10:13];Y0=600;Z=100;rect(c,0,0,W,H,TRK);rect(c,0,0,W,Y0-Z/2,(.10,.42,.34))
    for i in range(0,14,2):rect(c,i*90,0,90,Y0-Z/2,(.12,.47,.38))
    for i in range(8):
        y=Y0+i*Z
        if i%2:rect(c,0,y-Z/2,W,Z,TRK2)
    for i in range(9):rect(c,0,Y0-Z/2+i*Z-4,W,8,CREAM)
    rect(c,650,Y0-Z/2,12,8*Z,CREAM)
    for i in range(8):text(c,str(i+1),880,Y0+i*Z+26,72,CREAM,.95)
    new=t>=d-.05;gx,gy=330,Y0-115
    # one starter: the sound ring really does reach the lanes in order
    t0=b+.15;vel=330.;R=(t-t0)*vel if not new else 0
    lit=[]
    for i in range(8):
        x,y=560,Y0+i*Z;dist=math.hypot(x+12-gx,y-gy)
        on=(ez(t,d+.75,.12) if new else ez(t,t0+dist/vel,.12)) if t>t0 else 0;lit.append(on)
        if on>0:rr(c,480,y-44,190,88,36);c.set_source_rgba(*(GRN if new else KEEP),.75*on);c.fill()
        if new:q=pop(t,d+.12+i*.04);c.save();c.translate(400,y);c.scale(max(q,.001),max(q,.001));speaker(c,0,40,80,ez(t,d+.7,.1)*out(t,d+1.9,.5));c.restore();waves(c,410,y,t,d+.72,AQ,3,190,-.7,.7,9,.8)
        top(c,x,y,92,LC[i],(SK1,SK2,SK3)[i%3])
    if not new:
        c.save();c.rectangle(0,0,W,H);c.clip()
        if 0<t-t0<3:
            for k in range(3):
                r=R-k*34
                if r>0:c.new_path();c.arc(gx,gy,r,0,7);c.set_line_width(14-3*k);c.set_source_rgba(*WH,(.95-.3*k)*(1-cl((t-t0-2.75)/.3)));c.stroke()
        c.restore()
        o=pop(t,a+1.3);man(c,gx-60,gy+48,230*max(o,.001),(.20,.20,.55),sk=SK1,hair=(.5,.5,.55),arms=(.3,2.9),shorts=INK) if o>0 else None
        burst(c,gx+15,gy-215,90,pop(t,t0,.15)*out(t,t0+.6))
        label(c,'STARTER',gx+190,gy-10,42,pop(t,a+1.6),INK)
        text(c,'IS IT FAIR?',540,240,130,WH,out=26,sc=pop(t,a+.05)*out(t,a+1.55));chip(c,'SOUND TAKES TIME',215,pop(t,a+1.6)*out(t,b+1.95))
        if lit[7]>0:label(c,'HEARS IT LAST',235,Y0+7*Z+20,46,pop(t,t0+math.hypot(572-gx,Y0+7*Z-gy)/vel),BAD)
        if t>b+.3:label(c,'HEARS IT FIRST',210,Y0+17,40,pop(t,b+.62),GRN) if t>b+.62 else None
        stamp(c,'LANE 8: UNFAIR!',560,190,96,BAD,pop(t,b+2.0+.55,.28))
    else:
        chip(c,'A SPEAKER EACH',250,pop(t,d+.1)*out(t,d+1.3));stamp(c,'SAME TIME!',540,255,130,GRN,pop(t,d+1.35,.28))
GO=T[14]+.75
def board(c,y,s,o,col,small):
    if o<=0:return
    c.save();c.translate(540,y);c.scale(o,o);rr(c,-440,-150,880,330,34);c.set_source_rgb(.03,.03,.09);c.fill();rr(c,-440,-150,880,330,34);c.set_line_width(12);c.set_source_rgb(*STEEL);c.stroke()
    text(c,small,0,-80,50,STEEL);text(c,s,0,128,220,col);c.restore()
def s_final(c,t):
    a,b,d=T[13:16];gy=880;night(c,t,gy)
    v=max(0,t-GO);pose=lp(SET,PUSH,ez(t,GO+.93,.30)*.8)
    hurdle(c,985,gy+50,125);hurdle(c,990,gy+135,170)
    for i,(xx,yy,h,col,sk) in enumerate(((700,gy+50,210,AQ,SK1),(560,gy+135,280,LIME,SK2))):
        blocks(c,xx,yy,h);sprinter(c,xx,yy,h,lp(MARK,SET,ez(t,a+2.1,.5)),col,sk=sk)
    x,y,h=470,1385,620;hurdle(c,1000,y,370);blocks(c,x,y,h,ez(t,GO+.93,.06),BAD)
    fc='sad' if t>d+.1 else 'focus'
    ps=lp(MARK,SET,ez(t,a+2.1,.5)) if t<GO+.9 else pose
    sprinter(c,x+.04*h*ez(t,GO+.93,.3),y,h,ps,VIO,face=fc,**A)
    speaker(c,70,y-15,190,ez(t,GO-.02,.05)*out(t,GO+.6,.4));waves(c,70,y-90,t,GO,AQ,3,900,w=14)
    if t<b:
        text(c,'WORLD CHAMPIONSHIPS',540,300,72,WH,out=20,sc=pop(t,a+.05));text(c,'2022',540,520,230,KEEP,out=34,sc=pop(t,a+1.05));chip(c,'110m HURDLES FINAL',650,pop(t,a+2.1),INK,AQ,68)
    elif t<d:
        z=.099*cl((t-GO)/.95);n='%.3f'%z;board(c,430,n,pop(t,b+.02),LIME if z<.099 else BAD,'REACTION TIME (SECONDS)');label(c,'IN SUPER SLOW MOTION',540,700,42,pop(t,GO+.05)*out(t,d-.1),VIO)
    else:
        for i,(s,n,col) in enumerate((('LIMIT','0.100',LIME),('HIM','0.099',BAD))):
            q=pop(t,d+.02+.12*i);c.save();c.translate(540,360+i*205);c.scale(max(q,.001),max(q,.001));rr(c,-450,-95,900,185,30);c.set_source_rgb(.03,.03,.09);c.fill();text(c,s,-410,35,86,WH,al='l');text(c,n,415,48,150,col,al='r');c.restore()
        stamp(c,'OUT BY 0.001!',540,790,104,BAD,pop(t,d+1.05,.28))
def s_twist(c,t):
    a,b=T[16],T[17];rect(c,0,0,W,H,(.12,.50,.52))
    for i in range(12):
        for j in range(20):disc(c,i*100+50*(j%2),j*100,9,(.18,.58,.60))
    xs=lambda ms:130+(ms-70)/40*820;yb=660
    # ruler from 70 to 110 thousandths
    rr(c,60,455,960,385,36);c.set_source_rgb(*CREAM);c.fill()
    text(c,'REACTION TIME',540,535,50,INK)
    rect(c,xs(70),yb,xs(100)-xs(70),66,BAD);rect(c,xs(100),yb,xs(110)-xs(100),66,GRN)
    for m in range(70,111,10):line(c,[(xs(m),yb+66),(xs(m),yb+90)],8,INK,1,None,0);text(c,('%.2f'%(m/1000)),xs(m),yb+142,44,INK)
    o=ez(t,a+2.1,.5);sx=L(xs(99),xs(85),o)
    q=pop(t,a+.25);X=xs(99)
    if q>0:poly(c,[(X,yb),(X-26*q,yb-40*q),(X+26*q,yb-40*q)],VIO);text(c,'HIM',X-20,yb-52,48,VIO,sc=q)
    if t>a+2.05:poly(c,[(sx,yb),(sx-26,yb-40),(sx+26,yb-40)],INK);text(c,'POSSIBLE?',xs(85)-60,yb-52,48,INK,sc=pop(t,a+2.3))
    # scientist and runner
    two=t>b-.06
    c.new_path();c.save();c.translate(540,1400);c.scale(1,.12);disc(c,0,0,560,(.08,.38,.40));c.restore()
    x=270;man(c,x,1385,480,(.95,.96,1),sk=SK1,hair=(.62,.62,.68),face='smile',arms=(.35,2.0+.12*math.sin(t*6)),shorts=(.30,.32,.45),look=1)
    for s in(-1,1):ring(c,x+s*.065*480+8,1385-.80*480,30,7,INK)
    line(c,[(x-6+8,1385-.80*480),(x+6+8,1385-.80*480)],6,INK)
    ps=STAND if not two else runpose(t*14,.3);sprinter(c,740,1385,440,ps,VIO,face='smile' if two else 'focus',**A)
    if two:
        for i in range(4):line(c,[(560-((t*900+i*70)%120),1040+i*80),(500-((t*900+i*70)%120),1040+i*80)],12,WH,.8)
    chip(c,'HERE COMES THE TWIST',330,pop(t,a+.05)*out(t,a+2.0),INK,KEEP,ln=KEEP);chip(c,'EVEN FASTER?',330,pop(t,a+2.05)*out(t,b+.0),INK,KEEP,96,ln=KEEP)
    text(c,'A GUESS?',540,350,150,WH,out=28,sc=pop(t,b+.35)*out(t,b+1.45));text(c,'OR JUST THAT GOOD?',540,340,74,KEEP,out=26,sc=pop(t,b+1.5))
def s_end(c,t):
    a=T[18];rect(c,0,0,W,H,GRN);poly(c,[(W,0),(W,H),(330,H),(750,0)],(.20,.10,.44));line(c,[(750,-10),(330,H+10)],22,WH)
    h=560;sprinter(c,265,1330,h,runpose(t*15,.28),VIO,face='smile',shadow=0,**A);card(c,835,900,470,ez(t,a+.25,.25),.10+.04*math.sin(t*5))
    text(c,'LET HIM RUN?',540,330,116,WH,out=30,sc=pop(t,a+.02)*(1+.02*math.sin(t*8)))
    label(c,'RUN!',230,560,80,pop(t,a+.3),INK,LIME);label(c,'OUT!',850,560,80,pop(t,a+.55),INK,WH)
B=[0,T[3]-.12,T[5]-.12,T[9]-.12,T[10]-.12,T[13]-.12,T[16]-.12,T[18]-.12,E[18]+.75]
SC=[s_hook,s_rule,s_body,s_block,s_lanes,s_final,s_twist,s_end]
def frame(t,surf):
    c=C.Context(surf);c.scale(S,S);i=max(j for j in range(len(SC)) if t>=B[j]);c.save();SC[i](c,t);c.restore();caption(c,t)
if __name__=='__main__':
    print(B,len(T))
    ts=[.03,.9,1.3,2.1,2.6,3.2,4.4,5.8, T[3]+.6,T[3]+2.4,T[4]+.6,T[4]+3.5,T[5]+1.5,T[6]+.7,T[6]+2.8,T[7]+1.2,
        T[8]+1.3,T[8]+3.2,T[9]+.8,T[9]+1.9,T[9]+2.3,T[9]+3.3,T[10]+.9,T[10]+2.6,T[11]+.8,T[11]+1.9,T[11]+3.1,T[12]+.5,T[12]+1.0,T[12]+2.2,T[13]+1.6,T[13]+3,
        T[14]+.5,T[14]+1.4,T[14]+2.6,T[15]+.7,T[15]+2,T[16]+1,T[16]+3,T[17]+.9,T[17]+2.3,T[18]+.2,T[18]+1,E[18]+.4,2.35,3.6,T[7]+.3,T[9]+.2]
    im=[]
    for t in ts:
        s=C.ImageSurface(C.FORMAT_ARGB32,W*S,H*S);frame(t,s)
        im.append(cv2.resize(np.frombuffer(s.get_data(),np.uint8).reshape(H*S,W*S,4)[...,:3],(450,800),interpolation=cv2.INTER_AREA))
    for k in range(6):cv2.imwrite(f'sheet{k}.jpg',np.vstack([np.hstack(im[k*8:k*8+4]),np.hstack(im[k*8+4:k*8+8])]))
