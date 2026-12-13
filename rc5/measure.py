from zipfile import ZipFile
from xml.etree import ElementTree as E
import numpy as np,io,sys,wave
z=ZipFile(sys.argv[1])
def read(f):
 with wave.open(io.BytesIO(z.read(f))) as w:
  return np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,w.getnchannels())/32768.
def db(x):return np.round(20*np.log10(np.maximum(x,1e-9)),1)
for name in sorted(f for f in z.namelist() if f.endswith('.dspreset')):
 r=E.fromstring(z.read(name))
 if 58<=int(name[:2])<=59:continue
 vals=[]
 for key in [48,54,60,66,72]:
  x=np.zeros(32000)
  for g in r.find('groups'):
   s=next((a for a in g if int(a.get('loNote'))<=key<=int(a.get('hiNote')) and int(a.get('hiVel','127'))>=100),None)
   if s is None:continue
   y=read(s.get('path'))[:,0];x+=np.interp(np.arange(32000)*2**((key-int(s.get('rootNote')))/12),np.arange(len(y)),y,right=0)*float(g.get('volume','1'))
  vals.append([x[:4800].std(),x[12000:].std(),x.std(),abs(x).max()])
 print('%-20s'%name[:-9],*db(np.median(vals,0)),*db(np.percentile(np.array(vals)[:,2],[0,100])))
