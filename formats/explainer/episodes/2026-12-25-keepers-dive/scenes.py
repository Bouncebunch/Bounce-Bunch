from lib import *
def flash(c,t,a):
    u=1-cl((t-a)/.18)
    if t>=a and u>0:rect(c,0,0,W,H,WH,.5*u)
def out(t,a,d=.14):return 1-ez(t,a-d,d)
L=lambda a,b,u:a+(b-a)*u
KH=1.95                      # hook kick
def s_hook(c,t):
    gy=1000;k=180;stadium(c,t,gy,cheer=.25)
    a0=1.35;u=cl((t-KH)/.95);d=cl((t-KH+.10)/.75)
    goalf(c,540,gy,k,(0,1.0),ez(t,KH+.93,.12)*(1-.5*ez(t,KH+1.1,.5)))
    kf='smile' if d<=0 else 'o'
    if u>=1:                 # ball is in the net, behind the keeper
        by=L(gy-1.0*k,gy-34,cl((t-KH-1.05)/.45)**2);fb(c,540,by,34,KH*9)
    keeper(c,540-0,gy+14,k,d,1,kf,reach=1.42,sq=.6+.4*math.sin(t*6)*(d<=0))
    if u<1:
        e=1-(1-u)**1.5;fb(c,540,L(1330,gy-1.0*k,e)-60*math.sin(math.pi*e),L(105,36,e),t*9 if u>0 else 0,None if u>0 else 1425)
    flash(c,t,KH)
    text(c,'BEST MOVE?',540,300,120,WH,out=22,sc=pop(t,.12,.3)*out(t,KH-.05))
    text(c,'DO NOTHING',540,310,128,YEL,out=24,sc=pop(t,KH+.55,.3)*out(t,T[1]))
    text(c,'SO WHY DIVE?',540,310,116,COR,out=22,sc=pop(t,T[1]+.15,.3))
def watch(c,x,y,r,u,o):
    if o<=0:return
    c.save();c.translate(x,y);c.scale(o,o);rr(c,-28,-r-62,56,60,12);c.set_source_rgb(*COR);c.fill();disc(c,0,0,r+22,COR);disc(c,0,0,r,CREAM)
    if u>0:c.move_to(0,0);c.arc(0,0,r*.86,-math.pi/2,-math.pi/2+2*math.pi*u);c.close_path();c.set_source_rgb(*YEL);c.fill()
    for i in range(20):
        a=i*math.pi/10;q=.80 if i%5 else .72;line(c,[(r*q*math.cos(a),r*q*math.sin(a)),(r*.9*math.cos(a),r*.9*math.sin(a))],7,INK)
    a=-math.pi/2+2*math.pi*u;line(c,[(0,0),(r*.74*math.cos(a),r*.74*math.sin(a))],13,INK);disc(c,0,0,17,INK);c.restore()
def s_time(c,t):
    if t<T[4]-.1:
        rect(c,0,0,W,H,(1,.60,.22));
        for i in range(-3,14):poly(c,[(i*170,0),(i*170+85,0),(i*170-215,H),(i*170-300,H)],(1,.65,.28))
        # lane: spot on the left, goal line on the right
        rr(c,50,470,980,190,40);c.set_source_rgb(*TEAL);c.fill();X0,X1=150,900
        disc(c,X0,575,13,WH);rect(c,X1-6,470,14,190,WH)
        for i in range(5):line(c,[(X1+8+i*22,480),(X1+8+i*22,650)],3,WH,.5)
        for i in range(5):line(c,[(X1+8,490+i*38),(1010,490+i*38)],3,WH,.5)
        text(c,'SPOT',X0,450,42,INK);text(c,'GOAL',955,450,42,INK)
        k=T[2]+1.75;f=.45;slow=t>=T[3]-.05
        if not slow:
            u=cl((t-k)/f);watch(c,540,1010,215,.45*u,pop(t,T[2]+.1));
            text(c,'UNDER ½ SECOND',540,310,88,WH,out=20,sc=pop(t,k+f-.1))
        else:
            v=(t-T[3]-.25)/2.45;u=cl(v/.52)      # replay in slow motion
            text(c,'SLOW MOTION',540,310,98,WH,out=20,sc=pop(t,T[3]))
            segs=[('SEE',0,.27,CY),('REACT',.27,.56,YEL),('DIVE',.56,1.,MINT)]
            text(c,'THE KEEPER',150,800,46,INK,al='l')
            rr(c,50,830,980,190,40);c.set_source_rgba(*INK,.9);c.fill()
            for n,a,b,col in segs:
                w=cl((v-a)/(b-a))
                if w>0:
                    x0=80+920*a;x1=80+920*b-10;rr(c,x0,855,max(30,(x1-x0)*w),140,24);c.set_source_rgb(*col);c.fill()
                    if w>.55 or n=='DIVE' and w>.45:text(c,n,(x0+x1)/2 if w>.95 else x0+(x1-x0)*w/2,948,62 if n!='REACT' else 54,INK,sc=min(1,pop(t,T[3]+.25+2.45*(a+.5*(b-a)),.2)))
            gx=80+920*.52
            if u>=1:
                line(c,[(gx,800),(gx,1050)],10,COR,1,[22,16],0);text(c,'BALL ALREADY IN',gx,1130,64,COR,out=14,sc=pop(t,T[3]+.25+2.45*.52))
            text(c,'illustration, not to scale',540,1220,36,INK,.8,font='Inter ExtraBold')
        e=u;x=L(X0,X1+45,e)
        if u>0:line(c,[(X0,575),(x,575)],26,YEL,.7)
        fb(c,x,565,46,u*14)
    else:
        gy=980;k=133;stadium(c,t,gy);goalf(c,540,gy,k)
        g=T[4]+1.95;d=cl((t-g)/.7);q=ez(t,T[4]+.9,.3)*out(t,g)
        keeper(c,540,gy+10,k*1.25,d*.98,-1,reach=1.45,face='flat' if d<=0 else 'o',look=math.sin((t-T[4])*9) if d<=0 else -1,sq=.7)
        for s in(-1,1):arrow(c,540+s*150,gy-440,540+s*(150+270*q),gy-440,46,YEL,q)
        text(c,'?',540,gy-385,170,WH,out=22,sc=pop(t,T[4]+.7)*out(t,g))
        fb(c,540,1290,70,0,1355)
        text(c,"CAN'T WAIT",540,310,120,WH,out=22,sc=pop(t,T[4]+.1)*out(t,T[4]+1.15))
        text(c,'PICK A SIDE',540,310,120,YEL,out=22,sc=pop(t,T[4]+1.2)*out(t,g+.02));text(c,'GO!',540,340,200,COR,out=30,sc=pop(t,g+.05))
# 286 real results. keeper's right (39.2%, 112) is the viewer's left; keeper's left (32.2%, 92) the viewer's right
DOT=[]
r_=np.random.default_rng(3)
for z,n in((0,112),(1,82),(2,92)):
    cells=[(i,j) for i in range(12) for j in range(11)];r_.shuffle(cells)
    for i,j in cells[:n]:DOT.append((z,72+z*313+(i+.5)*25.9,560+(j+.5)*29))
r_.shuffle(DOT)
def dots(c,t,a,hl):
    c.save();rect(c,60,555,960,325,INK);
    for i in range(1,30):rect(c,60+i*32,555,2,325,WH,.13)
    for i in range(1,10):rect(c,60,555+i*32,960,2,WH,.13)
    if hl>0:rect(c,380,555,320,325,YEL,.30*hl)
    line(c,[(60,880),(60,555),(1020,555),(1020,880)],20,WH,cap=0);rect(c,0,878,W,9,WH)
    for i,(z,x,y) in enumerate(DOT):
        z=int(z);o=pop(t,a+i*.0068,.18)
        if o>0:
            col=mix(WH,YEL,hl) if z==1 else mix(WH,(.55,.45,.75),hl);disc(c,x,y,10.5*o*(1+.12*hl*(z==1)),col)
    c.restore()
def s_study(c,t):
    rect(c,0,0,W,H,VIO)
    for i in range(12):
        for j in range(22):disc(c,45+i*90+(j%2)*45,j*90,7,VI2)
    if T[6]-.1<=t<T[7]-.1:
        a=T[6]
        for i in range(100):
            x=135+(i%10)*90;y=500+(i//10)*88;st=i in(12,27,45,58,73,86);o=pop(t,a+(i//10+i%10)*.045,.25)
            if o<=0:continue
            c.save();c.translate(x,y);c.scale(o,o);hi=ez(t,a+1.6,.3) if st else 0
            if not st:c.rotate((1 if (i*7)%5<3 else -1)*1.15*ez(t,a+.55+(i%10)*.03,.3))
            col=mix(COR,MINT,1 if st else 0);c.scale(1+.25*hi,1+.25*hi)
            for m in(-1,1):line(c,[(0,-6),(m*(24 if not st else 25),-22 if not st else 6)],10,col);line(c,[(m*5,12),(m*9,34)],11,col)
            rr(c,-12,-14,24,32,9);c.set_source_rgb(*col);c.fill();disc(c,0,-26,12,col);c.restore()
        text(c,'94% DIVED',540,320,140,COR,out=24,sc=pop(t,a+1.35))
        text(c,'6% stayed',540,410,64,MINT,out=14,sc=pop(t,a+1.9))
    else:
        hl=ez(t,T[7]+.5,.4);dots(c,t,T[5]+.6 if t<T[7]-.2 else -9,hl)
        n=int(286*cl((t-T[5]-.6)/2.0))
        if t<T[6]:
            text(c,str(n),540,370,230,YEL,out=30,sc=pop(t,T[5]+.55));text(c,'PENALTIES',540,470,72,WH,out=16,sc=pop(t,T[5]+.8))
            text(c,'one dot for each real kick,',540,975,48,WH,ez(t,T[5]+1.2),font='Inter ExtraBold');text(c,'grouped by left, middle or right',540,1035,48,WH,ez(t,T[5]+1.2),font='Inter ExtraBold')
        else:
            text(c,'29% DOWN',540,300,120,YEL,out=22,sc=pop(t,T[7]+.75));text(c,'THE MIDDLE',540,420,120,YEL,out=22,sc=pop(t,T[7]+1.5))
            q=pop(t,T[7]+.7);text(c,'39%',220,980,70,(.75,.66,.95),sc=q);text(c,'29%',540,1000,110,YEL,sc=q);text(c,'32%',860,980,70,(.75,.66,.95),sc=q)
def glove(c,x,y,s,col):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-.5,-.25,1,.95,.3);c.set_source_rgb(*col);c.fill()
    for i in range(4):line(c,[(-.36+i*.24,0),(-.40+i*.267,-.62-(.1 if i in(1,2) else 0))],.22,col)
    line(c,[(.4,.25),(.72,-.12)],.24,col);rect(c,-.4,.5,.8,.13,INK,.6);c.restore()
def s_save(c,t):
    p=ez(t,T[9]-.2,.35)
    for i,(y0,col,ttl,a,n,big) in enumerate(((390,COR,'DIVE',T[8],7,'1 in 7'),(890,MINT,'STAY',T[9],3,'1 in 3'))):
        rect(c,0,0 if i==0 else 850,W,850 if i==0 else 1100,mix(col,INK,.10))
        dim=(1-p)*.55 if i else 0
        text(c,ttl,60,y0-70 if i==0 else y0+120,130,INK,al='l');text(c,big,1020,y0-70 if i==0 else y0+120,130,WH,al='r',out=20,sc=1 if t>a+1.6 else pop(t,a+1.2))
        r=62 if n==7 else 90;st=138 if n==7 else 290;y=y0+110 if i==0 else y0+265
        for j in range(n):
            x=540+(j-(n-1)/2)*st;o=pop(t,a+.15+j*(.9/n),.25)
            if o<=0:continue
            sv=j==n//2;h=pop(t,a+1.25,.3) if sv else 0
            if sv and h>0:disc(c,x,y,(r+20)*h,WH)
            fb(c,x,y,r*o,j)
            if not sv:
                f=ez(t,a+1.2,.25);disc(c,x,y,r,mix(col,INK,.3),.62*f)
            elif h>0:glove(c,x,y+r*.22,r*.98*h,YEL)
            q=ez(t,a+1.3,.2);text(c,'SAVED' if sv else 'GOAL',x,y+r+50,(30 if n==7 else 52),INK,q)
        if dim>0:rect(c,0,850,W,1070,INK,dim)
    text(c,'Only 18 of the 286 stayed put',540,1385,46,INK,ez(t,T[10]+.1),font='Archivo Black')
def s_feel(c,t):
    gy=1030;k=175
    if t<T[13]-.1:
        A=t<T[12]-.08;stadium(c,t,gy,cheer=.15 if A else .8);goalf(c,540,gy,k)
        if A:
            fb(c,810,gy-32,42,1);keeper(c,540,gy+14,k*1.12,0,1,'sad',sad=1 if t>T[11]+.9 else 0,look=1)
            b=T[11]+1.3
            text(c,'STAND STILL',540,290,104,WH,out=20,sc=pop(t,b-.1))
            bubble(c,'BOO!',230,600,70,pop(t,b+.35),WH,COR,1,-.08);bubble(c,'DO SOMETHING!',690,470,54,pop(t,b+.7),WH,INK,-1,.05);bubble(c,'ZZZ...',870,660,54,pop(t,b+1.05),WH,INK,-1,.06)
        else:
            d=cl((t-T[12]+.05)/.55);fb(c,250,gy-32,42,1);keeper(c,390,gy+14,k*1.12,d,1,reach=1.3,face='o' if d<1 else 'flat')
            text(c,'DIVE & MISS',540,290,104,WH,out=20,sc=pop(t,T[12]+.05))
            bubble(c,'UNLUCKY!',270,520,66,pop(t,T[12]+.75),YEL,INK,1,-.07);bubble(c,'GOOD EFFORT!',735,640,60,pop(t,T[12]+1.1),YEL,INK,-1,.05)
    else:
        a=T[13];rect(c,0,0,W,H,YEL)
        c.save();c.translate(540,860);c.rotate(t*.12)
        for i in range(12):
            z=i*math.pi/6;poly(c,[(0,0),(1700*math.cos(z),1700*math.sin(z)),(1700*math.cos(z+.26),1700*math.sin(z+.26))],(1,.91,.38))
        c.restore()
        j=6*math.sin(t*38);keeper(c,540+j,1130,235,0,1,'o',arms=.5+.5*math.sin(t*17),sq=.5+.5*math.sin(t*17),look=math.sin(t*12))
        text(c,'ACTION BIAS',540,350,132,COR,out=0,sc=pop(t,a+.65),bg=None);text(c,'doing something feels',540,440,58,INK,ez(t,a+1.1));text(c,'better than doing nothing',540,510,58,INK,ez(t,a+1.1))
RET=((.30,.14,.08),(.44,.21,.10),[(.62,.33,.14),(.75,.45,.18),(.52,.26,.12),(.84,.60,.30)],(.36,.42,.16),(.41,.47,.19))
PK=T[16]+1.95;PL=T[17]+1.55
def s_pan(c,t):
    if t<T[15]-.1:
        rect(c,0,0,W,H,(.97,.86,.66))
        for i,col in enumerate(((.55,.20,.10),(.82,.33,.12),(.95,.56,.15),(.98,.75,.28))):
            q=ez(t,T[14]-.1+i*.08,.6);c.set_line_width(92);c.set_source_rgb(*col);c.new_path();c.arc(540,1130,700-i*92,math.pi,math.pi+math.pi*q);c.stroke()
            rect(c,540-700+i*92-46,1128,92,800*q,col)
            rect(c,540+700-i*92-46,1128,92,800 if q>=1 else 0,col)
        fb(c,540,1010,185*pop(t,T[14]+.3),t*2.2)
        text(c,'1976',540,370,290,(.42,.15,.08),sc=pop(t,T[14]+.9));text(c,'EUROPEAN FINAL',540,1310,84,(.42,.15,.08),sc=pop(t,T[14]+2.0))
    else:
        gy=900;k=140;c.save();z=1+.04*ez(t,T[15],5);c.translate(540,800);c.scale(z,z);c.translate(-540,-800)
        stadium(c,t,gy,RET,cheer=ez(t,PL,.2));goalf(c,540,gy,k,(0,1.25),ez(t,PL-.03,.12)*(1-.6*ez(t,PL+.12,.6)))
        d=cl((t-PK+.02)/.75);u=cl((t-PK)/(PL-PK))
        K=lambda:keeper(c,540,gy+10,k*1.12,d,1,reach=1.5,face='flat' if d<=0 else 'o' if u<.8 else 'sad',sh=(.18,.45,.62),glo=(.98,.75,.28),look=0 if d<=0 else -1,sq=.7)
        disc(c,540,1235,12,WH,.9)
        if u<1:
            K();r=L(58,31,u**.7);bx,by=540,L(1190,gy-1.25*k,u)-250*math.sin(math.pi*u)**.9
            if u>0:
                P=[(540,L(1190,gy-1.25*k,q)-250*math.sin(math.pi*q)**.9) for q in np.arange(max(0,u-.28),u,.02)];line(c,P,22,YEL,.55)
            sy=1190+58 if u==0 else L(1248,gy,u);shadow(c,540,sy,r);fb(c,bx,by,r,-t*4 if u>0 else 0)
        else:
            q=cl((t-PL)/.5)**2;fb(c,540,L(gy-1.25*k,gy-29,q),31,1);K()
        run=ez(t,T[16]+.35,PK-T[16]-.40);sx=L(230,385,run);sy=L(1440,1330,run)
        taker(c,sx,sy,L(265,235,run),run=t*13 if 0<run<1 else 0,kick=ez(t,PK-.08,.12)*(1-ez(t,PK+.5,.4)),sh=(.93,.90,.80),amp=1 if 0<run<1 else 0)
        c.restore();flash(c,t,PK)
        o=out(t,T[16]);text(c,'SCORE THIS',540,290,112,WH,out=22,sc=pop(t,T[15]+.1)*o);text(c,'= CHAMPIONS',540,410,112,YEL,out=22,sc=pop(t,T[15]+1.3)*o)
        text(c,'PANENKA',540,310,140,YEL,out=24,sc=pop(t,T[16]+.4)*out(t,PK))
        text(c,'KEEPER GOES...',540,300,104,WH,out=20,sc=pop(t,PK+.2)*out(t,T[17]+.25));text(c,'...BALL FLOATS',540,300,104,YEL,out=20,sc=pop(t,T[17]+.3)*out(t,PL));text(c,'RIGHT DOWN',540,290,116,YEL,out=22,sc=pop(t,PL+.03));text(c,'THE MIDDLE!',540,410,116,YEL,out=22,sc=pop(t,PL+.15))
def s_end(c,t):
    if t<T[19]-.1:
        gy=980;k=133;stadium(c,t,gy);goalf(c,540,gy,k)
        KS=[T[18]+1.55,T[18]+2.05,T[18]+2.55]
        for i,(a,X,Z) in enumerate(zip(KS,(-3.2,3.2,-3.15),(1.95,1.9,.35))):
            u=cl((t-a)/.45)
            if u>=1:fb(c,540+X*k,gy-Z*k,29,i)
        keeper(c,540,gy+10,k*1.25,0,1,'smile' if t<KS[0]+.2 else 'flat' if t<KS[1]+.2 else 'sad',look=0 if t<KS[0] else (-1 if t<KS[1] or t>KS[2] else 1),sq=.2)
        for i,(a,X,Z) in enumerate(zip(KS,(-3.2,3.2,-3.15),(1.95,1.9,.35))):
            u=cl((t-a)/.45)
            if 0<u<1:
                x,y=L(540,540+X*k,u),L(1290,gy-Z*k,u);line(c,[(540,1290),(x,y)],20,YEL,.5);fb(c,x,y,L(70,29,u),t*15)
        if t<KS[2]:fb(c,540,1290,70*min(1,pop(t,max([T[18]-1]+[q+.12 for q in KS if q<t]),.2)),0,1355)
        text(c,'IF HE ALWAYS STAYS',540,300,86,WH,out=18,sc=pop(t,T[18]+.2)*out(t,KS[0]));text(c,'AIM FOR THE CORNERS',540,300,68,YEL,out=16,sc=pop(t,KS[0]+.1))
    else:
        rect(c,0,0,540,H,COR);rect(c,540,0,540,H,(.16,.72,.60));a=T[19]
        d=.5-.5*math.cos(max(0,t-a-.2)*3.2)
        c.save();c.rectangle(0,0,540,H);c.clip();keeper(c,110,1130,160,d,1,'o',reach=.9,sh=VI2,glo=YEL);c.restore()
        c.save();c.rectangle(540,0,540,H);c.clip();keeper(c,810,1130,250,0,1,'smile',sh=VI2,glo=YEL,sq=.5+.5*math.sin(t*5));c.restore()
        rect(c,534,0,12,H,WH);x=E[19]
        text(c,'WHAT WOULD YOU DO?',540,290,72,WH,out=18,sc=pop(t,a+.1))
        text(c,'DIVE',270,540,150,WH,out=22,sc=pop(t,x-1.0)*(1+.05*math.sin(t*9)));text(c,'STAY',810,540,150,WH,out=22,sc=pop(t,x-.5)*(1+.05*math.sin(t*9+3)))
B=[0,T[2]-.12,T[5]-.12,T[8]-.12,T[11]-.12,T[14]-.12,T[18]-.12,E[19]+.6]
SC=[s_hook,s_time,s_study,s_save,s_feel,s_pan,s_end]
def frame(t,surf):
    c=C.Context(surf);c.scale(S,S);i=max(j for j in range(7) if t>=B[j]);c.save();SC[i](c,t);c.restore();caption(c,t)
def png(t,fn):
    s=C.ImageSurface(C.FORMAT_ARGB32,W*S,H*S);frame(t,s);s.write_to_png(fn);return s
if __name__=='__main__':
    import sys,time,subprocess
    print(B,len(T))
    ts=[.8,KH+.5,E[1]-.1,T[2]+2.4,T[3]+2.3,T[4]+1.6,T[4]+2.6,T[5]+2.6,T[6]+2.4,T[7]+2.4,T[8]+2.2,T[10]+1,T[11]+3,T[12]+1.7,T[13]+1.6,T[14]+3,T[15]+2,T[16]+1.4,PK+.6,PL-.2,PL+.5,T[18]+1.9,E[18]-.1,E[19]]
    im=[]
    for i,t in enumerate(ts):
        a=time.time();s=C.ImageSurface(C.FORMAT_ARGB32,W*S,H*S);frame(t,s);print(round(time.time()-a,2),end=' ')
        im.append(cv2.resize(np.frombuffer(s.get_data(),np.uint8).reshape(H*S,W*S,4)[...,:3],(480,853),interpolation=cv2.INTER_AREA))
    for k in range(3):cv2.imwrite(f'sheet{k}.jpg',np.vstack([np.hstack(im[k*8:k*8+4]),np.hstack(im[k*8+4:k*8+8])]))
