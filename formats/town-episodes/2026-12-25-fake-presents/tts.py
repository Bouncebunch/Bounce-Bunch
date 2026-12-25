import json,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
from voice import say
L=['In this town, every present you pretend to like follows you home.', 'Dad said he loved his new socks.', 'Now they hop after him everywhere.', 'Mum said she loved her candle.', 'Now forty candles are queuing to get in.', 'But me? I always tell the truth.', 'Then Grandma gave me a jumper.', 'She looked so happy.', 'So I said, I love it.', "And that's when something knocked."]
PITCH={}  # line number: higher pitch, for a shrunk or tiny voice
out=[say(s,f'l{i}.wav',pitch=PITCH.get(i,1.0)) for i,s in enumerate(L)]
print(out);json.dump({'lines':L,'dur':out},open('lines.json','w'))
