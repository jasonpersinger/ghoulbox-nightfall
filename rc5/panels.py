import zipfile,xml.etree.ElementTree as E,json,wave,io,numpy as np
z=zipfile.ZipFile('../out/GHOULBOX-Nightfall-RC5.dslibrary')
for n in z.namelist():
 if n.startswith('Art/'):z.extract(n)
if not __import__('pathlib').Path('Art/original.png').exists():
 with zipfile.ZipFile('../out/GHOULBOX-Nightfall-RC4.dslibrary') as parent:
  open('Art/original.png','wb').write(parent.read('Art/Cover.png'))
views=[]
for i,p,knobs,buttons in [(6,'HOME',{'Tone':6200,'Chorus':.22,'Delay':.1,'Reverb':.36},{}),(48,'ENV',{'Decay':.7,'Sustain':.35,'Release':.38},{}),(46,'FX',{'Delay time':.5,'Feedback':.30},{'Drive':1}),(62,'SPACE',{},{}),(54,'LFO',{'Vibrato':.25,'Tremolo':.12},{}),(65,'ARP',{}, {'Arpeggiator':3,'Octaves':1}),(60,'MIX',{}, {})]+[(j,'MIX',{}, {}) for j in range(70,76)]:
 r=E.fromstring(z.read(next(n for n in z.namelist() if n.startswith(f'{i:02} ') and n.endswith('.dspreset'))))
 items=[]
 for e in r.find('ui/tab'):
  if e.get('tags') and 'pg'+p not in e.get('tags').split(',') and not(e.get('tags')=='pgWET' and p in ('HOME','SPACE')):continue
  a=dict(e.attrib)
  if e.tag=='oscilloscope':
   y=0
   for g in r.find('groups'):
    sm=next((s for s in g if s.get('rootNote')=='60'),None)
    if sm is None:continue
    f=wave.open(io.BytesIO(z.read(sm.get('path'))));y+=np.frombuffer(f.readframes(10000),'<i2').reshape(-1,f.getnchannels()).mean(axis=1)[3500:3956:2]*float(g.get('volume',1))
   a['wave']=(y/max(abs(y))*46/int(a['height'])).tolist()
  if a.get('label') in knobs:a['value']=knobs[a['label']]
  if a.get('tooltip') in buttons:a['mainImage']=e[buttons[a['tooltip']]].get('mainImage')
  items.append(a)
 views.append(items)
json.dump(views,open('inspect.json','w'))
json.dump({e.get('name'):[s.get('file')[:-9] for s in e] for e in E.fromstring(z.read('DSLibraryInfo.xml')).find('presetMenu')},open('index.json','w'))
