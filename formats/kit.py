# Shared drawing and sound for non-race formats. A format script defines frame(c,t), TOT and sounds, then calls run().
import cairocffi as C, numpy as np, math, subprocess, sys, wave, os
W,H,FPS,SR=1080,1920,30,44100
INK=(.1,.07,.2);WHITE=(1,1,1);pi=math.pi
hx=lambda q:tuple(int(q[i:i+2],16)/255 for i in(1,3,5))
cl=lambda u:max(0,min(1,u));ease=lambda u:cl(u)**2*(3-2*cl(u))
def back(u):u=cl(u);return 1+2.7*(u-1)**3+1.7*(u-1)**2
mix=lambda a,b,u:tuple(x*(1-u)+y*u for x,y in zip(a,b))
RED,BLUE,GREEN,YELLOW=hx('#F23B33'),hx('#296BFF'),hx('#2FA84F'),hx('#FFCC0D')
def rr(c,x,y,w,h,r):
    c.new_sub_path()
    for a,b,g in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):c.arc(a,b,r,math.radians(g),math.radians(g+90))
    c.close_path()
def fo(c,q,w=9):
    c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(*q);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(w);c.stroke()
def text(c,s,x,y,sz,fill=INK,stroke=None,sw=0,scale=1,mx=900):
    c.save();c.translate(x,y);c.scale(max(.01,scale),max(.01,scale));c.select_font_face('Archivo Black');c.set_font_size(sz);e=c.text_extents(s)
    if e[2]>mx:sz*=mx/e[2];c.set_font_size(sz);e=c.text_extents(s)
    c.move_to(-e[2]/2-e[0],sz*.36);c.text_path(s)
    if stroke:c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgb(*stroke);c.set_line_width(sw);c.stroke_preserve()
    c.set_source_rgb(*fill);c.fill();c.restore()
def rays(c,q,t,cx=540,cy=900):
    c.set_source_rgb(*q);c.paint();c.set_source_rgba(1,1,1,.16)
    for k in range(12):
        a=k*pi/6+t*.12;c.move_to(cx,cy);c.line_to(cx+1900*math.cos(a),cy+1900*math.sin(a));c.line_to(cx+1900*math.cos(a+.26),cy+1900*math.sin(a+.26));c.close_path()
    c.fill()
def face(c,x,y,r,q,look=(0,0),mood='smile',hat=None,blink=False,sq=0):
    c.save();c.translate(x,y);c.scale(1+sq*.6,1-sq);c.new_path();c.arc(0,0,r,0,7);c.set_source_rgb(*q);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(r*.15);c.stroke()
    for s in(-1,1):
        ex=s*r*.34+look[0]*r*.12;ey=-r*.18+look[1]*r*.1
        c.save();c.translate(ex,ey);c.scale(1,.12 if blink else 1.2);c.new_path();c.arc(0,0,r*.27,0,7);c.restore();c.set_source_rgb(*(INK if blink else WHITE));c.fill()
        if not blink:c.arc(ex+look[0]*r*.12,ey+look[1]*r*.14,r*.14,0,7);c.set_source_rgb(*INK);c.fill()
    c.set_source_rgb(*INK);c.set_line_width(r*.11);c.set_line_cap(C.LINE_CAP_ROUND);mx,my=look[0]*r*.1,r*.36+look[1]*r*.08;c.new_path()
    if mood=='o':c.arc(mx,my,r*.13,0,7);c.fill()
    elif mood=='sad':c.arc(mx,my+r*.22,r*.22,pi*1.15,pi*1.85);c.stroke()
    elif mood=='win':c.arc(mx,my-r*.05,r*.33,0,pi);c.close_path();c.fill()
    else:c.arc(mx,my-r*.14,r*.22,.15*pi,.85*pi);c.stroke()
    w=r*.11
    if hat=='leaf':
        for g in(-1,1):c.move_to(0,-r*.88);c.curve_to(g*r*.2,-r*1.5,g*r*.8,-r*1.5,g*r*.85,-r*1.3);c.curve_to(g*r*.7,-r*.95,g*r*.3,-r*.85,0,-r*.88);fo(c,(.35,.8,.35),w)
    elif hat=='santa':
        c.move_to(-r*.72,-r*.7);c.curve_to(-r*.5,-r*1.7,r*.5,-r*1.9,r*1.05,-r);c.line_to(r*.72,-r*.7);c.close_path();fo(c,(.88,.12,.16),w);c.arc(r*1.08,-r*.95,r*.2,0,7);fo(c,WHITE,w);c.rectangle(-r*.82,-r*.86,r*1.64,r*.27);fo(c,WHITE,w)
    elif hat=='party':
        c.move_to(-r*.5,-r*.78);c.line_to(0,-r*1.75);c.line_to(r*.5,-r*.78);c.close_path();fo(c,(1,.45,.75),w);c.arc(0,-r*1.75,r*.16,0,7);fo(c,(1,.9,.3),w)
    elif hat=='crown':
        c.move_to(-r*.68,-r*.68)
        for px,py in((-.8,-1.4),(-.36,-1.05),(0,-1.55),(.36,-1.05),(.8,-1.4),(.68,-.68)):c.line_to(px*r,py*r)
        c.close_path();fo(c,(1,.84,.2),w)
    c.restore()
class Snd:
    def __init__(s,tot):s.n=int(tot*SR);s.o=np.zeros(s.n+SR*3);s.rng=np.random.default_rng(3)
    def add(s,v,x,g=1):
        i=int(v*SR)
        if 0<=i<s.n:s.o[i:i+len(x)]+=x[:len(s.o)-i]*g
    def note(s,v,m,g=.3,d=.5):
        t=np.arange(int(d*SR))/SR;f=440*2**((m-69)/12);s.add(v,(np.sin(2*pi*f*t)*np.exp(-t*8)+.3*np.sin(8*pi*f*t)*np.exp(-t*26))*np.minimum(1,t*900),g)
    def sweep(s,v,a,b,d,g=.3):
        t=np.arange(int(d*SR))/SR;f=a*(b/a)**(t/d);s.add(v,np.sin(2*pi*np.cumsum(f)/SR)*np.sin(pi*t/d),g)
    def kick(s,v,g=.45):
        t=np.arange(int(.25*SR))/SR;s.add(v,np.sin(2*pi*(48*t+3*(1-np.exp(-t*30))))*np.exp(-t*14),g)
    def hat(s,v,g=.05):s.add(v,np.diff(s.rng.normal(size=2500),prepend=0)*np.exp(-np.arange(2500)/350),g)
    def beat(s,a,b,bpm=132,tr=0):
        q=60/bpm;k=0;CH=[[48,52,55],[57,60,64],[53,57,60],[55,59,62]]
        while a+k*q<b-.05:
            v=a+k*q;ch=CH[(k//4)%4];s.kick(v,.4);s.hat(v+q/2)
            for j,h in enumerate((0,.5)):s.note(v+h*q,ch[(k+j*2)%3]+12+tr,.13,.3)
            t=np.arange(int(.2*SR))/SR;s.add(v,np.tanh(2*np.sin(2*pi*440*2**((ch[0]-12+tr-69)/12)*t))*np.exp(-t*7)*np.minimum(1,(.2-t)*200),.16);k+=1
    def save(s):
        x=np.tanh(s.o[:s.n]*1.3)*.85;x[-2000:]*=np.linspace(1,0,2000);w=wave.open('a.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes())
def run(frame,tot,snd):
    sf=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(sf);st=[float(a) for a in sys.argv[1:]]
    if st:
        for i,t in enumerate(st):c.identity_matrix();frame(c,t);sf.flush();sf.write_to_png(f'still{i}.png')
        return
    snd.save();p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -i a.wav -map 0:v -map 1:a -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart part.mp4'.split(),stdin=subprocess.PIPE)
    for f in range(round(tot*FPS)):frame(c,f/FPS);sf.flush();p.stdin.write(sf.get_data())
    p.stdin.close()
    if p.wait():sys.exit(1)
    os.replace('part.mp4','out.mp4')
