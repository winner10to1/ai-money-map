"""Writes the captions, the chapters and the YouTube text from the timed script. Usage: pack.py <stage dir> <out dir>"""
import sys,json,re
D,O=sys.argv[1:3];T=json.load(open(D+'/timeline.json',encoding='utf-8'));LN=T['lines']
clean=lambda s:re.sub('[^a-z0-9]','',s.lower())
# ---- captions: the written text (figures as figures), split at commas and full stops, timed by the spoken words around it ----
def chunks(t,mx=78):
    parts=re.findall(r'[^.?!,]+(?:[.,](?=\d)[^.?!,]*)*[.?!,]*[”"’]*\s*',t);o=[]
    for p in parts:
        if o and len(o[-1])+len(p.strip())+1<=mx and not re.search(r'[.?!][”"’]*$',o[-1]): o[-1]+=' '+p.strip()
        elif o and len(o[-1])+len(p.strip())+1<=46 and len(p.strip())<=24: o[-1]+=' '+p.strip()
        else: o.append(p.strip())
    q=[]
    for p in o:
        while len(p)>mx: i=p.rfind(' ',0,mx//2+14);q.append(p[:i]);p=p[i+1:]
        q.append(p)
    return q
def two(t,w=42):
    if len(t)<=w: return t
    b=min((abs(len(t[:m.start()])-len(t[m.end():])),m.start()) for m in re.finditer(' ',t))[1];return t[:b]+'\n'+t[b+1:]
stamp=lambda s:f'{int(s//3600):02d}:{int(s//60%60):02d}:{int(s%60):02d},{int(round(s%1*1000))%1000:03d}'
cues=[]
for l in LN:
    c=chunks(l['cc']);W=l['words'];n=sum(len(x) for x in c);pos=0;t0=l['a']
    for i,x in enumerate(c):
        pos+=len(x);end=l['b'] if i==len(c)-1 else None
        if end is None:   # the start of the spoken word that begins the next piece
            nxt=clean(c[i+1].split()[0]);guess=l['a']+(l['b']-l['a'])*pos/n;cand=[w for w in W if clean(w[0])[:4]==nxt[:4] and w[1]>t0+.3];end=min(cand,key=lambda w:abs(w[1]-guess))[1]-.04 if cand and min(abs(w[1]-guess) for w in cand)<2.2 else min(W,key=lambda w:abs(w[1]-guess))[1]
        cues.append([t0,end,x]);t0=end
for i,c in enumerate(cues):   # stay a moment longer when there is room
    nx=cues[i+1][0] if i+1<len(cues) else T['dur'];c[1]=min(nx-.02 if nx-c[1]<.6 else c[1]+.5,nx-.02)
bad=[c for c in cues if c[1]-c[0]<.45 or len(c[2])>84 or len(c[2])/(c[1]-c[0])>24]
open(O+'/captions (English).srt','w',encoding='utf-8',newline='\n').write('\n'.join(f'{i+1}\n{stamp(a)} --> {stamp(b)}\n{two(x)}\n' for i,(a,b,x) in enumerate(cues)))
print(len(cues),'captions; to look at:',[(round(a,1),round(b-a,2),x) for a,b,x in bad])
mm=lambda s:f'{int(s//60)}:{int(s%60):02d}'
names={'open':'ChatGPT is free','board':'The board','rich':'Suspect 1: the billionaires','past':'How it began: a $7,500 cheque','tech':'Suspect 2: big tech','claude':'A conflict of interest','debt':'Suspect 3: the lenders','gov':'Suspect 4: governments','vote':'Who decides?','why':'The motive','you':'The last string','end':'The case stays open'}
ch=[(0 if i==0 else s['a']-.6,names[s['id']]) for i,s in enumerate(T['scenes'])];chap='\n'.join(f'{mm(max(0,a))} {n}' for a,n in ch)
sec={'open':'o','board':'b','rich':'r','past':'p','tech':'t','claude':'c','debt':'d','gov':'g','vote':'v','why':'w','you':'y','end':'e'};src=[];seen=set()
for s in T['scenes']:
    u=[x for l in LN if l['id'][0]==sec[s['id']] for x in (l.get('src') or []) if not (x in seen or seen.add(x)) and 'ai-money-map' not in x]
    if u: src.append(names[s['id']]+'\n'+'\n'.join(u))
desc=f"""ChatGPT is free for most people. From July to September, the company behind it reportedly lost about $13.5 billion. So who is paying for your answers?

I followed the money behind AI: more than 600 people, companies and funds, and more than 1,000 links between them. The last string led somewhere I didn't expect.

THE WHOLE BOARD, EVERY SOURCE: https://the-ai-money-map.pages.dev
The board and its data: https://winner10to1.github.io/ai-money-map/
Found a mistake? Tell me in the comments, or here: https://github.com/winner10to1/ai-money-map/issues

CHAPTERS
{chap}

HOW THIS WAS MADE
The research and the script are by Claude, an AI made by Anthropic. Anthropic is one of the companies in this video, so that is a conflict of interest: check that part twice. The voice is made by a computer. The detective is a drawing. The pictures, the music and the sounds are made with code, without AI video.

Not financial advice. Figures are as of December 2026.

MAIN SOURCES
"""+'\n\n'.join(src)+'\n'
L5=len(desc.encode('utf-8'))
json.dump({'chapters':ch,'cues':cues},open(O+'/../out/pack.json','w',encoding='utf-8'),ensure_ascii=False)
open(O+'/description.txt','w',encoding='utf-8',newline='\n').write(desc);print('description',len(desc),'characters',L5,'bytes (limit 5,000)');print(chap)
