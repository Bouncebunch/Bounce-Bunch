import json,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from voice import say
L=["In this town, every time you tell a lie, you shrink.","Dad said he loved his Christmas socks.","Grandad said he was just resting his eyes.","Our estate agent lives in a teapot.","But me? I have never told a lie. So I'm the tallest person in town!","Then Mum asked: who ate the last mince pie?","And I said...","The dog did it.","Oh no.","The dog heard me."]
PITCH={8:1.5,9:1.35}  # line number: higher pitch, for a shrunk or tiny voice
out=[say(s,f'l{i}.wav',pitch=PITCH.get(i,1.0)) for i,s in enumerate(L)]
print(out);json.dump({'lines':L,'dur':out},open('lines.json','w'))
