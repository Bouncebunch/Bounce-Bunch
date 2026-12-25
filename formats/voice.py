# Narrator voice: Kokoro v1.0, full-precision model (Apache 2.0). Downloads the model on first use (about 340 MB, GitHub).
import os,subprocess,wave,numpy as np
D=os.path.expanduser('~/.cache/kokoro-v1');URL='https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
VOICE,SPEED='am_michael',1.08
_k=None
def say(text,path,voice=VOICE,speed=SPEED,pitch=1.0):
    """Writes text to a 44.1 kHz mono wav at path and returns its length in seconds."""
    global _k
    if _k is None:
        os.makedirs(D,exist_ok=True)
        for f in('kokoro-v1.0.onnx','voices-v1.0.bin'):
            if not os.path.exists(f'{D}/{f}'):
                subprocess.run(['curl','-sfL','-o',f'{D}/{f}.part',URL+f],check=True);os.replace(f'{D}/{f}.part',f'{D}/{f}')
        from kokoro_onnx import Kokoro
        _k=Kokoro(f'{D}/kokoro-v1.0.onnx',f'{D}/voices-v1.0.bin')
    x,sr=_k.create(text,voice=voice,speed=speed,lang='en-us')
    k=np.where(np.abs(x)>.01)[0];x=x[max(0,k[0]-400):k[-1]+2400];x=x/np.abs(x).max()*.9
    w=wave.open(path+'.raw.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
    af=(f'asetrate={int(sr*pitch)},atempo={1/pitch},' if pitch!=1 else '')+'aresample=44100'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',path+'.raw.wav','-af',af,path],check=True);os.remove(path+'.raw.wav')
    w=wave.open(path);return round(w.getnframes()/44100,3)
