"""Cuts the sound of each Short out of the finished mix, with tiny fades at the joins. Usage: shortcut.py <out dir>"""
import sys,json,numpy as np
from scipy.io import wavfile
O=sys.argv[1];r,w=wavfile.read(O+'/final.wav',mmap=True);S=json.load(open(O+'/segs.json'))
for k,v in S.items():
    o=[]
    for i,(a,b) in enumerate(v['s']):
        x=w[int(a*r):int(b*r)].astype(np.float32);f=int(.03*r);e=int((.45 if i==len(v['s'])-1 else .03)*r);x[:f]*=np.linspace(0,1,f)[:,None];x[-e:]*=np.linspace(1,0,e)[:,None];o.append(x)
    x=np.concatenate(o);wavfile.write(f'{O}/short-{k}.wav',r,x.round().astype(np.int16));print(k,round(len(x)/r,2),'s, loudest',int(np.abs(x).max()))
