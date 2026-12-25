# Find-it quiz: "Find the grumpy sprout", three rounds. python3 formats/find_grumpy.py [times]
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
RD=[(3,4,(1,2),'sad'),(5,6,(3,1),'sad'),(7,9,(1,6),'sad')]  # columns, rows, answer, mood
LEN,SHOW=[4.4,5.2,6.0],1.5;ST=[0,4.4,9.6];END=15.6;TOT=18.0
BGS=[hx('#FFE08A'),hx('#FFB9C6'),hx('#B9CCFF')];SP=hx('#3DAA50')
def frame(c,t):
    if t>=END-1e-6:
        o=t-END;rays(c,hx('#BDE8B4'),t);text(c,'HOW MANY',540,230,120,WHITE,INK,26,.5+.5*back(o/.25));text(c,'DID YOU GET?',540,360,120,WHITE,INK,26,.5+.5*back((o-.1)/.25))
        face(c,540,900+math.sin(o*7)*14,255*back(o/.35)+.1,SP,(0,-.2),'sad','leaf')
        if o>.5:text(c,'0, 1, 2 OR 3?',540,1330,100,INK,None,0,.6+.4*back((o-.5)/.2))
        if o>.5:text(c,'BE HONEST',540,1440,58)
        return
    k=max(i for i in range(3) if ST[i]<=t+1e-6);u=t-ST[k];n,m,ans,mood=RD[k];rays(c,BGS[k],t);rev=u>LEN[k]-SHOW
    text(c,'FIND THE',540,150,70);text(c,'GRUMPY SPROUT',540,255,118,WHITE,INK,26,1.1-.1*cl(u*6))
    x0,x1,y0,y1=70,1010,400,1400;cw=(x1-x0)/n;ch=(y1-y0)/m;r=min(cw,ch)*.36
    for j in range(m):
        for i in range(n):
            x=x0+cw*(i+.5);y=y0+ch*(j+.5)+r*.12;d=(i,j)==ans;pop=1 if k==0 and u<.03 else back((u*1.0-(i+j)*.012)/.22)
            wob=math.sin(t*5+i*1.7+j*2.3);R=r*max(.01,pop)
            if rev and not d:c.push_group()
            face(c,x,y+wob*r*.05,R*(1+(.28*back((u-LEN[k]+SHOW)/.25) if rev and d else 0)),SP,(math.sin(i*2.1+j+t*.8)*.8,math.cos(i+j*1.7)*.4),mood if d else 'smile','leaf')
            if rev and not d:c.pop_group_to_source();c.paint_with_alpha(1-.72*cl((u-LEN[k]+SHOW)/.2))
    if rev:
        x=x0+cw*(ans[0]+.5);y=y0+ch*(ans[1]+.5);q=back((u-LEN[k]+SHOW)/.25);c.new_path();c.arc(x,y,r*1.75*max(.01,q),0,7);c.set_source_rgb(*INK);c.set_line_width(26);c.stroke_preserve();c.set_source_rgb(*RED);c.set_line_width(14);c.stroke()
        text(c,['EASY ONE!','NOT BAD!','DID YOU SEE IT?'][k],540,1480,84,WHITE,INK,22,.6+.4*q)
    else:
        z=1-u/(LEN[k]-SHOW);rr(c,120,1455,840,50,25);fo(c,WHITE,9)
        if z>.06:rr(c,126,1461,828*z,38,19);c.set_source_rgb(*(RED if z<.35 else GREEN));c.fill()
    text(c,f'ROUND {k+1} OF 3',540,335,44)
s=Snd(TOT);s.beat(0,END,136)
for k in range(3):
    e=ST[k]+LEN[k]-SHOW
    for q in range(3):s.note(e-1.5+q*.5,84,.28,.15)
    s.sweep(ST[k],400,900,.2,.25);s.note(e,76,.45);s.note(e+.1,81,.45);s.note(e+.2,88,.45)
for i,m in enumerate((72,76,79,84)):s.note(END+i*.1,m,.45,.9)
if __name__=='__main__':run(frame,TOT,s)
