import json,io,wave,subprocess
from pathlib import Path
import xml.etree.ElementTree as E
from copy import deepcopy
from zipfile import ZipFile,ZIP_DEFLATED
out=Path('../out')
src=ZipFile(out/'GHOULBOX-Nightfall-RC4.dslibrary')
names={int(n[:2]):n for n in src.namelist() if n.endswith('.dspreset')}
scenes={int(k):v for k,v in json.load(open('scenes.json')).items()}
for k,v in scenes.items():names[k]=f'{k} {v[0]}.dspreset'
def xml(r):
 E.indent(r);return E.tostring(r,encoding='utf-8',xml_declaration=True)
def read(k):return E.fromstring(src.read(names[k]))
def string(k):
 r=read(k);g=r.find('groups/group');a=list(g);g.clear()
 for s in a:
  for pos in [1,2,3]:
   b=deepcopy(s);b.attrib.update(seqMode='round_robin',seqLength='3',seqPosition=str(pos))
   if pos!=1:b.set('path',s.get('path').replace('.wav',f'-r{pos}.wav'))
   g.append(b)
 return r
def levels(r,vals):
 for g,knob,val in zip(r.find('groups'),r.findall("ui/tab/control[@tags='pgMIX']"),vals,strict=True):
  assert 0<val<=.65;g.set('volume',str(val));knob.set('value',str(val))
def layer(k):
 r=read(60);t=r.find('ui/tab');groups=r.find('groups');fx=r.find('effects')
 name,parts,kind,wet,attack,release,chorus,delay,tone=scenes[k]
 for e in t.findall('image'):
  if e.get('path').endswith('60.png'):e.set('path',e.get('path')[:-6]+str(k)+'.png')
 def knob(key,val):t.find(f"control[@label='{key}']").set('value',str(val))
 for key,val in [('Attack',attack),('Release',release),('Tone',tone),('Chorus',chorus),('Delay',delay),('Reverb',wet)]:knob(key,val)
 groups.attrib.update(attack=str(attack),release=str(release));del groups[:]
 for j,(n,short,_) in enumerate(parts):
  g=(string(n) if 66<=n<=69 else read(n)).find('groups/group')
  if k==74:
   if n==59:
    g[:]=[s for s in g if 36<=int(s.get('rootNote'))<=47]
   else:
    g[:]=[s for s in g if int(s.get('hiNote'))>=48]
    g[0].set('loNote','48')
  groups.append(g)
  label=short+' volume'
  t.findall("control[@tags='pgMIX']")[j].attrib.update(label=label,parameterName=label)
 if k==74:
  keys=E.SubElement(r.find('ui'),'keyboard',centerNote='48')
  for a,b,col in [(36,47,'FFE9A249'),(48,127,'FFEED5A5')]:E.SubElement(keys,'color',loNote=str(a),hiNote=str(b),color=col)
 levels(r,[x[2] for x in parts])
 typ=t.find("button[@tooltip='Space']");st=typ.find("state[@name='%s']"%kind.upper());typ.set('value',str(list(typ).index(st)));typ.set('mainImage',st.get('mainImage'))
 fx[1].set('frequency',str(tone));fx[2].set('mix',str(round(chorus*.60,6)));fx[3].set('wetLevel',str(round(delay*.50,6)))
 fx[5].attrib.update(irFile='IR/'+kind+'.wav',mix=str(round(wet*.72,6)))
 fx[4].set('wetLevel',str(round(wet*.35,6)))
 for label,prop,p in [('Size','roomSize',1),('Damping','damping',3)]:
  val=st[p].get('translationValue');knob(label,val);fx[4].set(prop,val)
 return r
def make(k):
 if k<60:return src.read(names[k])
 if k<=65:
  r=read(k);scale=[1.19,1.61,1.29,1.69,1.44,1.34][k-60]
  levels(r,[round(float(g.get('volume'))*scale,2) for g in r.find('groups')]);return xml(r)
 return xml(string(k) if k<70 else layer(k))
def package(preview=False):
 fn=out/('GHOULBOX-RC5-Six-Layers.dslibrary' if preview else 'GHOULBOX-Nightfall-RC5.dslibrary')
 info=E.fromstring(src.read('DSLibraryInfo.xml'));menu=info.find('presetMenu')
 info.attrib.update(name='GHOULBOX RC5 Six Layers' if preview else 'GHOULBOX Nightfall RC5',version='1.0.5')
 if preview:menu[:]=[menu[0]];menu[0].clear();menu[0].set('name','Nightfall Layers')
 for k in scenes:E.SubElement(menu[0],'preset',file=names[k])
 if not preview:Path('index.json').write_text(json.dumps({e.get('name'):[s.get('file')[:-9] for s in e] for e in menu}))
 used=set()
 with ZipFile(fn,'w',ZIP_DEFLATED,compresslevel=2) as dst:
  dst.writestr('DSLibraryInfo.xml',xml(info))
  for k in range(70 if preview else 1,76):
   data=make(k);dst.writestr(names[k],data)
   for a in E.fromstring(data).iter():used.update(v for v in a.attrib.values() if v.endswith(('.wav','.png')))
  for f in sorted(used):
   if f=='Art/Cover.png' or f not in src.namelist():dst.write(f)
   else:dst.writestr(f,src.read(f))
  for f in src.namelist():
   if f.startswith('Credits/') or f=='Attribution.txt':dst.writestr(f,src.read(f))
  for f in sorted(Path('Credits').glob('*')):dst.write(f)
  txt=src.read('Nightfall.txt').decode().replace('RC4','RC5').replace('01–59 and 60–69','01–75').replace('Available on 60–65','Available on 60–65 and 70–75').replace('Layered patches play four samples per key.','Layered patches can play four samples per key.')
  if preview:txt='GHOULBOX  /  NIGHTFALL RC5  /  SIX LAYERS\nOpen this selection in Decent Sampler 1.27 or newer. The full bank includes all six.\n'
  dst.writestr('Nightfall.txt',txt+'\n'+Path('changes.txt').read_text())
 print(fn,fn.stat().st_size,len(used),flush=True)
if __name__=='__main__':
 Path('Art').mkdir(exist_ok=True)
 for dest,f in [('Art/60.png','Art/60.png'),('Art/original.png','Art/Cover.png')]:Path(dest).write_bytes(src.read(f))
 subprocess.run(['node','panels.cjs'],check=True)
 package(True);package()
