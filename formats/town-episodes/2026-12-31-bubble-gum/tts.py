import json,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from voice import say
L=["In this town, every time you blow a bubble, you float away.","Dad blew one bubble and floated over the supermarket.","Grandad blew three and drifted off to the seaside.","Our estate agent blew five, and now he is stuck in the clouds.","But me? I never blow bubbles. So I'm the only one still on the ground!","Then Mum said: have some bubble gum, Pip!","And I said...","The dog ate the whole packet.","Oh no.","The dog is floating too."]
PITCH={}
out=[say(s,f'l{i}.wav',pitch=PITCH.get(i,1.0)) for i,s in enumerate(L)]
print(out);json.dump({'lines':L,'dur':out},open('lines.json','w'))
