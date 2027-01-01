import json,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from voice import say
L=["In this town, every time you whistle, the streetlights switch on.","Dad whistled once, and the lamp by the shop lit up.","Grandad whistled a tune, and the whole street glowed.","Our estate agent whistled so loud, he lit up like a Christmas tree.","But me? I never whistle. So I'm the only one in the dark!","Then Mum said: go on, Pip, have a go!","So I puckered up... and I whistled!","Every streetlight in town came on...","And every single one turned to look at me.","Who in your town can whistle? Comment below!"]
PITCH={}
out=[say(s,f'l{i}.wav',pitch=PITCH.get(i,1.0)) for i,s in enumerate(L)]
print(out);json.dump({'lines':L,'dur':out},open('lines.json','w'))
