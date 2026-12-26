from scenes import *
import subprocess,os
from multiprocessing import Pool
N=round(B[-1]*30);M=10;cuts=[round(N*i/M) for i in range(M+1)]
def job(i):
    fn=f'part{i}.mp4'
    if os.path.exists(fn):return
    p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr0 -s 2160x3840 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset veryfast -crf 19 -threads 2 -colorspace bt709 -color_primaries bt709 -color_trc bt709 tmp{i}.mp4',shell=True,stdin=subprocess.PIPE)
    s=C.ImageSurface(C.FORMAT_ARGB32,W*S,H*S)
    for f in range(cuts[i],cuts[i+1]):frame(f/30,s);p.stdin.write(s.get_data())
    p.stdin.close()
    if p.wait()==0:os.rename(f'tmp{i}.mp4',fn)
if __name__=='__main__':
    with Pool(2) as p:p.map(job,range(M),chunksize=1)
    open('l.txt','w').write(''.join(f"file 'part{i}.mp4'\n" for i in range(M)))
    subprocess.run('ffmpeg -y -v error -f concat -i l.txt -i mix.m4a -map 0:v -map 1:a -c copy -movflags +faststart out.mp4',shell=True,check=True)
