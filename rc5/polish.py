import io,zipfile,wave
from pathlib import Path
from xml.etree import ElementTree as E
import numpy as np
from scipy.io.wavfile import read,write
old=zipfile.ZipFile('../out/GHOULBOX-Nightfall-RC4.dslibrary')
def seam(x,i,j):
 # Compare first differences through the seam to the two neighboring slopes
 d=x[i]-x[j-1]-.5*((x[j-1]-x[j-2])+(x[i+1]-x[i]))
 return abs(d).max()
def smooth():
 results=[]
 for f in sorted(a for a in old.namelist() if a.endswith('dspreset') and int(a[:2])<=57):
  for a in E.fromstring(old.read(f)).iter('sample'):
   if a.get('loopEnabled')!='true':continue
   path=a.get('path');i,j=map(int,(a.get('loopStart'),a.get('loopEnd')))
   sr,x=read(io.BytesIO(old.read(path)));x=x/32768.
   before=seam(x,i,j)
   if before<=.015:continue
   # blend one period of local material to the exact pre-roll of the loop.
   # Normalize for correlation so in-phase samples keep their original level.
   length=min(1280,i-1,(j-i)//4)
   u=x[j-length:j].copy();v=x[i-length:i]
   corr=np.sum(u*v)/np.sqrt(np.sum(u*u)*np.sum(v*v)+1e-16)
   t=.5-.5*np.cos(np.linspace(0,np.pi,length)[:,None])
   blend=((1-t)*u+t*v)/np.sqrt(1-2*(1-np.clip(corr,0,1))*t*(1-t))
   x[j-length:j]=blend
   after=seam(x,i,j)
   if after>before*.6:continue
   assert np.max(abs(x))<1
   Path(path).parent.mkdir(parents=True,exist_ok=True)
   write(path,sr,np.round(x*32768).astype('<i2'))
   results.append((path,round(float(before),5),round(float(after),5)))
 print('loop edits',len(results), sorted(results,key=lambda x:-x[1])[:6])
 Path('seams.tsv').write_text('file\tbefore\tafter\n'+''.join('%s\t%.6f\t%.6f\n'%x for x in results))
def match():
 adj=[];pitch=[];peaks=[]
 for path in sorted(Path('Samples').glob('6[6-9]/*-r?.wav')):
  sr,x=read(path);_,ref=read(io.BytesIO(old.read(str(path).split('-r')[0]+'.wav')))
  x=x/32768.;key=int(path.name[:3])
  gain=np.clip(np.std(ref[:6400]/32768.)/np.std(x[:6400]),.78,1.25)
  x*=min(gain,.48/abs(x).max())
  adj.append(20*np.log10(np.std(x[:6400])/np.std(ref[:6400]/32768.)))
  freq=440*2**((key-69)/12)
  a=abs(np.fft.rfft(x[1200:15000]*np.hanning(13800),sr*4));lo,hi=int(3.94*freq),int(4.06*freq)+1
  pitch.append(abs(1200*np.log2((np.argmax(a[lo:hi])+lo)/(4*freq))))
  peaks.append(np.max(abs(x)))
  write(path,sr,np.round(x*32768).astype('<i2'))
 print('takes',len(adj),'attack delta dB',min(adj),max(adj),'max pitch error',max(pitch),'max peak',max(peaks))
if __name__=='__main__':smooth();match()
