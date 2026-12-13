from zipfile import ZipFile
import xml.etree.ElementTree as ET
import io,wave,hashlib,itertools,struct,math,sys
from collections import Counter
from PIL import Image
Z=ZipFile('../out/GHOULBOX-Nightfall-RC5.dslibrary')
B=ZipFile('../out/GHOULBOX-Nightfall-RC4.dslibrary')
import numpy as np
L=ZipFile('../out/GHOULBOX-RC5-Six-Layers.dslibrary')
assert L.testzip() is None
assert all(L.read(f)==Z.read(f) for f in L.namelist() if f not in ('Nightfall.txt','DSLibraryInfo.xml'))
assert len(list(ET.fromstring(L.read('DSLibraryInfo.xml')).iter('preset')))==6
names=Z.namelist()
assert len(names)==len(set(x.lower() for x in names))
assert Z.testzip()==None
assert all('..' not in x and not x.startswith('/') for x in names)
m=ET.fromstring(Z.read('DSLibraryInfo.xml'))
ds=sorted(x for x in names if x.endswith('.dspreset'))
assert len(ds)==75 and sorted(x.get('file') for x in m.iter('preset'))==ds and len(m.findall('presetMenu/menu'))==11
assert m.get('coverArt') in names
frames={};png={};stats=Counter();uses=set()
for n in names:
 if n.endswith('.wav'):
  if n in B.namelist():assert Z.read(n)==B.read(n)
  with wave.open(io.BytesIO(Z.read(n))) as f:
   frames[n]=f.getnframes()
   assert f.getsampwidth()==2 and f.getnframes()>0
   assert (f.getframerate(),f.getnchannels())==((44100,1) if n.startswith('IR/') else (32000,1 if n[8:10] in ("66","67","68","69") else 2))
 elif n.endswith('.png'):
  im=Image.open(io.BytesIO(Z.read(n)));im.load();png[n]=im.size
print('assets',len(png),len(frames))
params=dict(wave_shaper=['ENABLED','FX_DRIVE','FX_OUTPUT_LEVEL'],lowpass=['FX_FILTER_FREQUENCY'],chorus=['FX_MIX','FX_MOD_RATE'],delay=['FX_DELAY_TIME','FX_FEEDBACK','FX_WET_LEVEL'],reverb=['FX_REVERB_WET_LEVEL','FX_REVERB_ROOM_SIZE','FX_REVERB_DAMPING'],convolution=['FX_IR_FILE','FX_MIX'])
for n in ds:
 i=int(n[:2]);r=ET.fromstring(Z.read(n));t=r.find('ui/tab');g=r.find('groups');effects=r.find('effects')
 assert g.get('volume')=='-6dB' and r.get('minVersion')=='1.27.0'

 if i<60:assert Z.read(n)==B.read(n)
 for j,grp in enumerate(g):
  mtx=np.zeros((3,128,128),np.uint8)
  for sm in grp:
   lf,hf=int(sm.get('loNote')),int(sm.get('hiNote'))
   lv,hv=int(sm.get('loVel','0')),int(sm.get('hiVel','127'))
   assert lf<=int(sm.get('rootNote'))<=hf
   if int(sm.get('path').split('/')[1]) in range(66,70):
    assert sm.get('seqMode')=='round_robin' and sm.get('seqLength')=='3'
    pos=int(sm.get('seqPosition'));assert 1<=pos<=3
    mtx[pos-1,lf:hf+1,lv:hv+1]+=1
   else:mtx[:,lf:hf+1,lv:hv+1]+=1
  lo,hi= (35,81) if i in [58,59] else ((36,47) if j==3 else (48,127)) if i==74 else (0,127)
  assert (mtx[:,lo:hi+1,1:]==1).all() and not mtx[:,:lo,:].any() and not mtx[:,hi+1:,:].any(),(n,j)
  stats['MIDI combinations']+=3*128*127
 for key,actual in [('Tone',effects[1].get('frequency')),('Chorus',float(effects[2].get('mix'))/.6),('Delay',float(effects[3].get('wetLevel'))/.5),('Reverb',float(effects[5].get('mix'))/.72),('Reverb',float(effects[4].get('wetLevel'))/.35),('Attack',g.get('attack')),('Release',g.get('release'))]:
  assert abs(float(t.find("control[@label='%s']"%key).get('value'))-float(actual))<.00001,(n,key)
 btn=t.find("button[@tooltip='Space']")
 assert effects[5].get('irFile')==btn[int(btn.get('value'))][0].get('translationValue')
 assert r.find('arpeggiator').get('enabled')=='false'
 assert len(g)==(1 if not (60<=i<=65 or i>=70) else 4)
 assert len(t.findall('oscilloscope'))==1
 for el in r.iter():
  for v in el.attrib.values():
   if v.endswith(('.png','.wav')):assert v in names;uses.add(v)
 for e in t:
  x,y,w,h=[int(e.get(z)) for z in ['x','y','width','height']]
  assert 0<=x<x+w<=880 and 0<=y<y+h<=236
  if e.tag=='control':
   stats['controls']+=1
   assert float(e.get('minValue'))<=float(e.get('value'))<=float(e.get('maxValue'))
   assert png[e.get('customSkinImage')]==(w,h*int(e.get('customSkinNumFrames')))
  if e.tag=='button':
   assert e[int(e.get('value'))].get('mainImage')==e.get('mainImage')
   assert all(x.get('mainImage') in png for x in e)
  if e.tag=='multiFrameImage':assert png[e.get('path')]==(w*int(e.get('numFrames')),h)
  if e.tag=='image':assert png[e.get('path')]==(w,h)
 for s in g.iter('sample'):
  assert int(s.get('length'))==frames[s.get('path')];stats['regions']+=1
 for a in r.iter('binding'):
  stats['bindings']+=1
  if a.get('type')=='effect':assert a.get('parameter') in params[effects[int(a.get('position'))].get('type')]
  if a.get('type')=='modulator':assert int(a.get('modulatorIndex'))<len(r.find('modulators'))
  if a.get('level')=='group':assert int(a.get('position'))<len(g)
  if a.get('type')=='control':assert any(a.get('tags') in c.get('tags','').split(',') for c in t)
 def visible(p):return {e for e in t if not e.get('tags') or 'pg'+p in e.get('tags').split(',') or (e.get('tags')=='pgWET' and p in ('HOME','SPACE'))}
 nav={e.get('tooltip'):e for e in t.findall('button') if e.get('mainImage').startswith('Art/Nav')}
 assert len(nav)==(6 if not (60<=i<=65 or i>=70) else 7)
 assert visible('HOME')=={e for e in t if e.get('visible','true')=='true'}
 for p,q in itertools.product(nav,repeat=2):
  for state in nav[q]:
   vis=visible(p)
   for a in state:
    assert a.get('triggerOnLoad')=='false'
    for c in t:
     if a.get('tags') in c.get('tags','').split(','):
      (vis.add if a.get('translationValue')=='true' else vis.discard)(c)
   assert vis==visible(q)
   rects=[]
   for c in vis:
    if c.tag not in ('control','button'):continue
    x,y,w,h=[int(c.get(z)) for z in ['x','y','width','height']]
    assert all(x+w<=l or x>=rr or y+h<=top or y>=bottom for l,top,rr,bottom in rects)
    rects.append((x,y,x+w,y+h))
   assert len(rects)==len(nav)+4
   stats['page transitions']+=1
 btn=t.find("button[@tooltip='Space']")
 for st in btn:
  assert st[0].get('translationValue')=='IR/'+st.get('name').title()+'.wav'
  for j,k in enumerate(['Size','Damping']):
   link,direct=st[1+j*2:3+j*2]
   knob,=[c for c in t if link.get('tags') in c.get('tags','').split(',')]
   assert knob.get('label')==k and link.get('translationValue')==direct.get('translationValue') and knob[0].get('parameter')==direct.get('parameter')
   assert link.get('triggerOnLoad')==direct.get('triggerOnLoad')=='false'
   if btn[int(btn.get('value'))] is st:
    assert knob.get('value')==direct.get('translationValue')==effects[4].get(['roomSize','damping'][j])
  stats['space states']+=1
 for j,k in enumerate(t.findall("control[@tags='pgMIX']")):
  assert float(k.get('value'))==float(g[j].get('volume')) and int(k[0].get('position'))==j
  stats['mixer levels']+=1
 if i in [58,59]:
  keys=r.find('ui/keyboard');assert [v for a in keys for v in range(int(a.get('loNote')),int(a.get('hiNote'))+1)]==[int(s.get('rootNote')) for s in g[0]]
assert set(png)|set(frames)==uses
print(stats)
print('hash',hashlib.file_digest(open(Z.filename,'rb'),'sha256').hexdigest())
