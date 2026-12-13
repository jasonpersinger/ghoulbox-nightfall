import numpy as np
from scipy import signal as sig
from scipy.io.wavfile import write
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
sr=32000
roots=list(range(33,94,3))
# name, ringing time, pluck point, string stiffness, initial pitch drop in cents, course spread, body modes (Hz / Q / gain)
models={
66:('HOLLOW BANJO',2.3,.144,.000023,14,0,[(215,9,1),(363,15,1.4),(545,19,1.3),(830,19,1.65),(1124,21,1.2),(1540,15,1.4),(2250,9,1.65),(3100,9,1.25)]),
67:('GOURD BANJO',1.69,.235,.000011,27,0,[(127,9,1.4),(207,13,1.3),(334,16,1.65),(488,16,1.3),(736,12,1.1),(925,19,1),(1248,10,.85),(1810,9,.68)]),
68:('MTN DULCIMER',4.45,.188,.000013,5,3.8,[(177,13,.9),(264,23,1.45),(402,24,1.2),(610,18,1.5),(917,22,1.45),(1440,15,1.3),(2015,17,1.25),(3600,9,.7)]),
69:('DUSK MANDOLIN',2.56,.105,.000032,9,7.1,[(244,12,1),(421,17,1.55),(556,20,1.55),(693,18,1.3),(955,16,1.5),(1280,12,1.1),(1915,13,1.15),(2790,10,1.3)])}
def build(task):
 p,key,take=task
 name,rt,point,B,bend,spread,modes=models[p]
 f=440*2**((key-69)/12)
 length=[2.55,2.1,4.6,3.2][p-66]
 n=int(sr*length)
 t=np.arange(n)/sr
 for hit in (0,1):
  rng=np.random.default_rng(15511+take*71339+p*1111+key*2+hit)
  x=np.zeros(n)
  for j in range(1+(spread>0)):
   # initial pitch settles as the pluck decays, the second course speaks slightly later
   hz=f*2**(spread*(j-.5)/1200)
   d=round(sr*(max(0,round(f*(.006 if p==68 else .009)-.13))+.13)/f)*j
   z=point*(.935 if take==2 else 1.078)*(1+rng.uniform(-.05,.05)+(.055 if hit==0 else -.055))
   clock=t+bend*(.90 if take==2 else 1.1)*(.62+.38*hit)*np.log(2)/1200*.027*(1-np.exp(-t/.027))
   core=np.zeros(n)
   for k in range(1,75):
    h=hz*k*np.sqrt((1+B*k*k)/(1+B))
    if h>12100:break
    amp=(np.sin(np.pi*k*z)/np.sin(np.pi*z))*k**(-1.13 if p!=67 else -1.26)
    amp*=np.exp(-h/((5600 if hit else 3100)*(.60 if p==67 else 1)))*rng.uniform(.88,1.12)
    decay=6.9078/rt*(f/220)**.21*(1+.12*(k-1)**1.13+h/5200)
    if p in (66,67):decay*=1+.17*np.exp(-((h-550)/270)**2)
    l=min(n-d,int(10*sr/decay))
    phi=2*np.pi*h*clock[:l]+rng.uniform(-.095,.095)
    env=np.exp(-decay*t[:l])
    core[:l]+=amp*np.sin(phi)*env
   core*=1-np.exp(-t/.00034)
   core*=.60+.40*np.exp(-t/.056) if p<68 else .78+.22*np.exp(-t/.1)
   x[d:]+=core[:n-d]*(.60 if j else 1)
  # short, filtered plectrum scrape and bridge knock
  noise=sig.sosfilt(sig.butter(2,[620,7400],btype='band',fs=sr,output='sos'),rng.normal(size=n))
  x+=noise*(.13+.15*hit)*(.91 if take==2 else 1.09)*np.exp(-t/.006)*(1-np.exp(-t/.0005))
  x+=np.sin(2*np.pi*(modes[1][0]*t-.16*np.exp(-t/.008)))*np.exp(-t/.014)*(.58 if p<68 else .19)
  y=x*.64
  for center,q,gain in modes:
   b,a=sig.iirpeak(center,q,fs=sr)
   y+=gain*sig.lfilter(b,a,x)
  if p in (66,67):
   # extra drumhead modes excited by the bridge impulse
   for h,amount in zip([m[0] for m in modes],[.18,.31,.26,.24,.16,.115,.09,.08]):
    y+=amount*np.cos(2*np.pi*h*t+rng.uniform(-1.7,1.7))*np.exp(-t*(32+h/55))
  y=sig.sosfilt(sig.butter(2,min(44,f*.65),fs=sr,btype='highpass',output='sos'),y)
  y=sig.sosfilt(sig.butter(2,[7200,3100,7700,8600][p-66],fs=sr,output='sos'),y)
  y*=np.minimum(t/.0005,1)*np.clip((length-t)/.10,0,1)**2
  gain=min((.138+.018*hit)/np.std(y[:3200]),.63/abs(y).max())
  y=.51*np.tanh(y*gain/.51)
  out=Path(f'Samples/{p}/{key:03}-{hit}-r{take}.wav');out.parent.mkdir(parents=True,exist_ok=True)
  write(out,sr,np.round(y*32767).astype('<i2'))
if __name__=='__main__':
 with ProcessPoolExecutor(max_workers=4) as ex:list(ex.map(build,[(p,k,t) for p in models for k in roots for t in (2,3)]))
