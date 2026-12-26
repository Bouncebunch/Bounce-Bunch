import json,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from voice import say
L=["In this town, every time you eat a sprout, you grow.","Dad ate one sprout and grew a whole foot.","Grandad ate three and joined the basketball team.","Our estate agent ate five, and now he is too big for the teapot.","But me? I never eat sprouts. So I'm the smallest person in town!","Then Mum said: eat your sprouts, Pip!","And I said...","The dog ate them.","Oh no.","The dog grew too."]
PITCH={9:0.8}  # line number: deeper voice for the giant
out=[say(s,f'l{i}.wav',pitch=PITCH.get(i,1.0)) for i,s in enumerate(L)]
print(out);json.dump({'lines':L,'dur':out},open('lines.json','w'))
