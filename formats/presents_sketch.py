# Comedy sketch: "Which Christmas present are you?"  python3 formats/presents_sketch.py [times...] -> out.mp4 (or stills)
import cairocffi as C, numpy as np, math, random, subprocess, sys, os, wave
W,H,FPS,TOT=1080,1920,30,20.6
INK=(.12,.07,.16);WHITE=(1,1,1);pi=math.pi
hx=lambda q:tuple(int(q[i:i+2],16)/255 for i in(1,3,5))
cl=lambda u:max(0,min(1,u))
ease=lambda u:cl(u)**2*(3-2*cl(u))
def back(u):u=cl(u);return 1+2.7*(u-1)**3+1.7*(u-1)**2
RED,BLUE,PUR,KRAFT=hx('#E8374A'),hx('#2F6BFF'),hx('#8B4DF0'),hx('#D9A066')
GOLD,GREEN,ORANGE=hx('#FFC83D'),hx('#2FA85A'),hx('#FF8A1F')
S=[0,2.0,6.3,10.5,14.2,18.0,TOT]                       # scene starts
# spoken lines: start, end, voice pitch, text
LINES=[(2.35,4.1,430,"They're going to LOVE me!"),(4.55,5.2,190,"Oh. Socks."),(6.7,8.2,150,"I'm CLEARLY the best."),
(9.75,10.4,700,"Hi."),(10.9,12.2,300,"I'm thoughtful."),(14.5,15.6,240,"Dad did me."),(19.0,20.15,430,"Same time next year?")]
def mouth(k,t):
    a,b,_,s=LINES[k];return abs(math.sin((t-a)*17)) if a<t<a+min(b-a,len(s)*.055) else 0
def fo(c,q,w=11):
    c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(*q);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(w);c.stroke()
def rr(c,x,y,w,h,r):
    c.new_sub_path()
    for a,b,g in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):c.arc(a,b,r,math.radians(g),math.radians(g+90))
    c.close_path()
def text(c,s,x,y,sz,fill=INK,stroke=None,sw=0,scale=1,mx=900):
    c.save();c.translate(x,y);c.scale(scale,scale);c.select_font_face('Archivo Black');c.set_font_size(sz);e=c.text_extents(s)
    if e[2]>mx:c.set_font_size(sz*mx/e[2]);e=c.text_extents(s);sz*=1
    c.move_to(-e[2]/2-e[0],sz*.36);c.text_path(s)
    if stroke:c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgb(*stroke);c.set_line_width(sw);c.stroke_preserve()
    c.set_source_rgb(*fill);c.fill();c.restore()
def title(c,s,u,y=215,sz=124,fill=WHITE):text(c,s,W/2,y,sz,fill,INK,30,scale=.55+.45*back(u/.22),mx=930)
def bubble(c,lines,x,y,tx,ty,t,t0,t1,sz=74,fill=WHITE):
    if not t0<=t<t1:return
    u=.4+.6*back((t-t0)/.18);c.save();c.translate(tx,ty);c.scale(u,u);c.translate(-tx,-ty)
    c.select_font_face('Archivo Black');c.set_font_size(sz);w=max(c.text_extents(l)[2] for l in lines)+90;h=len(lines)*sz*1.12+66
    c.move_to(x-38,y);c.line_to(tx,ty);c.line_to(x+38,y);c.close_path();fo(c,fill,22)
    rr(c,x-w/2,y-h/2,w,h,52);fo(c,fill,11)
    c.move_to(x-31,y+(h/2-9 if ty>y else -h/2+9));c.line_to(tx+(x-tx)*.12,ty+(y-ty)*.12);c.line_to(x+31,y+(h/2-9 if ty>y else -h/2+9));c.close_path();c.set_source_rgb(*fill);c.fill()
    for i,l in enumerate(lines):text(c,l,x,y+(i-(len(lines)-1)/2)*sz*1.12,sz)
    c.restore()
def eye(c,x,y,r,look,lid=0,blink=False,lidc=RED):
    if blink:
        c.move_to(x-r*.8,y);c.line_to(x+r*.8,y);c.set_source_rgb(*INK);c.set_line_width(r*.35);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke();return
    c.save();c.translate(x,y);c.scale(1,1.18);c.arc(0,0,r,0,7);c.restore();c.save();c.set_source_rgb(*WHITE);c.fill_preserve();c.clip()
    c.arc(x+look[0]*r*.45,y+look[1]*r*.5,r*.5,0,7);c.set_source_rgb(*INK);c.fill()
    c.arc(x+look[0]*r*.45-r*.16,y+look[1]*r*.5-r*.2,r*.14,0,7);c.set_source_rgb(*WHITE);c.fill()
    if lid:
        c.rectangle(x-r*1.2,y-r*1.4,r*2.4,r*2.8*lid);c.set_source_rgb(*[.82*q for q in lidc]);c.fill()
        c.rectangle(x-r*1.2,y-r*1.4+r*2.8*lid,r*2.4,r*.17);c.set_source_rgb(*INK);c.fill()
    c.restore();c.save();c.translate(x,y);c.scale(1,1.18);c.arc(0,0,r,0,7);c.restore();c.set_source_rgb(*INK);c.set_line_width(r*.2);c.stroke()
def face(c,x,y,r,mood='smile',look=(0,0),talk=0,lid=0,blink=False,lidc=RED,eyes=(1,1)):
    for s,e in zip((-1,1),eyes):
        if e:eye(c,x+s*r*1.12,y,r,look,lid,blink,lidc)
    mx,my=x+look[0]*r*.25,y+r*1.75;c.set_source_rgb(*INK);c.set_line_width(r*.27);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.new_path()
    if mood=='grin' or talk>.12:
        w=r*(1.25 if mood=='grin' else .75);h=r*(.55 if mood=='grin' else .15)+talk*r*.75
        c.move_to(mx-w,my-r*.25);c.curve_to(mx-w*.9,my+h*1.4,mx+w*.9,my+h*1.4,mx+w,my-r*.25);c.close_path();c.fill_preserve();c.stroke()
        if mood=='grin':
            c.move_to(mx-w*.86,my-r*.2);c.line_to(mx+w*.86,my-r*.2);c.line_to(mx+w*.72,my+r*.13);c.line_to(mx-w*.72,my+r*.13);c.close_path();c.set_source_rgb(*WHITE);c.fill()
    elif mood=='flat':c.move_to(mx-r*.6,my);c.line_to(mx+r*.6,my);c.stroke()
    elif mood=='smug':c.move_to(mx-r*.7,my+r*.1);c.curve_to(mx-r*.2,my+r*.45,mx+r*.5,my+r*.3,mx+r*.85,my-r*.3);c.stroke()
    elif mood=='o':c.arc(mx,my,r*.3,0,7);c.fill()
    else:c.arc(mx,my-r*.5,r*.75,.17*pi,.83*pi);c.stroke()
def bow(c,x,y,s,q=GOLD):
    for g in(-1,1):
        c.move_to(x,y);c.curve_to(x+g*s*.4,y-s*1.0,x+g*s*1.35,y-s*.9,x+g*s*1.2,y-s*.2);c.curve_to(x+g*s*1.1,y+s*.25,x+g*s*.4,y+s*.2,x,y);c.close_path();fo(c,q)
    c.arc(x,y-s*.08,s*.27,0,7);fo(c,q)
def begin(c,x,y,s,rot=0,sq=0):c.save();c.translate(x,y);c.rotate(rot);c.scale(s*(1+sq*.6),s*(1-sq))
# --- characters: origin = middle of the base, about 400 px wide
def sockpath(c):
    c.new_path();c.move_to(-130,-440);c.line_to(75,-440);c.line_to(75,-250);c.curve_to(85,-205,180,-215,225,-185);c.curve_to(300,-130,275,0,190,0);c.line_to(-50,0);c.curve_to(-125,0,-140,-50,-135,-120);c.close_path()
def sock(c,wrapped=True,**f):
    sockpath(c);fo(c,GREEN if wrapped else RED);c.save();sockpath(c);c.clip()
    if wrapped:
        c.set_source_rgb(1,.95,.8)
        for i in range(6):
            for j in range(7):c.new_sub_path();c.arc(-130+i*80+(j%2)*40,-430+j*72,11,0,7)
        c.fill()
    else:
        c.set_source_rgb(1,.93,.85)
        for y in(-345,-70):c.rectangle(-200,y,600,34)
        c.fill();c.arc(270,-60,95,0,7);c.fill()
    c.restore();sockpath(c);c.set_source_rgb(*INK);c.set_line_width(11);c.stroke()
    if wrapped:bow(c,-28,-440,82,RED)
    else:rr(c,-150,-470,245,80,24);fo(c,(1,.93,.85))
    face(c,-25,-235,47,**f)
def box(c,q=BLUE,rib=GOLD,lid=0,**f):
    rr(c,-200,-330,400,330,18);fo(c,q);c.rectangle(-32,-330,64,330);fo(c,rib,9)
    c.save();c.translate(-215,-330);c.rotate(-lid);c.translate(215,330)
    rr(c,-222,-395,444,82,16);fo(c,tuple(min(1,x*1.18+.05) for x in q));c.rectangle(-36,-395,72,82);fo(c,rib,9);bow(c,0,-395,95,rib);c.restore()
    c.save();rr(c,-150,-268,300,205,70);c.set_source_rgb(*q);c.fill();c.restore()
    face(c,0,-195,52,lidc=q,**f)
def satsuma(c,**f):
    c.arc(0,-100,105,0,7);fo(c,ORANGE)
    c.move_to(0,-200);c.curve_to(25,-260,95,-255,110,-225);c.curve_to(80,-190,30,-190,0,-200);fo(c,GREEN,9);face(c,0,-120,30,lidc=ORANGE,**f)
def card(c,**f):
    c.save();c.rotate(-.05);rr(c,-215,-280,430,280,34);fo(c,PUR);c.rectangle(-210,-62,420,30);c.set_source_rgb(*GOLD);c.fill()
    text(c,'£10',-142,-238,52,GOLD);bow(c,165,-272,55,RED);face(c,15,-180,43,lidc=PUR,**f);c.restore()
LUMP=[(-205,-40),(-238,-170),(-170,-250),(-190,-345),(-70,-330),(-10,-420),(75,-345),(190,-370),(180,-250),(245,-175),(195,-85),(215,-5),(60,-22),(-60,5)]
def lump(c,shake=0,**f):
    c.new_path();[c.line_to(*p) for p in LUMP];c.close_path();fo(c,KRAFT)
    c.set_source_rgb(*[.72*x for x in KRAFT]);c.set_line_width(7)
    for a in((-170,-250,-95,-215),(75,-345,60,-270),(180,-250,120,-225),(-205,-40,-120,-75),(195,-85,130,-60)):c.move_to(*a[:2]);c.line_to(*a[2:]);c.stroke()
    f['eyes']=(1,0);face(c,-20,-215,56,lidc=KRAFT,**f)
    for x,y,w,a in((70,-225,250,.5),(75,-205,240,-.45),(-130,-310,170,-.6),(-120,-60,210,.25),(110,-60,230,-.2),(30,-360,170,.15),(185,-150,150,1.4),(-205,-160,150,1.3)):
        c.save();c.translate(x,y);c.rotate(a);c.new_path();c.move_to(-w/2,-27)
        for i in range(5):c.line_to(-w/2+(8 if i%2 else 0),-27+i*13.5)
        c.line_to(w/2,27)
        for i in range(5):c.line_to(w/2-(8 if i%2 else 0),27-i*13.5)
        c.close_path();c.set_source_rgba(.93,.97,1,.8);c.fill_preserve();c.set_source_rgba(*INK,.55);c.set_line_width(4);c.stroke();c.restore()
# --- tools
def scissors(c,o):
    for g in(-1,1):
        c.save();c.rotate(g*o);c.move_to(-16*g,20);c.line_to(-6*g,-210);c.line_to(20*g,-20);c.close_path();fo(c,(.82,.86,.92),8)
        c.arc(-g*42,75,42,0,7);c.set_source_rgb(*INK);c.set_line_width(34);c.stroke_preserve();c.set_source_rgb(*RED);c.set_line_width(18);c.stroke();c.restore()
    c.arc(0,0,12,0,7);fo(c,GOLD,6)
def teeth(c,o):
    for g in(-1,1):
        c.save();c.translate(0,g*(14+o*34));rr(c,-105,-62 if g<0 else 0,210,62,28);fo(c,hx('#FF6F8E'),9)
        for i in range(5):rr(c,-88+i*36,-26 if g<0 else -12,32,38,8);fo(c,WHITE,6)
        c.restore()
def saw(c,b):
    n=16;top=[(-230+i*400/n,-55+b*math.sin(i/n*pi)*60) for i in range(n+1)];c.new_path();[c.line_to(*p) for p in top]
    for i in range(n,-1,-1):x,y=top[i];c.line_to(x,y+80-(i/n<.2)*20);c.line_to(x-12,y+102)
    c.close_path();fo(c,(.82,.86,.92),8);rr(c,150,-85,135,150,38);fo(c,hx('#B4622D'));rr(c,188,-45,60,70,24);fo(c,hx('#FFE2B8'),8)
def cross(c,x,y,u):
    if u<=0:return
    c.save();c.translate(x,y);s=.4+.6*back(u/.15);c.scale(s,s);c.set_line_cap(C.LINE_CAP_ROUND)
    for q,w in((INK,46),(RED,26)):
        c.set_source_rgb(*q);c.set_line_width(w)
        for g in(-1,1):c.move_to(-48*g,-48);c.line_to(48*g,48);c.stroke()
    c.restore()
# --- room
def room(wall,tree=True):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);c.set_source_rgb(*wall);c.paint();FL=1060
    c.set_source_rgba(1,1,1,.09)
    for i in range(0,W,180):c.rectangle(i,0,90,FL)
    c.fill()
    if tree:
        c.rectangle(500,930,80,150);fo(c,hx('#8A5A33'))
        for y,w,h in((960,470,360),(760,390,330),(580,300,290)):c.move_to(540-w,y);c.line_to(540,y-h);c.line_to(540+w,y);c.curve_to(540+w*.4,y+46,540-w*.4,y+46,540-w,y);c.close_path();fo(c,hx('#1F7A4D'))
        r=random.Random(5)
        for x,y in((330,900),(520,860),(720,925),(620,730),(400,725),(500,560),(600,520),(830,930),(250,935)):c.arc(x,y,24,0,7);fo(c,r.choice([RED,GOLD,BLUE,hx('#FF7AC0')]),8)
    c.rectangle(-20,FL,W+40,H);fo(c,hx('#C98652'));c.set_source_rgba(*INK,.16);c.set_line_width(6)
    for i in range(1,8):y=FL+i*i*14+i*22;c.move_to(0,y);c.line_to(W,y);c.stroke()
    c.save();c.translate(540,1400);c.scale(1,.36);c.arc(0,0,560,0,7);c.restore();fo(c,hx('#F6E3C5'));c.save();c.translate(540,1400);c.scale(1,.36);c.arc(0,0,490,0,7);c.restore();c.set_source_rgb(*RED);c.set_line_width(12);c.stroke()
    return s
WALL=[hx(q) for q in('#7FC7D9','#FFB3C1','#9DB8FF','#D3B6FF','#FFD98A')]
ROOMS=[room(WALL[0])]+[room(w,False) for w in WALL[1:]]+[None];ROOMS[5]=ROOMS[0]
def lights(c,t):
    pts=[(i*W/9,48+42*math.sin((i%3)/3*pi)) for i in range(10)];c.move_to(*pts[0]);[c.line_to(*p) for p in pts[1:]];c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
    for i,(x,y) in enumerate(pts):
        on=(int(t*2.5)+i)%2;q=[RED,GOLD,GREEN,BLUE][i%4]
        if on:c.arc(x,y+18,40,0,7);c.set_source_rgba(*q,.3);c.fill()
        c.arc(x,y+18,17,0,7);fo(c,q if on else tuple(.6*a+.2 for a in q),6)
rnd=random.Random(3);BITS=[(rnd.uniform(-1,1),rnd.uniform(.3,1.3),rnd.uniform(0,6),rnd.uniform(18,46)) for _ in range(46)]
def burst(c,x,y,u,cols,n=46):
    if not 0<u<1.3:return
    for i,(a,b,d,z) in enumerate(BITS[:n]):
        c.save();c.translate(x+a*560*(1-math.exp(-3.5*u)),y-b*620*(1-math.exp(-3*u))+1150*u*u);c.rotate(d+a*7*u);c.move_to(-z,-z*.5);c.line_to(z*.7,-z*.7);c.line_to(z,z*.4);c.line_to(-z*.5,z*.6);c.close_path();c.restore();fo(c,cols[i%len(cols)],5)
def shadow(c,x,y,w,a=.2):c.save();c.translate(x,y);c.scale(1,.2);c.arc(0,0,w,0,7);c.restore();c.set_source_rgba(*INK,a);c.fill()
bob=lambda t,p:.045*math.sin(t*2*pi*1.25+p)
bl=lambda t,p:(t+p)%2.6<.11 and t>.4
POS=[(300,1100),(775,1100),(270,1480),(725,1480)]        # box, lump, sock, card
def group(c,t,t0,looks=None,sockon=True,wrapped=True,sockpos=None,sockrot=0,socksq=None,moods=None):
    m=moods or ['smug','smile','grin','smile'];lk=looks or [(math.sin(t*2.2+i)*.0,0) for i in range(4)]
    def pop(i):return .8+.2*back((t-t0-i*.05)/.25) if t0>0 else 1
    for i,(x,y) in enumerate(POS):
        if i==2:continue
        shadow(c,x,y,215);begin(c,x,y,[.95,.92,1,.98][i]*pop(i),0,bob(t,i*1.4));kw=dict(look=lk[i],mood=m[i],blink=bl(t,i*.7))
        if i==0:boxl(c,.36,kw)
        elif i==1:lump(c,**kw)
        else:card(c,**kw)
        c.restore()
    if sockon:
        x,y=sockpos or POS[2];shadow(c,POS[2][0]+25,1480,200*(1 if y>1300 else .5));begin(c,x,y,.98,sockrot,bob(t,2.8) if socksq is None else socksq);sock(c,wrapped,mood='grin',look=lk[2],blink=bl(t,1.9),talk=mouth(6,t));c.restore()
def boxl(c,l,kw,q=BLUE,rib=GOLD):
    # box with sleepy, smug eyelids
    global face;f0=face
    def g(*a,**k):k['lid']=l;return f0(*a,**k)
    face=g
    try:box(c,q,rib,**kw)
    finally:face=f0
def scene(c,t):
    k=max(i for i in range(6) if t>=S[i]);u=t-S[k];c.set_source_surface(ROOMS[k]);c.paint();lights(c,t)
    if k==0:
        group(c,t,0);title(c,'WHICH PRESENT',.3,235,118);title(c,'ARE YOU?',.3,375,150,GOLD)
    if k==1:
        rip=4.25;x,y,rot,sq=490,1440,0,bob(t,0)
        if t>rip:sq=.25*math.exp(-(t-rip)*8)*math.cos((t-rip)*30)
        th=t-5.3
        if th>0:x+=th*620;y-=th*2500-th*th*1500;rot=th*13
        elif th>-.2:sq=.25*(th+.2)/.2
        if th<=0:shadow(c,500,1440,330)
        if y>-400:begin(c,x,y,1.62*(1-.35*cl(th)),rot,sq);sock(c,t<rip,mood='grin',look=(0,-.1),talk=mouth(0,t),blink=bl(t,.4));c.restore()
        burst(c,500,1150,t-rip,[GREEN,GREEN,(1,.95,.8),RED])
        title(c,'THE SOCKS',u,235,140,GREEN if t<rip else RED)
        bubble(c,["They're going","to LOVE me!"],500,480,455,715,t,2.35,4.15,78)
        bubble(c,["Oh. Socks."],370,1545,190,1760,t,4.55,5.5,78,hx('#FFF3B0'))
        if th>.35:text(c,'WHEEE!',540,900,130*(1+.0*th),WHITE,INK,28,scale=.5+.5*back((th-.35)/.2))
    if k==2:
        P=[8.3,8.8,9.3];n=sum(t>=p for p in P);last=P[n-1] if n else S[2]
        sq=bob(t,1)+(.3*math.exp(-(t-last)*9)*math.cos((t-last)*32) if n else 0);sc=[1.72,1.15,.7,1.1][n];X=500
        shadow(c,X,1440,[380,260,160,130][n]);begin(c,X,1440,sc,0,sq)
        if n==3:satsuma(c,mood='smile',look=(0,0),talk=mouth(3,t),blink=bl(t,.2))
        else:boxl(c,.42 if n==0 else 0,dict(mood='smug' if n==0 else 'o',talk=mouth(2,t),look=(.2,0) if n==0 else (0,-.5)),[BLUE,hx('#19B5A5'),hx('#F0449A')][n],[GOLD,WHITE,GOLD][n])
        c.restore()
        for i,p in enumerate(P):burst(c,X,1440-300*[1.5,1,.6][i],t-p,[[BLUE,GOLD],[hx('#19B5A5'),WHITE],[hx('#F0449A'),GOLD]][i],24)
        title(c,'THE BIG BOX' if n<3 else 'A SATSUMA.',u if n<3 else t-P[2],235,140,(.45,.62,1) if n<3 else ORANGE)
        if n in(1,2):text(c,['ANOTHER BOX...','ANOTHER BOX?!'][n-1],540,440,86,WHITE,INK,22,scale=.6+.4*back((t-last)/.15))
        bubble(c,["I'm CLEARLY","the best."],520,460,500,640,t,6.7,8.25,80)
        bubble(c,["Hi."],500,930,500,1165,t,9.75,10.5,96)
    if k==3:
        a=ease((t-12.55)/.55);un=a>.5
        for i,(x,y,s) in enumerate(((215,1130,.88),(845,1130,.86),(500,1010,.72))):
            d=500-x;w=1-back((t-12.1-.07*i)/.35);y+=700*w*(i==2)
            if t<12.1+.07*i:continue
            x+=[-600,600,0][i]*w;L=(max(-1,min(1,d/250))*a,.75*a) if i<2 else (0,.95*a)
            shadow(c,x,y,200*s);begin(c,x,y,s,0,bob(t,i)*(1-a));kw=dict(mood='flat' if un else 'smile',look=L)
            if i==0:boxl(c,.42*a,kw)
            elif i==1:lump(c,lid=.38*a,**kw)
            else:sock(c,False,lid=.38*a,**kw)
            c.restore()
        shadow(c,500,1500,260);begin(c,500,1500,1.3*(.8+.2*back(u/.25)),0,bob(t,2)*(1-a))
        lk=(0,0) if t<13.15 else ((-1,-.3) if t<13.5 else (1,-.3));card(c,mood='smile' if t<13.15 else 'flat',look=lk,talk=mouth(4,t),blink=bl(t,.9));c.restore()
        if t>13.1:                                         # bead of sweat
            v=t-13.1;x,y=735,1190+v*70;c.move_to(x,y-34);c.curve_to(x+32,y+8,x+20,y+30,x,y+30);c.curve_to(x-20,y+30,x-32,y+8,x,y-34);c.close_path();fo(c,hx('#7FD4FF'),7)
        title(c,'THE GIFT CARD',u,235,130,hx('#C79BFF'))
        bubble(c,["I'm thoughtful."],500,900,500,1140,t,10.9,12.12,92)
        if t>12.75:[(c.new_path(),c.arc(420+80*q,440,24*back((t-12.75-.15*q)/.2),0,7),fo(c,WHITE)) for q in range(3) if t>12.76+.15*q]
    if k==4:
        HIT=[15.95,16.6,17.25];j=0
        for h in HIT:
            if t>h:j+=.03*math.exp(-(t-h)*7)*math.sin((t-h)*60)
        shadow(c,490,1440,370);begin(c,490,1440,1.55*(.85+.15*back(u/.25)),j,bob(t,.6))
        lump(c,mood='smile' if t<17.5 else 'grin',look=(0,0) if t<15.7 else ((.9,-.2) if t<17.4 else (0,0)),talk=mouth(5,t),blink=bl(t,.5));c.restore()
        title(c,'WRAPPED BY DAD',u,235,124,hx('#FFB65C'))
        bubble(c,["Dad did me."],470,480,455,790,t,14.5,15.65,88)
        for i,h in enumerate(HIT):
            v=t-h+.3
            if 0<v<.62:
                if v<.3:q=ease(v/.3);x,y,r=1150-370*q,850+110*q,-1.15
                else:w=v-.3;x,y,r=780+w*1500,960-w*1500+w*w*3000,-1.15+w*9
                c.save();c.translate(x,y);c.scale(1.35,1.35);c.rotate(r if i==0 else (r+1.15));[scissors,teeth,saw][i](c,[.32*abs(math.sin(v*22)),abs(math.sin(v*22)),1.2*math.sin(v*30)*(v>.3)][i]);c.restore()
            if t>h:                                        # score row
                x=[270,540,810][i];s=.5+.5*back((t-h)/.18);c.save();c.translate(x,480);c.scale(s,s);rr(c,-120,-105,240,210,44);fo(c,WHITE)
                c.save();c.translate(0,[28,0,8][i]);c.scale(*[(.72,.72),(.85,.85),(.4,.55)][i]);[scissors,teeth,saw][i](c,[.3,.4,0][i]);c.restore();c.restore();cross(c,x+75,565,t-h-.12)
            if 0<t-h<.4:
                for q in range(7):
                    a=q*2*pi/7;e=(t-h)/.4;c.move_to(760+math.cos(a)*(60+120*e),985+math.sin(a)*(60+120*e));c.line_to(760+math.cos(a)*(100+190*e),985+math.sin(a)*(100+190*e));c.set_line_width(16*(1-e)+1);c.set_source_rgb(*GOLD);c.stroke()
    if k==5:
        LD=18.75;v=t-LD;rew=20.2;L=[(0,0)]*4;sq=None;pos=None;rot=0
        if v<0:pos=(270,1480-(-v/.55)*1700);rot=v*9;up=-1 if v>-.55 else -.2;L=[(-.2,up),(-.7,up),(0,0),(-.7,up)]
        elif v<1.4:L=[(0,1),(-.9,.8),(0,0),(-1,.1)];sq=.4*math.exp(-v*6)*math.cos(v*24)+bob(t,2.8)
        if t>rew:sq=bob(t,2.8)+.2*math.exp(-(t-rew)*12)*math.cos((t-rew)*35)
        nm=['o','o','grin','o'] if v<.7 else None
        group(c,t,0,L,v>-.6,t>rew,pos,rot,sq,nm)
        burst(c,270,1300,t-rew,[GREEN,(1,.95,.8),RED],20)
        if t<rew-.05:title(c,'WHICH ONE ARE YOU?',u,235,130,GOLD)
        else:title(c,'WHICH PRESENT',.3,235,118);title(c,'ARE YOU?',.3,375,150,GOLD)
        bubble(c,["Same time","next year?"],300,665,150,1010,t,19.0,20.18,84)
    if k and u<.1:c.set_source_rgba(1,1,1,.55*(1-u/.1));c.paint()
# --- sound: everything synthesised here, original tune
def sound():
    SR=44100;n=int(TOT*SR);o=np.zeros((n+SR*2,2));rng=np.random.default_rng(2)
    def add(v,s,g=1,pan=0):i=int(v*SR);o[i:i+len(s),0]+=s*g*(1-pan*.5);o[i:i+len(s),1]+=s*g*(1+pan*.5)
    T=lambda d:np.arange(int(d*SR))/SR
    hz=lambda m:440*2**((m-69)/12)
    def pluck(m,d=.35):t=T(d);f=hz(m);return (np.sin(2*pi*f*t)+.45*np.sin(4*pi*f*t)*np.exp(-t*12)+.2*np.sin(6*pi*f*t)*np.exp(-t*20))*np.exp(-t*10)*np.minimum(1,t*500)*np.minimum(1,(d-t)*60)
    def sweep(a,b,d):t=T(d);return np.sin(2*pi*np.cumsum(a*(b/a)**(t/d))/SR)*np.sin(pi*t/d)
    def noise(d,k,hp=True):x=rng.normal(size=int(d*SR));x=np.diff(x,prepend=0) if hp else np.convolve(x,np.ones(12)/12,'same');return x*np.exp(-T(d)*k)
    t=T(.25);kick=np.sin(2*pi*(50*t+3*(1-np.exp(-t*30))))*np.exp(-t*14)
    bt=TOT/44;CH=[[60,64,67],[57,60,64],[65,69,72],[67,71,74]];MEL=[7,None,4,7,9,7,None,4,5,None,9,5,7,None,2,None]
    MUTE=lambda v:12.6<v<14.15                              # awkward silence
    for b in range(44):
        v=b*bt;ch=CH[(b//4)%4]
        if MUTE(v):continue
        add(v,pluck(ch[0]-24+(7 if b%2 else 0),.4),.42);add(v+bt/2,pluck(ch[1]),.1,-.4);add(v+bt/2,pluck(ch[2]),.1,.4)
        if b%2==0:add(v,kick,.3)
        for q in(0,.5):
            j=noise(.09,45);add(v+q*bt,j,.05 if q else .085)
        q=MEL[b%16]
        if q is not None:add(v,pluck(72+q,.4),.13,.15)
    for a,b,p,s in LINES:                                   # cartoon babble voices
        m=min(b-a,len(s)*.055);k=max(1,round(m/.115))
        for i in range(k):
            t=T(.1);f=p*(1+.16*math.sin(i*2.1)+(.25*i/k if s.endswith('?') else -.1*i/k))*(1+.03*np.sin(t*60));ph=2*pi*np.cumsum(f)/SR;F1=500+300*(i%3);x=0
            for h in range(1,16):x=x+np.sin(h*ph)*(math.exp(-((h*p-F1)/260)**2)+.6*math.exp(-((h*p-F1*2.6)/420)**2)+.12/h)
            add(a+i*.115,np.tanh(x)*np.sin(pi*t/.1)**.6,.3)
    pop=sweep(300,1100,.09)
    for v in S[1:6]:add(v-.06,sweep(300,1400,.16),.2);add(v,noise(.12,30),.12)
    for i in range(5):add(4.2+i*.045,noise(.09,22),.38,(i-2)/3)   # paper rip
    add(5.3,sweep(350,2200,.75),.33);add(5.3,noise(.4,8,False),.5)
    for i,v in enumerate((8.3,8.8,9.3)):add(v,pop,.6);add(v,noise(.15,25),.25);add(v,pluck(76-i*5,.5),.4)
    add(9.42,sweep(500,200,.35),.28)
    for v in(12.1,12.17,12.24):add(v,pop,.35)
    for v in(13.0,13.12,13.24,13.7,13.82,13.94):t=T(.07);add(v,np.sin(2*pi*4300*t)*np.sin(2*pi*32*t)*np.sin(pi*t/.07),.13,.5)  # crickets
    for i,v in enumerate((15.95,16.6,17.25)):
        for q in range(4):add(v-.28+q*.07,[noise(.05,70),pluck(96,.06),noise(.07,30)][i],.28)
        add(v,kick,.9);add(v,sweep(900-200*i,250,.3),.4);add(v+.14,pluck(48,.4)+pluck(49,.4),.4)
    add(18.2,sweep(1800,350,.55),.3);add(18.75,kick,1);add(18.75,sweep(180,420,.2),.5);add(18.78,noise(.1,30,False),.6)
    add(20.2,pop,.55);add(20.2,noise(.12,25),.25);add(20.2,pluck(84,.35),.4)
    o=o[:n]*1.0;fd=np.minimum(1,np.arange(n,0,-1)/1500);o=np.tanh(o*1.35)*.88*fd[:,None]
    w=wave.open('a.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes());w.close()
if __name__=='__main__':
    sf=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(sf);st=[float(a) for a in sys.argv[1:]]
    for i,t in enumerate(st):scene(c,t);sf.write_to_png(f'/tmp/s{i:02d}.png')
    if not st:
        sound();p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -i a.wav -map 0:v -map 1:a -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart out.part.mp4'.split(),stdin=subprocess.PIPE)
        for f in range(round(TOT*FPS)):scene(c,f/FPS);sf.flush();p.stdin.write(sf.get_data())
        p.stdin.close();r=p.wait();r or os.replace('out.part.mp4','out.mp4');sys.exit(r)
