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
KEY={'WAITED','BANG.','AFTER','OUT!','WRONG?','QUICK.','LIMIT.','TENTH','START.','TIME.','EAR.','BRAIN','LEGS','PUSH.','GUESS.','EYE.','SENSORS','FAIR.','ONE,','EIGHT','LATE.','SPEAKER','EVERY','2022.','FINAL.','0.099','THOUSANDTH','FASTER','GUESS.','GOOD.','LET','RUN?'}
CAP=[]
for i in TL:
    ws=i['x'].upper().split();ch=[];cur=[]
    for w in ws:
        if cur and len(' '.join(cur+[w]))>(30 if w[-1] in '.,?!' else 23):ch.append(cur);cur=[]
        cur.append(w)
        if w[-1] in '.?!' or (w[-1]==',' and len(' '.join(cur))>8):ch.append(cur);cur=[]
    if cur:
        if ch and len(' '.join(ch[-1]+cur))<=27:ch[-1]+=cur
        else:ch.append(cur)
    wt=[sum(len(w)+(3 if w[-1] in '.,?!' else 1)+(14 if w=='0.099' else 9 if w=='2022.' else 0) for w in q) for q in ch];tt=i['t'];tot=sum(wt)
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



# ---- world for this episode: a neon athletics night, runners seen from the side
INK=(.07,.05,.17);NIGHT=(.09,.06,.24);NIGHT2=(.16,.09,.38);TRK=(.86,.30,.20);TRK2=(.78,.25,.18);PINK=(1,.30,.62);AQ=(.20,.92,.90);LIME=(.68,.96,.30);GRN=(.08,.64,.38);BAD=(.92,.12,.28);KEEP=(1,.80,.15);CREAM=(1,.97,.90);VIO=(.50,.30,.95);STEEL=(.62,.66,.78);SK1=(.96,.76,.60);SK2=(.50,.32,.22);SK3=(.78,.55,.39);COR=PINK
mix=lambda a,b,u:tuple(p*(1-u)+q*u for p,q in zip(a,b))
L=lambda a,b,u:a+(b-a)*u
def rect(c,x,y,w,h,col,a=1):c.rectangle(x,y,w,h);c.set_source_rgba(*col,a);c.fill()
def disc(c,x,y,r,col,a=1):c.new_path();c.arc(x,y,max(.001,r),0,7);c.set_source_rgba(*col,a);c.fill()
def ring(c,x,y,r,w,col,a=1):c.new_path();c.arc(x,y,max(.001,r),0,7);c.set_line_width(w);c.set_source_rgba(*col,a);c.stroke()
def poly(c,P,col,a=1):
    c.new_path()
    for q in P:c.line_to(*q)
    c.close_path();c.set_source_rgba(*col,a);c.fill()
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

def ik(A,B,l1,l2,s):
    """joint between A and B; s=+1 or -1 picks the bend"""
    dx,dy=B[0]-A[0],B[1]-A[1];d=min(math.hypot(dx,dy),(l1+l2)*.999)+1e-6;q=math.atan2(dy,dx)
    k=math.acos(cl((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1));J=(A[0]+l1*math.cos(q-s*k),A[1]+l1*math.sin(q-s*k))
    return J,(A[0]+d*math.cos(q),A[1]+d*math.sin(q))
# a pose is hip, shoulder, near foot, far foot, near hand, far hand (x right, y down, ground = 0, person about 1 tall)
MARK=[(-.10,-.34),(.23,-.38),(-.17,-.10),(-.42,-.10),(.27,-.02),(.31,-.02)]
SET=[(-.04,-.49),(.25,-.40),(-.17,-.10),(-.42,-.10),(.27,-.02),(.31,-.02)]
PUSH=[(.10,-.50),(.36,-.70),(-.30,-.11),(.30,-.30),(.60,-.62),(.12,-.50)]
STAND=[(0,-.585),(.0,-.915),(.04,-.05),(-.06,-.05),(.09,-.56),(-.07,-.57)]
def runpose(p,lean=.22):
    b=.02*abs(math.cos(p));hip=(0,-.53-b);sh=(hip[0]+.33*math.sin(lean),hip[1]-.33*math.cos(lean))
    f=lambda q:(.30*math.cos(q)+.02,-.05-.24*max(0,-math.sin(q)))
    def h(q):
        a=.95*math.cos(q);e=(sh[0]+.17*math.sin(a),sh[1]+.17*math.cos(a));k=a+1.45;return (e[0]+.17*math.sin(k),e[1]+.17*math.cos(k))
    return [hip,sh,f(p),f(p+math.pi),h(p+math.pi),h(p)]
def lp(P,Q,u):return [(L(a[0],b[0],u),L(a[1],b[1],u)) for a,b in zip(P,Q)]
def sprinter(c,x,y,h,pose,col,sk=SK3,hair=(.10,.06,.06),face='focus',shorts=None,xray=0,num=None,a=1,shoe=KEEP,shadow=1):
    shorts=shorts or mix(col,INK,.6);hip,sh,f1,f2,h1,h2=pose
    if a<1:c.push_group()
    c.save();c.translate(x,y);c.scale(h,h)
    if shadow:c.save();c.translate(hip[0]*.6,0);c.scale(1,.12);disc(c,0,0,.42,(0,0,.05),.35);c.restore()
    dk=lambda q:mix(q,INK,.28)
    def leg(f,q):
        k,F=ik(hip,f,.27,.27,1);line(c,[hip,k,F],.10,q(sk));line(c,[hip,(L(hip[0],k[0],.62),L(hip[1],k[1],.62))],.145,q(shorts))
        w=math.atan2(F[1]-k[1],F[0]-k[0])-math.pi/2;w=cl(w,-.2,1.2);X=(F[0]+.10*math.cos(w),F[1]+.10*math.sin(w)+.02);line(c,[(F[0]-.02,F[1]+.015),X],.075,q(shoe))
    def arm(H,q):
        e,F=ik(sh,H,.18,.18,-1);line(c,[sh,e,F],.072,q(sk));disc(c,*F,.045,q(sk))
    leg(f2,dk);arm(h2,dk)
    line(c,[hip,sh],.20,col);line(c,[hip,(L(hip[0],sh[0],.12),L(hip[1],sh[1],.12))],.20,shorts)
    nx,ny=sh[0]-hip[0],sh[1]-hip[1];q=math.hypot(nx,ny);nx/=q;ny/=q
    leg(f1,lambda z:z)
    hx=sh[0]+nx*.17+.03;hy=sh[1]+ny*.17-.05;line(c,[sh,(hx,hy)],.09,sk)
    disc(c,hx,hy,.16,sk);disc(c,hx+.155,hy+.03,.030,sk)
    c.new_path();c.arc(hx,hy,.168,math.pi*.72,math.pi*1.80);c.curve_to(hx+.05,hy-.05,hx-.02,hy-.02,hx-.05,hy+.06);c.close_path();c.set_source_rgb(*hair);c.fill()
    disc(c,hx-.02,hy+.03,.036,sk);disc(c,hx-.02,hy+.03,.018,dk(sk))
    disc(c,hx+.085,hy-.012,.036,WH);disc(c,hx+.100,hy-.010,.020,INK)
    c.set_line_width(.020);c.set_line_cap(1);c.set_source_rgb(*INK)
    if face=='focus':line(c,[(hx+.05,hy-.065),(hx+.13,hy-.045)],.018,INK);line(c,[(hx+.08,hy+.085),(hx+.13,hy+.080)],.018,INK)
    elif face=='smile':c.new_path();c.arc(hx+.085,hy+.055,.045,.1,2.2);c.stroke()
    elif face=='o':disc(c,hx+.105,hy+.090,.026,INK)
    else:c.new_path();c.arc(hx+.11,hy+.115,.035,3.5,5.6);c.stroke()
    arm(h1,lambda z:z)
    c.restore()
    if a<1:c.pop_group_to_source();c.paint_with_alpha(a)
    return (x+(hx-.02)*h,y+(hy+.03)*h),(x+hx*h,y+hy*h)      # ear, head centre
def blocks(c,x,y,h,glow=0,col=AQ):
    c.save();c.translate(x,y);c.scale(h,h);rr(c,-.60,-.035,.62,.045,.02);c.set_source_rgb(*STEEL);c.fill()
    for fx in(-.17,-.42):
        poly(c,[(fx-.13,-.02),(fx-.015,-.02),(fx-.055,-.17),(fx-.085,-.17)],mix(STEEL,INK,.35));line(c,[(fx-.01,-.03),(fx-.055,-.17)],.028,mix(WH,col,glow))
        if glow>0:line(c,[(fx-.01,-.03),(fx-.055,-.17)],.075,col,.35*glow)
    c.restore()
def speaker(c,x,y,s,on=0,col=AQ):
    rr(c,x-s*.36,y-s,s*.72,s,s*.10);c.set_source_rgb(.16,.15,.26);c.fill();rr(c,x-s*.36,y-s,s*.72,s,s*.10);c.set_line_width(s*.035);c.set_source_rgb(*mix(STEEL,col,on));c.stroke()
    for q,r in((.72,.15),(.32,.24)):disc(c,x,y-s*q,s*r*(1+.10*on),mix(STEEL,INK,.4));disc(c,x,y-s*q,s*r*.55*(1+.2*on),mix(INK,col,on))
def waves(c,x,y,t,t0,col=AQ,n=3,v=900,a0=-math.pi,a1=math.pi,w=12,life=1.0):
    for i in range(n):
        u=t-t0-i*.12
        if 0<u<life:c.new_path();c.arc(x,y,30+v*u,a0,a1);c.set_line_width(w);c.set_source_rgba(*col,.85*(1-u/life));c.stroke()
def burst(c,x,y,r,o,col=KEEP,n=14):
    if o<=0:return
    poly(c,[(x+r*o*(1 if i%2 else .62)*math.cos(i*math.pi/n+.1),y+r*o*(1 if i%2 else .62)*math.sin(i*math.pi/n+.1)) for i in range(2*n)],col)
rg=np.random.default_rng(5);STARS=[(rg.random()*1300-100,rg.random()*560,rg.random()) for _ in range(150)]
def night(c,t,gy,off=0,lanes=1):
    """stadium at night: sky glow, crowd lights, floodlights, then the orange track from y=gy down"""
    g=C.LinearGradient(0,0,0,gy);g.add_color_stop_rgb(0,*INK);g.add_color_stop_rgb(.7,*NIGHT2);g.add_color_stop_rgb(1,.42,.16,.55);c.rectangle(0,0,W,gy+2);c.set_source(g);c.fill()
    for x,y,q in STARS:
        disc(c,(x-off*.15)%1300-100,gy-40-y*.72,5+7*q,(PINK,AQ,KEEP,VIO,CREAM)[int(q*5)],.16+.34*abs(math.sin(t*(1+2*q)+x)))
    for i in range(4):
        x=(i*420-off*.1)%1680-200
        poly(c,[(x-20,90),(x+20,90),(x+230,gy),(x-230,gy)],(.8,.8,1),.05)
        rr(c,x-70,55,140,56,12);c.set_source_rgb(*mix(INK,STEEL,.4));c.fill()
        for k in range(4):disc(c,x-48+k*32,83,12,CREAM)
    rect(c,0,gy-58,W,58,INK)
    for i in range(-1,9):rect(c,(i*170-off*.6)%1530-200,gy-46,120,34,(PINK,AQ,VIO)[i%3],.75)
    rect(c,0,gy,W,H-gy,TRK)
    if lanes:
        for i,yy in enumerate((0,95,250,470,760)):
            if gy+yy<H:rect(c,0,gy+yy,W,6+i*3,CREAM,.95)
        rect(c,0,gy+95,W,155,TRK2,.6);rect(c,0,gy+470,W,290,TRK2,.6)
def card(c,x,y,h,o,rot=.12):
    """an arm holding up a red card"""
    if o<=0:return
    c.save();c.translate(x,y+h*2.4*(1-o));c.rotate(rot);line(c,[(0,h*4),(0,h*.35)],h*.22,(.93,.93,.97));disc(c,0,h*.30,h*.13,SK1)
    rr(c,-h*.26,-h*.42,h*.52,h*.72,h*.05);c.set_source_rgb(*BAD);c.fill();rr(c,-h*.26,-h*.42,h*.52,h*.72,h*.05);c.set_line_width(h*.02);c.set_source_rgb(*WH);c.stroke();disc(c,-h*.02,h*.27,h*.07,SK1);c.restore()
def hurdle(c,x,y,s):
    line(c,[(x-s*.10,y),(x+s*.35,y)],s*.07,STEEL,1,None,0)
    for q in(0,):line(c,[(x,y),(x,y-s)],s*.07,STEEL)
    rr(c,x-s*.09,y-s*1.06,s*.18,s*.26,s*.03);c.set_source_rgb(*WH);c.fill();rect(c,x-s*.09,y-s*.98,s*.18,s*.09,PINK)
def chip(c,s,y,o,bg=INK,col=WH,sz=86,ln=None):
    if o<=0:return
    c.save();c.translate(540,y);c.scale(o,o);c.select_font_face('Archivo Black');c.set_font_size(sz);w=c.text_extents(s)[4]+90;k=min(1,980/w);c.scale(k,k)
    rr(c,-w/2,-sz*1.02,w,sz*1.5,sz*.35);c.set_source_rgb(*bg);c.fill();rr(c,-w/2,-sz*1.02,w,sz*1.5,sz*.35);c.set_line_width(8);c.set_source_rgb(*(ln or AQ));c.stroke();text(c,s,0,sz*.08,sz,col);c.restore()
