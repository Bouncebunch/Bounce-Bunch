import json,sys,base64,subprocess,time,threading,http.server,functools
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=sv.serve_forever,daemon=True).start()
J=json.load(open('lines.json'));D=J['dur'];st=[float(a) for a in sys.argv[2:]] if sys.argv[1]=="s" else None
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':1080,'height':1920})
    g.on('console',lambda m:print('LOG',m.text) if m.type=='error' else None);g.on('pageerror',lambda e:print('ERR',e));g.add_init_script(f'window.DUR={json.dumps(D)};window.LINES={json.dumps(J["lines"])}')
    g.goto(f'http://127.0.0.1:{sv.server_port}/town.html');g.wait_for_function('window.ready');g.evaluate('window.ready')
    if st:
        for i,t in enumerate(st):
            a=time.time();x=g.evaluate(f'(renderAt({t}),jpg())');open(f's{i}.jpg','wb').write(base64.b64decode(x));print(t,round(time.time()-a,2),flush=True)
        json.dump(g.evaluate('({ST,CUTS,SH,TOT})'),open('time.json','w'))
    else:
        a,e=int(sys.argv[2]),int(sys.argv[3]);o=sys.argv[4]
        f=subprocess.Popen(f'ffmpeg -y -loglevel error -f image2pipe -c:v mjpeg -framerate 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 18 -preset veryfast -color_primaries bt709 -color_trc bt709 -colorspace bt709 {o}.part.mp4'.split(),stdin=subprocess.PIPE)
        for n in range(a,e):f.stdin.write(base64.b64decode(g.evaluate(f'(renderAt({n/30}),jpg())')))
        f.stdin.close();assert f.wait()==0
        import os;os.replace(o+'.part.mp4',o+'.mp4')
