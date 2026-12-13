import fitz,glob,json,zipfile,xml.etree.ElementTree as E,sys,re
d=fitz.open(glob.glob(sys.argv[1]+'/*RC5-Players-Guide.pdf')[0])
z=zipfile.ZipFile(glob.glob('../out/*-RC5.dslibrary')[0])
assert len(d)==len(d.get_toc())==20
assert [int(i['page']) for i in d[1].get_links()]==list(range(2,21))
alltext=str(d.metadata)+str(d.get_toc())
for p in d:
 alltext+=p.get_text()+str(p.get_links())
 assert any(int(i.get('page',0))==2 for i in p.get_links())
 assert all(1<=int(a['page'])<=20 for a in p.get_links() if 'page' in a)
 assert not any(c in p.get_text() for c in ['\x00','\ufffd'])
 p.get_pixmap()
assert 'cubasis' not in alltext.lower() and 'steinberg' not in alltext.lower()
idx=E.fromstring(z.read('DSLibraryInfo.xml')).find('presetMenu')
t=d[14].get_text()+d[15].get_text()
for group in idx:
 assert group.get('name') in t
 for n in group:
  num,name=n.get('file')[:-9].split(' ',1)
  assert num+'\n'+name in t
for k in [58,59]:
 r=E.fromstring(z.read(next(n for n in z.namelist() if n.startswith(str(k)) and n.endswith('.dspreset'))))
 assert [int(s.get('rootNote')) for s in r.iter('sample')]==list(range(35,82))
print(len(d),sum(len(p.get_links()) for p in d),len(idx),sum(map(len,idx)))
