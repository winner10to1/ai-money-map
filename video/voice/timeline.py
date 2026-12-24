"""Turns the spoken lines into a timeline: when every line, word and mouth shape happens. Usage: timeline.py <script.json> <lines dir> <rhubarb.exe> <out dir>"""
import sys,json,os,re,subprocess,difflib,numpy as np
from concurrent.futures import ThreadPoolExecutor
from scipy.io import wavfile
from scipy.signal import resample_poly
sys.stdout.reconfigure(encoding='utf-8')
F,D,RH,OUT=sys.argv[1:5];L=json.load(open(F,encoding='utf-8'));H=dict(x.split() for i in range(3) for x in open(f'{D}/part{i}.txt',encoding='utf-8') if x.strip())
def wav(h):
    r,a=wavfile.read(f'{D}/{h}.wav');return r,a.astype(np.float32)
# mouth shapes
def lips(l):
    h=H[l['id']];o=f'{D}/{h}.lips.json'
    if not os.path.exists(o):
        r,a=wav(h);t=f'{D}/{h}.16.wav';wavfile.write(t,r,(np.clip(a,-1,1)*32000).astype(np.int16));d=f'{D}/{h}.txt';open(d,'w',encoding='utf-8').write(re.sub(r'[’“”]',"'",l['say']))
        p=subprocess.run([RH,'-f','json','-q','--threads','2','-d',d,'-o',o,t],capture_output=True,text=True)
        if p.returncode: print('lips failed',l['id'],p.stderr[-200:])
    return [(c['start'],c['value']) for c in json.load(open(o))['mouthCues']]
with ThreadPoolExecutor(6) as ex: LIPS=list(ex.map(lips,L))
# word times
todo=[l for l in L if not os.path.exists(f"{D}/{H[l['id']]}.words.json")]
if todo:
    from faster_whisper import WhisperModel
    m=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=8)
    for l in todo:
        r,a=wav(H[l['id']]);s,_=m.transcribe(resample_poly(a,2,3).astype(np.float32),language='en',beam_size=3,word_timestamps=True);json.dump([(w.word.strip(),round(w.start,3),round(w.end,3)) for x in s for w in x.words],open(f"{D}/{H[l['id']]}.words.json",'w'))
n=lambda s:re.sub(r'[^a-z0-9]','',s.lower().replace('’',"'"))
bad=[];lines=[];mouth=[];t=.7;parts=[];last=None
for l,lp in zip(L,LIPS):
    r,a=wav(H[l['id']]);dur=len(a)/r;W=json.load(open(f"{D}/{H[l['id']]}.words.json"));exp=l['say'].split();A=[n(x) for x in exp];B=[n(x[0]) for x in W]
    if last and last!=l['scene']: t+=.45
    last=l['scene'];S=[None]*len(A)
    for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        if tag=='equal':
            for k in range(i2-i1): S[i1+k]=(W[j1+k][1],W[j1+k][2])
        elif tag=='replace' and i2-i1 and j2-j1:
            a0,b0=W[j1][1],W[j2-1][2];c=np.cumsum([0]+[max(1,len(x)) for x in A[i1:i2]]);
            for k in range(i2-i1): S[i1+k]=(a0+(b0-a0)*c[k]/c[-1],a0+(b0-a0)*c[k+1]/c[-1])
    for i,x in enumerate(S):
        if x is None:
            p=next((S[k][1] for k in range(i-1,-1,-1) if S[k]),0);q=next((S[k][0] for k in range(i+1,len(S)) if S[k]),dur);S[i]=(p,max(p+.05,min(q,p+.3)))
    q=difflib.SequenceMatcher(None,''.join(A),''.join(B)).ratio()
    if q<.93: bad.append((l['id'],round(q,2),' '.join(x[0] for x in W)))
    lines.append(dict(id=l['id'],scene=l['scene'],title=l['title'],a=round(t,3),b=round(t+dur,3),cc=l['cc'],src=l['src'],words=[[w,round(t+s,3),round(t+e,3)] for w,(s,e) in zip(exp,S)]))
    mouth+=[[round(t+x,3),v] for x,v in lp]+[[round(t+dur-.03,3),'X']];parts.append((t,r,a));t+=dur+l['pause']
total=round(t+9.5,2)
SC=[]
for l in lines:
    if not SC or SC[-1]['id']!=l['scene']: SC.append(dict(id=l['scene'],title=l['title'],a=l['a']))
os.makedirs(OUT,exist_ok=True);TL=dict(fps=24,dur=total,lines=lines,mouth=mouth,scenes=SC);open(OUT+'/timeline.js','w',encoding='utf-8').write('const TL='+json.dumps(TL,ensure_ascii=False)+';\n');json.dump(TL,open(OUT+'/timeline.json','w',encoding='utf-8'),ensure_ascii=False)
R=24000;v=np.zeros(int(total*R),np.float32)
for t0,r,a in parts: i=int(t0*R);v[i:i+len(a)]+=a
wavfile.write(OUT+'/voice.wav',R,v);print('length',round(total/60,2),'min;',len(lines),'lines;',len(mouth),'mouth shapes');[print('check',*b) for b in bad];print([(s['title'],round(s['a'])) for s in SC])
