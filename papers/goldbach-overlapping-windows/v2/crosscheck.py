"""Optional independent floating-point diagnostics. Not part of the proof.
Uses NumPy, tests every nonempty block without the minimal-mask reduction,
and samples the feature filters directly without a cosine recurrence.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import json
import numpy as np

p=json.loads(Path(__file__).with_name('weights.json').read_text())
q,K,s=p['q'],p['K'],p['L']
m=q*s+1
G,d,w=[np.asarray(p[t],dtype=float)/p['scale'] for t in ('G','d','w')]
lam=p['lambda_scaled']/p['scale']
n=G.shape[0]
segments=[np.array([i*s]) if j%2==0 else np.arange(i*s+1,(i+1)*s)
          for j in range(n) for i in [j//2]]
covers=np.array([[(j*s<=b.min() and b.max()<j*s+m) for b in segments]
                 for j in range(K+1)])
assert np.all(covers.sum(axis=0)>0)
tested=0
for mask in range(2**len(w)):
    active=(mask>>np.arange(len(w)))%2==1
    idx=np.where(~covers[~active].any(axis=0))[0]
    if not len(idx):
        continue
    block=np.zeros((len(idx)+1,len(idx)+1))
    block[:-1,:-1]=G[np.ix_(idx,idx)]
    block[:-1,-1]=block[-1,:-1]=-d[idx]
    block[-1,-1]=w[active].sum()
    np.linalg.cholesky(block)
    tested+=1
print('Numerical Cholesky, unreduced nonempty blocks:',tested)
N=2**19
total=0.
for j in range(0,N//2,2048):
    t=(np.arange(j,j+2048)+.5)/N
    z=np.exp(2j*np.pi*t)
    tmid=(z-z**s)/((1-z)*(s-1))
    F=np.array([(z**(i//2*s))*(tmid if i%2 else 1) for i in range(n)])
    R=(F.conj()*(G@F)).sum(axis=0).real
    total+=np.maximum(R-lam,0.).sum()
J=total*2*m/N
D=2*d.sum()-w.sum()/2-G.sum()
base=(1-2e-5)*(D-2.4541*lam)
print('Midpoint approximation to J: %.10f'%J)
print('Approximate sufficient thresholds: %.9f, %.9f'%(5*J/(6*base),J/base))
assert abs(J-.10638)<.0001 and J/base<.671
print('Numerical diagnostics agree. Use verify.py for exact comparisons.')
