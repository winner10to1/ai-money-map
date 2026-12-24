"""Puts voice, music and effects together at the right levels. Usage: balance.py <out dir>"""
import sys,json,numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter
from scipy.ndimage import minimum_filter1d,uniform_filter1d
from kw import kwp,lufs,gated,L as LK,H
O=sys.argv[1];rd=lambda n:wavfile.read(f'{O}/{n}.wav')[1].T.astype(np.float32);R=48000;db=lambda g:np.float32(10**(np.asarray(g)/20))
v=rd('s_voice');n=v.shape[1];nb=n//H;e=rd('s_env')[:nb*H:H];T=json.load(open('stage/timeline.json',encoding='utf-8'));talk=np.zeros(nb,bool)
for l in T['lines']: talk[int(l['a']*100):int(l['b']*100)]=True
up=lambda a:np.interp(np.arange(n,dtype=np.float32),np.arange(len(a),dtype=np.float32)*H,a).astype(np.float32)
def hold(y,lim,rel):
    "the gain that keeps y below lim: down 4 ms early, back up slowly (rel, in ms)"
    B=48;k=n//B;pk=np.maximum(np.abs(y[0]),np.abs(y[1]))[:k*B].reshape(k,B).max(1);need=minimum_filter1d(np.minimum(1,lim/np.maximum(pk,1e-9)),7,origin=-1);r=1-np.exp(-1/rel);c=1.0;gb=np.empty(k)
    for j,q in enumerate(need.tolist()): c=min(q,c+(1-c)*r);gb[j]=c
    return np.interp(np.arange(n,dtype=np.float32),np.arange(k)*B,gb).astype(np.float32)
sp=e>.012;v*=db(-16.5-lufs(kwp(v),sp))
for lim in(.62,.6):   # the voice on its own first: its sharp peaks go, its loudness stays
    s=hold(v,lim,45);v*=s;print('voice peaks held',round(float((s<.97).mean()*100),1),'% of the time, at most',round(float(20*np.log10(s.min())),1),'dB');v*=db(-16.5-lufs(kwp(v),sp))
pv=kwp(v)
# the band steps back while somebody talks: down before the first word, up slowly after the last
d=np.convolve(talk,np.ones(56),'same')>0;duck=lfilter([.10],[1,-.90],d.astype(float))
# even out the band from scene to scene, so that nothing jumps out
m=rd('s_music');pm=kwp(m);lv=LK(uniform_filter1d(pm,600));fix=uniform_filter1d(np.clip(-27-lv,-7,5)*.6,200);gm=fix-7.5*duck+1.5;m*=up(db(gm));pm*=10**(gm/10)
x=rd('s_fx');px=kwp(x);gx=3-3*duck;x*=up(db(gx));px*=10**(gx/10)
print('ear loudness, LUFS: voice',round(lufs(pv,sp),1),'| band under it',round(lufs(pm,sp),1),'| effects under it',round(lufs(px,sp),1),'| band in the gaps',round(lufs(pm,duck<.15),1),'| effects in the gaps',round(lufs(px,duck<.15),1))
nv=m*db(4)+x;m+=x;del x;m+=v;del v
def limit(y,want,lim=.82):
    "to the wanted loudness, with a limiter that looks 4 ms ahead"
    y*=db(want-gated(kwp(y)))
    for i in range(4):
        s=hold(y,lim,90);z=y*s;I=gated(kwp(z))
        if abs(I-want)<.08 or i==3: print('loudness',round(I,2),'peak',round(float(np.abs(z).max()),3),'limiter busy',round(float((s<.97).mean()*100),2),'% of the time, at most',round(float(20*np.log10(s.min())),1),'dB');return z
        y*=db(want-I)
wavfile.write(f'{O}/final.wav',R,(limit(m,-14)*32767).round().astype(np.int16).T);del m
wavfile.write(f'{O}/final_novoice.wav',R,(limit(nv,-20)*32767).round().astype(np.int16).T);np.save(f'{O}/duck.npy',duck)
