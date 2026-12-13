import numpy as np,xml.etree.ElementTree as E,zipfile,io
from scipy.io.wavfile import read
from functools import lru_cache
from pathlib import Path
out=Path('../out')
bank=zipfile.ZipFile(out/'GHOULBOX-Nightfall-RC5.dslibrary')
roots={int(n[:2]):E.fromstring(bank.read(n)) for n in bank.namelist() if n.endswith('.dspreset')}
titles={int(n[:2]):n[:-9] for n in bank.namelist() if n.endswith('.dspreset')}
@lru_cache(140)
def audio(path):
 rate,data=read(io.BytesIO(bank.read(path)));x=data.astype(float)/32768
 return x[:,None] if x.ndim==1 else x
fs=32000
def voice(p,k,vel,take,dur,fxenv=True):
 r=roots[p];gs=r.find('groups');rel=float(gs.get('release')) if fxenv else 0
 t=np.arange(round((dur+rel)*fs))/fs
 x=np.zeros((len(t),2))
 for g in gs:
  sel=[s for s in g if int(s.get('loNote'))<=k<=int(s.get('hiNote')) and int(s.get('loVel',0))<=vel<=int(s.get('hiVel',127)) and int(s.get('seqPosition',take))==take]
  if not sel:continue
  assert len(sel)==1
  s=sel[0];y=audio(s.get('path'));pos=t*fs*2**((k-int(s.get('rootNote')))/12)
  if s.get('loopEnabled')=='true':
   a,b=int(s.get('loopStart')),int(s.get('loopEnd'));pos=np.where(pos>=b,(pos-a)%(b-a)+a,pos)
  i=pos.astype(int);f=(pos-i)[:,None];idx=i.clip(0,len(y)-2)
  x+=float(g.get('volume','1'))*((1-f)*y[idx]+f*y[idx+1])*(i<len(y)-1)[:,None]
 if fxenv:
  env=np.minimum(t/float(gs.get('attack')),1)*np.clip(1-(t-dur)/rel,0,1)**2
  x*=env[:,None]
 return x*10**(float(gs.get('volume')[:-2])/20)*vel/127
