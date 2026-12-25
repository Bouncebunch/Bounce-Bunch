import onnxruntime as ort,espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path());EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
from phonemizer import phonemize
import numpy as np,json,wave,subprocess
d='voice/kokoro-int8-en-v0_19/'
S=ort.InferenceSession(d+'model.int8.onnx');V=np.fromfile(d+'voices.bin',dtype=np.float32).reshape(11,-1,256)
T={}
for l in open(d+'tokens.txt',encoding='utf8'):
    l=l.rstrip('\n');k=l.rfind(' ');T[l[:k]]=int(l[k+1:])
SR=24000
def say(s,sid,speed):
    p=phonemize(s,language='en-gb',backend='espeak',preserve_punctuation=True,with_stress=True,strip=True);ids=[T[c] for c in p if c in T];print(p,len(ids))
    n=[i.name for i in S.get_inputs()]
    return S.run(None,{n[0]:np.array([[0,*ids,0]],dtype=np.int64),n[1]:V[sid][len(ids)][None],n[2]:np.array([speed],dtype=np.float32)})[0].reshape(-1)
L=["In this town, every time you tell a lie, you shrink.","Dad said he loved his Christmas socks.","Grandad said he was just resting his eyes.","Our estate agent lives in a teapot.","But me? I have never told a lie. So I'm the tallest person in town!","Then Mum asked: who ate the last mince pie?","And I said...","The dog did it.","Oh no.","The dog heard me."]
out=[]
for i,s in enumerate(L):
    x=say(s,9,1.12);n=np.abs(x)>.012;k=np.where(n)[0];x=x[max(0,k[0]-400):k[-1]+1800]
    w=wave.open(f'raw{i}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32000).clip(-32767,32767).astype('<i2').tobytes());w.close()
    p=1.6 if i==8 else 1.4 if i==9 else 1.13
    subprocess.run(f'ffmpeg -y -loglevel error -i raw{i}.wav -af asetrate={SR}*{p},atempo={1/p*(1.0 if i<8 else 1.05)},aresample=44100 l{i}.wav',shell=True,check=True)
    w=wave.open(f'l{i}.wav');out.append(round(w.getnframes()/44100,3))
print(out);json.dump({'lines':L,'dur':out},open('lines.json','w'))
