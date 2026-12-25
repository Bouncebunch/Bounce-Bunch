# Would you rather, Boxing Day. The four Bunch characters vote. python3 formats/would_you_rather.py [times]
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
L=5.2;V=3.1;END=3*L;TOT=END+2.5
BUNCH=[(RED,'santa'),(BLUE,'party'),(GREEN,'leaf'),(YELLOW,'crown')]
def sandwich(c):
    for dx in(-70,75):
        c.move_to(dx-95,75);c.line_to(dx+95,75);c.line_to(dx,-95);c.close_path();fo(c,hx('#F4D9A0'));c.move_to(dx-70,40);c.line_to(dx+70,40);c.set_source_rgb(*hx('#A8683A'));c.set_line_width(22);c.stroke();c.move_to(dx-62,20);c.line_to(dx+62,20);c.set_source_rgb(*GREEN);c.set_line_width(14);c.stroke()
def pudding(c):
    c.arc(0,20,115,0,7);fo(c,hx('#6B3A22'));c.move_to(-108,-15);c.curve_to(-90,-130,90,-130,108,-15);c.curve_to(90,40,70,-15,45,10);c.curve_to(20,50,0,-10,-25,15);c.curve_to(-55,45,-80,0,-108,-15);fo(c,WHITE)
    for g in(-1,1):c.save();c.translate(g*32,-108);c.rotate(g*.4);c.scale(1,.5);c.arc(0,0,34,0,7);c.restore();fo(c,GREEN,7)
    c.arc(0,-108,17,0,7);fo(c,RED,7)
def rain(c):
    for i in range(5):c.move_to(-120+i*60,55);c.line_to(-135+i*60,110);c.set_source_rgb(*BLUE);c.set_line_width(14);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    for x,y,r in((-70,-5,60),(0,-45,75),(75,-5,58)):c.new_sub_path();c.arc(x,y,r,0,7)
    fo(c,hx('#D7DEEC'));c.rectangle(-75,-25,150,70);c.set_source_rgb(*hx('#D7DEEC'));c.fill()
def pyjamas(c):
    c.move_to(-60,-95);c.line_to(-150,-35);c.line_to(-115,25);c.line_to(-75,0);c.line_to(-75,110);c.line_to(75,110);c.line_to(75,0);c.line_to(115,25);c.line_to(150,-35);c.line_to(60,-95);c.curve_to(30,-60,-30,-60,-60,-95);c.close_path();fo(c,hx('#8FB4FF'))
    for x in(-45,45):c.move_to(x,-50 if abs(x)<50 else 0);c.line_to(x,100);c.set_source_rgb(*WHITE);c.set_line_width(12);c.stroke()
    for y in(-20,25,70):c.arc(0,y,9,0,7);c.set_source_rgb(*INK);c.fill()
def plates(c):
    for i in range(5):c.save();c.translate((-1)**i*8,95-i*38);c.scale(1,.24);c.new_path();c.arc(0,0,125,0,7);c.restore();fo(c,WHITE if i%2 else hx('#BFD6FF'))
    for x,y,r in((-95,-95,20),(85,-100,26),(20,-125,15)):c.new_path();c.arc(x,y,r,0,7);fo(c,hx('#E6F6FF'),6)
def robot(c):
    c.rectangle(-70,0,140,105);fo(c,hx('#B7BDCB'));c.rectangle(-55,-105,110,90);fo(c,YELLOW)
    for g in(-1,1):c.new_path();c.arc(g*24,-62,13,0,7);fo(c,WHITE,6);c.move_to(g*70,30);c.line_to(g*125,65 if g>0 else -10);c.set_source_rgb(*INK);c.set_line_width(20);c.stroke()
    c.move_to(0,-105);c.line_to(0,-135);c.set_line_width(9);c.stroke();c.new_path();c.arc(0,-140,13,0,7);fo(c,RED,6);c.rectangle(-30,35,60,35);fo(c,RED,7)
Q=[('TURKEY SANDWICH','FOR EVERY MEAL',sandwich,'PUDDING','FOR EVERY MEAL',pudding,[0,1,0,1]),
   ('BIG WALK','IN THE RAIN',rain,'PYJAMAS','UNTIL NEW YEAR',pyjamas,[1,1,0,1]),
   ('WASH UP','EVERYTHING',plates,'BUILD EVERY TOY','NO INSTRUCTIONS',robot,[0,1,1,0])]
CO=[(hx('#FF8E7A'),hx('#7FB2FF')),(hx('#8FD6C0'),hx('#C6A5FF')),(hx('#FFC45E'),hx('#F79AC8'))]
def frame(c,t):
    if t>=END-1e-6:
        o=t-END;rays(c,hx('#D4C2FF'),t);text(c,'THE BUNCH',540,220,120,WHITE,INK,26,.5+.5*back(o/.2));text(c,'HAS VOTED',540,345,120,WHITE,INK,26,.5+.5*back((o-.08)/.2))
        for i,(q,h) in enumerate(BUNCH):face(c,330+420*(i%2),700+390*(i//2)-abs(math.sin(o*6+i))*30,150*back((o-.05*i)/.3)+.1,q,(0,-.2),'win',h)
        if o>.5:text(c,'YOUR TURN!',540,1420,104,INK,None,0,.6+.4*back((o-.5)/.2))
        return
    k=min(2,int(t/L+1e-6));u=t-k*L;a=Q[k];first=k==0
    for s in(0,1):
        inn=1 if first else ease(u/.3);c.save();c.translate((-1 if s==0 else 1)*(1-inn)*1080,0);c.rectangle(0,853*s,1080,853+s*300);c.set_source_rgb(*CO[k][s]);c.fill()
        cy=590 if s==0 else 1200;g=1+.03*math.sin(t*4+s*2);won=u>V
        c.save();c.translate(540,cy-20);c.scale(1.35*g,1.35*g);c.rotate(.05*math.sin(t*3+s));a[2+3*s](c);c.restore()
        ty=235 if s==0 else 1440
        text(c,a[3*s],540,ty-(0 if s==0 else 0),100,WHITE,INK,24);text(c,a[1+3*s],540,ty+84,50,INK);c.restore()
    c.rectangle(0,840,1080,16);c.set_source_rgb(*INK)
    c.new_path();c.rectangle(0,846,1080,14);c.fill()
    if u<V:
        z=1-u/V;c.arc(540,853,82,0,7);fo(c,WHITE,12);c.move_to(540,853);c.arc(540,853,66,-pi/2,-pi/2+2*pi*z);c.close_path();c.set_source_rgb(*(RED if z<.35 else BLUE));c.fill();text(c,str(min(3,int(z*3)+1)),540,853,76,WHITE,INK,14)
        text(c,'WOULD YOU RATHER...',540,118,72,INK,None,0,1.08-.08*cl(u*6))
    else:
        o=u-V;text(c,'THE BUNCH PICKS',540,118,72)
        cnt=[0,0]
        for i,(q,h) in enumerate(BUNCH):
            v=a[6][i];p=ease((o-.12*i)/.4);side=-1 if cnt[v]%2==0 else 1;row=cnt[v]//2;cnt[v]+=1
            tx=540+side*365;tyy=(600 if v==0 else 1250)+((130 if v==0 else -190) if row else (-60 if v==0 else 0));x=540*(1-p)+tx*p;y=853*(1-p)+tyy*p-math.sin(p*pi)*160
            if o>.12*i:face(c,x,y-(abs(math.sin(o*8+i))*16 if p>=1 else 0),88*back((o-.12*i)/.2)+.1,q,(-side*.6,-.2),'win',h)
s=Snd(TOT);s.beat(0,END,128,2)
for k in range(3):
    b=k*L;s.sweep(b,300,800,.2,.25)
    for q in range(3):s.note(b+q*V/3,79,.25,.15)
    s.note(b+V,88,.4)
    for i in range(4):s.sweep(b+V+.12*i,350+90*i,800+130*i,.22,.25)
for i,m in enumerate((74,78,81,86)):s.note(END+i*.1,m,.45,.9)
if __name__=='__main__':run(frame,TOT,s)
