"""Does a speech recogniser still understand every word over the music? listen.py <wav> <from s> <to s>"""
import sys,json,re,difflib,numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
f,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);r,w=wavfile.read(f,mmap=True);x=w[int(a*r):int(b*r)].astype(np.float32).mean(1)/32768;x=resample_poly(x,1,3)
m=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=3);seg,_=m.transcribe(x,beam_size=3,vad_filter=False,condition_on_previous_text=False);N=lambda s:re.sub(r"[^a-z0-9 ]","",s.lower().replace('-',' ').replace('’','').replace("'",'')).split()
got=N(' '.join(s.text for s in seg));T=json.load(open('stage/timeline.json',encoding='utf-8'));want=N(' '.join(y[0] for l in T['lines'] if l['a']>=a-.01 and l['b']<=b+.3 for y in l['words']))
sm=difflib.SequenceMatcher(None,want,got,autojunk=False);ok=sum(q.size for q in sm.get_matching_blocks());bad=[(' '.join(want[i1:i2]),' '.join(got[j1:j2])) for t,i1,i2,j1,j2 in sm.get_opcodes() if t!='equal'];num=re.compile(r'\d|hundred|thousand|million|billion|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|teen|eleven|twelve|ten')
print(f'{a:.0f}-{b:.0f}s: {ok} of {len(want)} words the same;','other than figures:',[p for p in bad if not(num.search(p[0]) or num.search(p[1]))])
