"""Speaks every line of the script. Usage: make.py <model dir> <script.json> <out dir> <part> <parts> [voice] ; caches by text, so only changed lines are spoken again."""
import sys,json,os,re,hashlib,numpy as np,soundfile as sf,onnxruntime as ort
from kokoro_onnx import Kokoro
from scipy.signal import resample_poly
D,F,O,P,N=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]);V=sys.argv[6] if len(sys.argv)>6 else 'am_michael'
# how a word should sound where the voice would get it wrong
SAY=[(r'\bThiel\b','Teel'),(r'\bTSMC\b','T S M C'),(r'\bChatGPT\b','Chat G P T')]   # AI, OpenAI and xAI are said right as they are; written "A I" the voice reads "uh eye"
SPEED,DEEP=.99,(25,26)   # spoken a little fast, then stretched and lowered by 4%
o=ort.SessionOptions();o.intra_op_num_threads=5;k=Kokoro.from_session(ort.InferenceSession(D+'/kokoro-v1.0.onnx',o,providers=['CPUExecutionProvider']),D+'/voices-v1.0.bin')
L=json.load(open(F,encoding='utf-8'))
for n,l in enumerate(L):
    if n%N!=P: continue
    t=l['say']
    for a,b in SAY: t=re.sub(a,b,t)
    h=hashlib.sha1(f'{V}|{SPEED}|{DEEP}|{t}'.encode()).hexdigest()[:14];f=f'{O}/{h}.wav'
    if not os.path.exists(f):
        a,r=k.create(t,voice=V,speed=SPEED,lang='en-gb' if V[0]=='b' else 'en-us')
        a=resample_poly(a,DEEP[1],DEEP[0]);e=np.abs(a);w=np.where(e>.012)[0];a=a[max(0,w[0]-int(.03*r)):w[-1]+int(.12*r)]
        fi=int(.012*r);a[:fi]*=np.linspace(0,1,fi);fo=int(.06*r);a[-fo:]*=np.linspace(1,0,fo);sf.write(f,a.astype(np.float32),r,subtype='FLOAT')
    print(l['id'],h,flush=True)
