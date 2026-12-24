"""The sound of the film: a small noir band, every sound effect, and the voice on top. Everything is made here from numbers. Usage: audio.py <stage dir> <out dir>"""
import sys,json,re,numpy as np
from functools import lru_cache
from scipy.io import wavfile
from scipy.signal import lfilter,butter,sosfilt,oaconvolve,resample_poly
D,O=sys.argv[1:3];R=48000;T=json.load(open(D+'/timeline.json',encoding='utf-8'));SFX,DUR=json.load(open(D+'/sfx.json'));N=int((DUR+.2)*R);rnd=np.random.default_rng(7);L={l['id']:l for l in T['lines']}
clean=lambda s:re.sub('[^a-z0-9%$]','',s.lower())
def At(i,w,o=0,n=1):
    for x in L[i]['words']:
        if clean(x[0]).startswith(clean(w)):
            n-=1
            if n==0: return x[1]+o
    raise SystemExit(f'no {w} in {i}')
tt=lambda d:np.arange(int(d*R))/R
def flt(x,lo=None,hi=None,o=2):
    if lo and hi: s=butter(o,[lo,hi],'band',fs=R,output='sos')
    elif hi: s=butter(o,hi,'low',fs=R,output='sos')
    else: s=butter(o,lo,'high',fs=R,output='sos')
    return sosfilt(s,x)
noise=lambda d:rnd.normal(0,1,int(d*R))
def env(n,a,r): e=np.ones(n);a=int(a*R);r=int(r*R);e[:a]*=np.linspace(0,1,a);e[-r:]*=np.linspace(1,0,r)**1.5;return e
nz=lambda x:x/(np.abs(x).max()+1e-9)
hz=lambda m:440*2**((m-69)/12)
def add(bus,t,x,g=1,pan=0):
    i=int(t*R)
    if i<0: x=x[-i:];i=0
    x=x[:N-i]
    if len(x)<1: return
    l,r=np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4);bus[0,i:i+len(x)]+=(x*g*l*1.2).astype(np.float32);bus[1,i:i+len(x)]+=(x*g*r*1.2).astype(np.float32)
# ---- instruments ----
def ks(f,d,bright,damp):
    k=int(R/f-.5);x=np.zeros(int(d*R));x[:k]=lfilter([1-bright],[1,-bright],rnd.uniform(-1,1,k));a=np.zeros(k+2);a[0]=1;a[k]=a[k+1]=-damp*.5;return nz(lfilter([1],a,x))
@lru_cache(None)
def bass(m,d=1.15):
    f=hz(m);t=tt(d);y=.62*flt(ks(f,d,.72,.9965),hi=1100)+.62*np.sin(2*np.pi*f*t)*np.exp(-t*2.6)+.2*np.sin(4*np.pi*f*t)*np.exp(-t*4);y+=.12*flt(noise(d),200,1400)*np.exp(-t*70);return nz(y*env(len(t),.002,.22))
@lru_cache(None)
def vibe(m,d=2.8):
    f=hz(m);t=tt(d);y=np.sin(2*np.pi*f*t)*np.exp(-t*1.5)+.22*np.sin(8*np.pi*f*t)*np.exp(-t*6)+.05*np.sin(2*np.pi*9.2*f*t)*np.exp(-t*16);return nz(y*(1+.3*np.sin(2*np.pi*5.1*t))*env(len(t),.003,.5))
@lru_cache(None)
def piano(m,d=3.2):
    f=hz(m);t=tt(d);y=0
    for k in range(1,10):
        fk=k*f*np.sqrt(1+.0004*k*k)
        if fk<9000: y=y+(np.sin(2*np.pi*fk*t)+.7*np.sin(2*np.pi*fk*1.0006*t+1))*np.exp(-t*(.75+.42*k))/k**1.35
    return nz(flt(y,hi=2600)+.02*flt(noise(d),300,1800)*np.exp(-t*60))*env(len(t),.004,.6)
@lru_cache(None)
def pad(ms,d):
    t=tt(d);y=0
    for m in ms:
        for c in(-.07,.06): 
            f=hz(m+c)
            for k in range(1,9): y=y+np.sin(2*np.pi*f*k*t+rnd.uniform(0,6))/k**1.5
    return nz(flt(y,hi=620))*env(len(t),min(1.6,d*.4),min(1.8,d*.4))
@lru_cache(None)
def snap():
    d=.16;t=tt(d);e=np.exp(-t*60)
    for o in(.009,.017): e+=.7*np.exp(-np.clip(t-o,0,1)*80)*(t>o)
    return nz(flt(noise(d),1500,3600)*e)
@lru_cache(None)
def swirl(d,v=0): t=tt(d);return nz(flt(noise(d),2200,8500))*(.35+.65*np.sin(np.pi*t/d)**2)*env(len(t),.03,.06)
@lru_cache(None)
def tap(): d=.13;t=tt(d);return nz(flt(noise(d),1200,7000)*np.exp(-t*42))
@lru_cache(None)
def ride():
    d=.7;t=tt(d);y=sum(np.sin(2*np.pi*f*t+i) for i,f in enumerate([3150,4270,5310,6120,7430,8210]));return nz(y*np.exp(-t*7)+.6*flt(noise(d),6000,12000)*np.exp(-t*28))
@lru_cache(None)
def hat(): d=.06;t=tt(d);return nz(flt(noise(d),7000,14000)*np.exp(-t*90))
M=np.zeros((2,N),np.float32);W=np.zeros((2,N),np.float32);X=np.zeros((2,N),np.float32);WX=np.zeros((2,N),np.float32)   # band, what goes to the room echo, effects
CH=[(33,(60,64,69)),(32,(60,64,68)),(31,(60,64,67)),(30,(60,64,66)),(29,(57,60,64)),(38,(57,60,65)),(28,(56,59,62)),(28,(56,62,65))];RIFF=[(0,76,1.66),(0,72,3),(1,71,1.66),(1,68,3),(2,67,1.66),(2,72,2),(2,71,2.66),(3,69,3),(5,77,1.66),(5,76,2),(5,74,3),(6,71,1.66),(6,68,2.66),(7,65,1),(7,64,3)]
def band(a,b,lay,bpm=92,g=1,start=0,tr=0):
    'Plays the band from a to b. lay: which players, and how loud'
    q=60/bpm;bar=start;t=a;sw=lambda x:x if abs(x-round(x))<.01 else x
    def P(bus,tm,x,v,pan=0,wet=.2):
        if a-.01<=tm<b-.04: h=1+rnd.normal(0,.05);add(bus,tm+rnd.normal(0,.004),x,v*g*h,pan);add(W,tm,x,v*g*h*wet,pan*.6)
    while t<b:
        r,c=CH[bar%8];n=CH[(bar+1)%8][0];r+=tr;c=tuple(x+tr for x in c)
        if 'bass' in lay:
            v=lay['bass'];f=40+tr if bar%8<4 else r+7
            for bt,m,vv in((0,r,1),(1.66,f,.6),(2,r+12 if r<34 else r,.82),(3,f,.7),(3.66,n+tr+(1 if bar%2 else -1),.62)): P(M,t+bt*q,bass(m),.5*v*vv,0,.08)
        if 'pedal' in lay:
            for bt in(0,2): P(M,t+bt*q,bass(33+tr),.42*lay['pedal'],0,.1)
        if 'walk' in lay:
            v=lay['walk'];w=[r,r+3 if bar%8 in(0,1,2,3,5) else r+4,r+7,n+tr+(1 if bar%2 else -1)]
            for i,m in enumerate(w): P(M,t+i*q,bass(m if m>27 else m+12),.46*v*(1 if i%2==0 else .85),0,.08)
            P(M,t+2.66*q,bass(r+7),.25*v,0,.08)
        if 'snap' in lay:
            for bt in(1,3): P(M,t+bt*q,snap(),.34*lay['snap'],.12,.75)
        if 'brush' in lay:
            v=lay['brush']
            for i in range(4): P(M,t+i*q,swirl(round(q*.95,3)),.05*v,-.3,.15)
            for bt in(1,3): P(M,t+bt*q,tap(),.15*v,-.2,.3)
            for bt in(2.66,3.66): P(M,t+bt*q,tap(),.06*v,-.25,.3)
        if 'ride' in lay:
            for bt,vv in((0,.8),(1,1),(1.66,.55),(2,.8),(3,1),(3.66,.55)): P(M,t+bt*q,ride(),.05*lay['ride']*vv,.35,.2)
        if 'hat' in lay:
            for i in range(8): P(M,t+(i//2+(.5 if i%2 else 0))*q,hat(),.075*lay['hat']*(1 if i%2 else .6),.3,.1)
        if 'march' in lay:
            for i in range(16):
                vv=[1,.2,.35,.2,.8,.2,.5,.45,1,.2,.35,.2,.8,.5,.6,.7][i];P(M,t+i*q/4,tap(),.12*lay['march']*vv,-.12,.4)
        if 'vibes' in lay:
            for i,m in enumerate(c): P(M,t+(0 if bar%2==0 else 1.66)*q+i*.02,vibe(m),.12*lay['vibes'],-.35+i*.3,.7)
        if 'keys' in lay:
            for i,m in enumerate(c): P(M,t+i*.012,piano(m),.17*lay['keys'],-.3+i*.22,.6);
            P(M,t+2.66*q,piano(c[2]),.1*lay['keys'],.2,.6)
        if 'riff' in lay:
            for br,m,bt in RIFF:
                if br==bar%8: P(M,t+bt*q,vibe(m+tr),.13*lay['riff'],.25,.9)
        if 'arp' in lay:
            s=[c[0],c[1],c[2],c[1]+12,c[2],c[1],c[0]+12,c[2]]
            for i,m in enumerate(s): P(M,t+i*q/2,vibe(m,1.4),.085*lay['arp']*(1 if i%4==0 else .75),-.5+i*.14,.9)
        if 'pad' in lay and bar%2==0: P(M,t,pad((c[0]-12,c[1]-12,c[2]-12),round(8*q+.8,2)),.15*lay['pad'],0,.5)
        if 'boom' in lay:
            P(M,t,thump(48),.5*lay['boom'],0,.3)
        t+=4*q;bar+=1
@lru_cache(None)
def thump(f=55,d=.5): t=tt(d);return nz(np.sin(2*np.pi*f*(t+.05*(1-np.exp(-t*30))/1.5))*np.exp(-t*9)+.12*flt(noise(d),80,900)*np.exp(-t*50))
def chord(t,ms,ins,g,wet=.8,roll=.03):
    for i,m in enumerate(ms): x=ins(m);add(M,t+i*roll,x,g,-.3+i*.6/max(1,len(ms)-1));add(W,t+i*roll,x,g*wet)
a=lambda i:L[i]['a'];b=lambda i:L[i]['b']
# ---- who plays when ----
z=At('o1','zero');band(0,z-.15,{'bass':.9},g=1);band(z+.45,a('o3')-.3,{'bass':1,'snap':1,'brush':.6});band(a('o3')-.3,a('o4')-.1,{'bass':1,'snap':1,'brush':1,'vibes':.8},start=2);band(a('o4')-.1,At('o4','who')-.1,{'bass':1,'snap':1,'brush':1,'riff':1},start=0)
chord(At('o4','who')+.05,(57,60,64,68),vibe,.13);band(a('b1')-.35,b('b1')+.3,{'walk':1.1,'snap':1,'brush':1.2,'ride':1,'vibes':1},bpm=112);chord(a('b2')+.1,(45,52),lambda m:pad((m,m+1),4.2),.13,.5)
band(a('b3')-.1,At('b4','crime')-.15,{'bass':1,'snap':1,'brush':.9,'vibes':.7});chord(At('b4','mystery')+.02,(57,60,64,68,71),vibe,.14)
band(a('r1')-.3,a('r3')-.4,{'bass':1.05,'snap':1,'brush':1,'riff':.9});band(a('r3')-.4,a('r5')-.3,{'bass':1,'snap':1,'brush':1,'vibes':.8,'ride':.8},start=4);band(a('r5')-.3,At('r5','lot')-.4,{'bass':1,'snap':1});chord(At('r5','lot')-.25,(56,62,65,71),vibe,.12);band(a('r6')-.2,b('r6')+.3,{'bass':1,'snap':1,'brush':1,'riff':1})
old=(a('p1')-.7,a('p3')-.2);K0=M.copy();M[:]=0;W0=W.copy();band(old[0]+.4,old[1],{'keys':1.5,'riff':.5},bpm=76);OLD=M.copy();M[:]=K0;W[:]=W0;del K0,W0
OLD=np.stack([flt(OLD.mean(0),380,2700)]*2)*1.5;cr=rnd.random(N)>.99985;cr=flt(cr*rnd.normal(0,1,N),900,7000)*2.4+.004*rnd.normal(0,1,N);e=np.zeros(N);i0,i1=int(old[0]*R),int(old[1]*R);e[i0:i1]=env(i1-i0,.5,.5);M+=((OLD+cr*.16)*e).astype(np.float32);del OLD,cr
band(a('p3')-.2,a('p4')-.4,{'bass':1,'snap':1});band(a('p4')-.4,a('p6')-.4,{'bass':1,'brush':1,'keys':.75,'snap':.7});band(a('p6')-.4,a('p7')-.4,{'bass':1,'brush':1,'arp':.8,'snap':.8},start=4);band(a('p7')-.4,At('p7','forty')-.35,{'walk':1,'snap':1,'brush':1.1,'ride':1,'vibes':.7},bpm=104);chord(At('p7','forty')-.05,(57,60,64,69),piano,.15);band(At('p7','company'),b('p7')+.4,{'bass':1,'snap':1})
band(a('t1')-.5,a('t3')-.2,{'walk':1,'snap':1,'hat':1,'brush':.8,'vibes':.7},bpm=104);chord(a('t3'),(45,),lambda m:pad((45,51,56),2.6),.17,.5);band(a('t4')-.15,a('t7')-.35,{'walk':1.05,'snap':1,'hat':1.1,'brush':.9,'arp':.7},bpm=104,start=4);band(a('t7')-.3,At('t7','hard')-.3,{'bass':1,'snap':1,'brush':.8});chord(At('t7','customers')+.45,(56,62,65,71),vibe,.12)
chord(a('c1')-.3,(33,),lambda m:pad((33,40),14.5),.085,.4)
band(a('d1')-.4,a('d3')-.4,{'bass':1.05,'snap':1,'brush':1,'riff':.8});band(a('d3')-.4,a('d4')-.4,{'pedal':1.1,'brush':.8,'pad':1,'vibes':.6},start=4);band(a('d4')-.3,a('d5')-.1,{'pedal':.9,'snap':.7});chord(b('d5')-.4,(45,),lambda m:pad((45,46,52,57),5.2),.2,.6);chord(a('d6')-.75,(33,45,57,60,64),piano,.17)
band(a('d6')+.2,a('d7')-.4,{'keys':.8,'pad':.9,'pedal':.6},bpm=80);band(a('d7')-.4,At('d7','lost')-.1,{'walk':1.05,'hat':1.1,'brush':1,'pad':.7},bpm=112)
band(a('g1')-.4,a('g5')-.4,{'march':1,'bass':1,'vibes':.7,'snap':.5},bpm=96);band(a('g5')-.4,b('g5')+.35,{'march':.9,'bass':1,'keys':.8,'pad':.6},bpm=96,start=4)
band(a('v1')-.4,a('v2')-.3,{'bass':1.05,'snap':1});band(a('v2')-.3,a('v3')-.35,{'arp':.9,'pedal':1,'pad':.8});band(a('v3')-.35,a('v5')-.3,{'walk':1,'snap':1,'brush':1.1,'ride':.9,'vibes':.7},bpm=100);band(a('v5')-.3,At('v5',"can't")-.1,{'bass':1,'snap':1});chord(At('v5','win')+.4,(56,59,62,65),vibe,.13)
band(a('w1')-.4,At('w1','why')-.1,{'bass':1.05,'snap':1,'pad':.8});band(a('w2')-.3,a('w3')-.35,{'arp':1.05,'pedal':1,'pad':1},bpm=96);band(a('w3')-.35,a('w5')-.35,{'arp':.8,'bass':1,'brush':.8,'snap':.7},bpm=96,start=4);band(a('w5')-.35,a('w6')-.3,{'walk':1.1,'hat':1.2,'snap':1,'arp':.7},bpm=116);band(a('w6')-.3,a('w7')-.3,{'bass':1,'snap':.8,'brush':.7,'vibes':.6},bpm=84);chord(a('w7')-.1,(33,),lambda m:pad((33,40,46),5.4),.15,.5)
band(a('y1')-.5,a('y3')-.35,{'bass':1.05,'snap':1,'riff':.7});band(a('y3')-.35,a('y4')-.35,{'bass':1,'snap':1,'brush':.9,'vibes':.7});band(a('y4')-.35,a('y5')-.35,{'bass':1,'snap':1,'brush':1,'keys':.8,'ride':.6},start=4);band(a('y5')-.35,a('y6')-.35,{'walk':1,'snap':1,'brush':1,'arp':.6,'ride':.7});band(a('y6')-.35,b('y6')+.1,{'walk':1.05,'snap':1,'brush':1.1,'ride':.9,'arp':.7,'pad':.7},start=4)
for t,c,g in((b('y8')+.55,(33,45,57,60,64),.17),(At('y9','save'),(29,41,57,60,65),.17),(At('y9','tax'),(38,50,57,62,65),.17),(At('y9','might'),(28,40,56,59,64),.17),(a('y10')-.1,(33,45,57,60,64,69),.17)): chord(t,c,piano,g,.7,.04)
chord(b('y8')+.6,(45,),lambda m:pad((45,52,57,60),13.5),.12,.6)
band(a('e1')-.1,a('e3')-.3,{'keys':.9,'pad':.9,'pedal':.5},bpm=76);band(a('e3')-.3,b('e4')+.2,{'bass':1.1,'snap':1,'brush':1.1,'vibes':.9,'riff':.8});chord(b('e4')+.35,(45,57,60,64,71),vibe,.13);band(b('e4')+2.3,DUR-1.6,{'bass':.9,'snap':.8,'brush':.6,'riff':.9},g=.85);chord(DUR-1.5,(45,57,60,64,71),vibe,.11)
# ---- sound effects ----
def fx(k):
    if k=='paper': d=.16;t=tt(d);return nz(flt(noise(d),1800,7500)*(np.exp(-t*38)+.7*np.exp(-np.clip(t-.05,0,1)*45)*(t>.05)))*.5+.35*thump(130,.16)[:len(t)]
    if k=='stamp': d=.35;t=tt(d);return nz(thump(82,.35)+.35*nz(flt(noise(d),300,2600))*np.exp(-t*48))
    if k in('whoosh','swipe'):
        d=.55 if k=='whoosh' else .28;t=tt(d);n=noise(d);p=np.sin(np.pi*t/d);y=flt(n,250,900)*(1-p)+flt(n,700,2600)*p;return nz(y*p**1.6)
    if k in('string','snap'): d=.4;t=tt(d);y=ks(rnd.choice([196,220,247,262,294]),d,.35,.985);return nz(y*np.exp(-t*(9 if k=='string' else 5)))
    if k=='strings':
        y=np.zeros(int(4*R))
        for i in range(64): s=ks(rnd.choice([220,262,330,392,440,523,659]),.5,.3,.985)*np.exp(-tt(.5)*8);j=int((i/64)**.8*3.3*R);y[j:j+len(s)]+=s*(.4+.6*i/64)
        return nz(y)
    if k=='pop': t=tt(.09);return np.sin(2*np.pi*(380+3800*t)*t)*np.exp(-t*38)
    if k=='print': d=.09;t=tt(d);return nz(np.sign(np.sin(2*np.pi*118*t))*.4+flt(noise(d),900,5000))*env(len(t),.004,.03)*.7
    if k=='key': d=.05;t=tt(d);return nz(flt(noise(d),1500,6500)*np.exp(-t*130)+.5*np.sin(2*np.pi*310*t)*np.exp(-t*90))
    if k=='type': return np.concatenate([fx('key'),np.zeros(1500),fx('key'),np.zeros(1200),fx('key')])
    if k=='tick': d=.03;t=tt(d);return np.sin(2*np.pi*2300*t)*np.exp(-t*220)
    if k=='marker': d=.32;t=tt(d);return nz(flt(noise(d),1600,4600)*(.55+.45*np.sin(2*np.pi*13*t))*env(len(t),.02,.08))
    if k=='cash': t=tt(1.1);y=sum(np.sin(2*np.pi*f*t)*np.exp(-t*s)*g for f,s,g in((2093,5,.6),(2637,6,.55),(3951,9,.3),(5274,12,.2)));y[:int(.07*R)]*=.25;return nz(y+.5*np.pad(fx('key'),(0,len(t)-int(.05*R))))
    if k=='hit': t=tt(1.2);return nz(thump(46,1.2)+.3*flt(noise(1.2),90,500)*np.exp(-t*7)+.1*np.sin(2*np.pi*147*t)*np.exp(-t*4))
    if k=='boom': t=tt(3.4);f=30+42*np.exp(-t*3.2);return nz(np.sin(2*np.pi*np.cumsum(f)/R)*np.exp(-t*1.25)+.5*flt(noise(3.4),60,1500)*np.exp(-t*11)+.12*np.sin(2*np.pi*55*t)*np.exp(-t*.9))
    if k=='thud': return thump(62,.5)
    if k=='cloth': d=.3;t=tt(d);return nz(flt(noise(d),300,2200)*np.sin(np.pi*t/d)**2)
    if k=='rip': d=.75;t=tt(d);return nz(flt(noise(d),1200,8000)*(rnd.random(len(t))>.35)*(.4+.6*np.abs(np.sin(2*np.pi*(17+30*t)*t)))*env(len(t),.02,.15))
    if k=='gavel': y=np.zeros(int(.7*R));[y.__setitem__(slice(int(o*R),int(o*R)+len(s)),y[int(o*R):int(o*R)+len(s)]+s) for o in(0,.23) for s in[nz(thump(190,.3)+.4*np.exp(-tt(.3)*60)*flt(noise(.3),500,3000))]];return nz(y)
    if k=='projector':
        d=a('p3')-a('p1')+.4;t=tt(d);c=np.zeros(len(t));c[::int(R/17)]=1;y=np.convolve(c,flt(noise(.02),900,4200)*np.exp(-tt(.02)*160),'same');return nz(y)*.6*env(len(t),.4,.6)
    if k=='wind': d=8.5;t=tt(d);n=noise(d);y=flt(n,250,650)*(.5+.5*np.sin(.9*t+1))+flt(n,600,1400)*(.35+.35*np.sin(1.7*t));return nz(y)*env(len(t),2,2.5)
    if k=='tension': d=2.4;t=tt(d);return nz((np.sin(2*np.pi*98*t)+.7*np.sin(2*np.pi*103.8*t)+.4*np.sin(2*np.pi*196*t)+.4*flt(noise(d),200,700))*(t/d)**2*env(len(t),.05,.18))
    if k=='climb':
        d=3.15;t=tt(d);p=t/d;y=0
        for m in(45,46,52,57): y=y+np.sin(2*np.pi*np.cumsum(hz(m)*2**(p*1.6))/R)*(.4+.6*p)
        y=y+1.6*flt(noise(d),500,5000)*p**2
        for i in range(46): j=int(((i/46)**.72)*d*R);s=fx('paper')[:4000];q=min(len(s),len(y)-j);y[j:j+q]+=s[:q]*1.3
        return nz(y*(.25+.75*p)*env(len(t),.05,.05))
    if k=='crash': d=1.6;t=tt(d);f=420*np.exp(-t*2.6)+45;return nz(np.sin(2*np.pi*np.cumsum(f)/R)*np.exp(-t*1.6)+.5*flt(noise(d),200,5000)*np.exp(-t*5))
    if k=='zap': d=.4;t=tt(d);return nz(np.sign(np.sin(2*np.pi*100*t))*flt(noise(d),1000,8000)*(rnd.random(len(t))>.5)*np.exp(-t*9))
    if k=='lampdown': d=.9;t=tt(d);y=.5*np.sin(2*np.pi*np.cumsum(120*np.exp(-t*2))/R)*np.exp(-t*3);y[:2400]+=fx('key')[:2400]*1.2;return nz(y)
    if k=='lampoff': y=np.zeros(int(.4*R));s=nz(fx('key'));y[:len(s)]+=s;y[int(.05*R):int(.05*R)+len(s)]+=s*.7;return nz(y+.5*thump(120,.4)[:len(y)])
    if k=='engine': d=1.5;t=tt(d);f=58+30*np.sin(np.pi*t/d);y=sum(np.sin(2*np.pi*np.cumsum(f*h)/R)/h for h in range(1,9))*(.7+.3*np.sin(2*np.pi*14*t));return nz(flt(y,hi=700)*env(len(t),.25,.5))
    if k=='horn': d=.34;t=tt(d);y=sum(np.sin(2*np.pi*f*h*t)/h for f in(392,494) for h in(1,2,3));return nz(y*env(len(t),.01,.06)*((t<.12)|(t>.17)))
    if k=='robot': y=[];[y.extend([np.sign(np.sin(2*np.pi*f*tt(.07)))*env(int(.07*R),.004,.02),np.zeros(1300)]) for f in rnd.choice([523,659,784,880],3,False)];return nz(flt(np.concatenate(y),hi=2600))
    if k=='lever': d=.4;t=tt(d);return nz(thump(110,.4)+.5*(np.sin(2*np.pi*810*t)+np.sin(2*np.pi*1370*t))*np.exp(-t*30)+.4*flt(noise(d),800,4000)*np.exp(-t*50))
    if k=='rev': d=.5;t=tt(d);return nz(np.sin(2*np.pi*np.cumsum(180+420*(t/d)**1.4)/R)*np.sin(np.pi*t/d)+.2*flt(noise(d),700,3000)*np.sin(np.pi*t/d))
    if k=='brake': d=.5;t=tt(d);return nz(np.sin(2*np.pi*np.cumsum(560-380*(t/d))/R)*np.sin(np.pi*t/d)+.2*flt(noise(d),700,3000)*np.sin(np.pi*t/d))
    raise SystemExit('no sound for '+k)
G=dict(paper=.17,stamp=.42,whoosh=.12,swipe=.13,string=.17,strings=.2,pop=.16,print=.1,key=.13,type=.2,tick=.05,marker=.06,cash=.085,hit=.4,boom=.7,thud=.5,cloth=.12,rip=.18,gavel=.45,projector=.05,wind=.12,tension=.26,climb=.42,crash=.5,zap=.12,lampdown=.3,lampoff=.5,engine=.17,horn=.09,robot=.07,lever=.4,rev=.1,brake=.1,snap=.25)
C={};last={}
for t,k,v in SFX:
    if k=='none' or t>DUR-.1: continue
    if t-last.get(k,-9)<.03: continue
    last[k]=t
    if k not in C: C[k]=[fx(k) for _ in range(5 if k in('paper','string','stamp','whoosh','marker','key') else 1)]
    x=C[k][rnd.integers(len(C[k]))];g=G[k]*min(1.2,v)*(1+rnd.normal(0,.06));p=0 if k in('boom','hit','stamp','thud','climb','tension','lampoff','projector','wind','crash') else rnd.uniform(-.35,.35);add(X,t,x,g,p);add(WX,t,x,g*(.5 if k in('boom','hit','stamp','string','strings','cash','gavel','lampoff','crash') else .12),p)
# ---- the room, the voice, the balance ----
ir=[flt(rnd.normal(0,1,int(1.7*R))*np.exp(-tt(1.7)*4.2),180,5200) for _ in(0,1)];ir=[np.concatenate([np.zeros(int(.017*R)),x/np.sqrt((x**2).sum())]) for x in ir];W=np.stack([oaconvolve(W[c],ir[c])[:N] for c in(0,1)]).astype(np.float32)*.55;X+=np.stack([oaconvolve(WX[c],ir[c])[:N] for c in(0,1)]).astype(np.float32)*.55
r,v=wavfile.read(D+'/voice.wav');v=resample_poly(v.astype(np.float32),2,1)[:N];v=np.pad(v,(0,N-len(v)));v=flt(v,lo=72);v=v+.28*flt(v,2600,5200)-.12*flt(v,240,420);e=np.sqrt(np.maximum(lfilter([1-np.exp(-1/(.012*R))],[1,-np.exp(-1/(.012*R))],v*v),1e-9));g=np.minimum(1,(e/.11)**-.32);g=lfilter([.004],[1,-.996],g);v=nz(v*np.clip(g,.25,1.2))*.82
ro=[flt(rnd.normal(0,1,int(.32*R))*np.exp(-tt(.32)*17),250,4800) for _ in(0,1)];VO=np.stack([v+.055*oaconvolve(v,x/np.sqrt((x**2).sum()))[:N] for x in ro]).astype(np.float32)
wavfile.write(O+'/s_voice.wav',R,VO.T);wavfile.write(O+'/s_music.wav',R,((M+W)*.62).T.astype(np.float32));wavfile.write(O+'/s_fx.wav',R,(X*.8).T.astype(np.float32));wavfile.write(O+'/s_env.wav',R,e.astype(np.float32));print('tracks written')
