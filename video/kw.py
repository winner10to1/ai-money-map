"""Loudness as the ear hears it (ITU-R BS.1770). Works on 10 ms steps, so it needs little memory"""
import numpy as np
from scipy.signal import lfilter
H=480
def kwp(x):
    n=x.shape[1]//H;p=np.zeros(n)
    for c in x:
        y=lfilter([1.53512485958697,-2.69169618940638,1.19839281085285],[1,-1.69065929318241,.73248077421585],c);y=lfilter([1,-2,1],[1,-1.99004745483398,.99007225036621],y);y=y[:n*H];p+=np.einsum('ij,ij->i',y.reshape(n,H),y.reshape(n,H))/H
    return p
L=lambda p:-.691+10*np.log10(p+1e-12)
def lufs(p,mask=None): return float(L((p if mask is None else p[mask]).mean()))
def gated(p):
    b=np.convolve(p,np.ones(40)/40,'valid')[::10];b=b[L(b)>-70];return float(L(b[L(b)>L(b.mean())-10].mean()))
