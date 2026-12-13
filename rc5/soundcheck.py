from player import *
peaks=[];loops=[];notes=[]
for p,r in roots.items():
 if p in (58,59):continue
 if p<=57:
  for s in r.iter('sample'):
   if s.get('loopEnabled')=='true':
    x=audio(s.get('path'));a,b=int(s.get('loopStart')),int(s.get('loopEnd'))
    assert 0<a<b<len(x);loops.append(float(abs(x[a]-x[b]).max()))
 if p in range(66,70):
  for n in range(33,94,3):
   for vel in (60,100):
    takes=[voice(p,n,vel,j,.25,False) for j in [1,2,3]]
    assert len({a.tobytes() for a in takes})==3
    assert all(a.std()>.001 for a in takes)
 for key in ([48,55,60,72] if p==74 else [36,48,60,72]):
  for pos in ([1,2,3] if p in (66,67,68,69,70,71,72,75) else [1]):
   for vel in ([79,80,127] if p in (66,67,68,69,70,71,72,75) else [127]):
    y=sum(voice(p,key+n,vel,pos,1,False) for n in (0,7,12,15,19))
    peaks.append((float(abs(y).max()),p,key,pos,vel))
print('Loop starts vs endpoints, both channels',len(loops),max(loops))
print('Five-note dry chords',len(peaks),'top',sorted(peaks,reverse=True)[:6])
assert min(x[0] for x in peaks)>0 and max(peaks)[0]<1
for k in range(36,48):
 a=voice(74,k,100,1,.4);assert a.std()>.0001
print('74 all 12 percussion keys passed')
