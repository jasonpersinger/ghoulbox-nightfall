"""Optional. Recover the RC4 build input from the full RC5 bank and changed files."""
import json,zipfile,hashlib
from pathlib import Path
root=Path('../out')
dest=root/'GHOULBOX-Nightfall-RC4.dslibrary'
with zipfile.ZipFile(root/'GHOULBOX-Nightfall-RC5.dslibrary') as five,zipfile.ZipFile(dest,'x',zipfile.ZIP_DEFLATED,compresslevel=2) as four:
 for f,digest in json.load(open('delta/files.json')).items():
  alt=Path('delta')/f
  data=alt.read_bytes() if alt.exists() else five.read(f)
  if hashlib.sha256(data).hexdigest()!=digest:raise ValueError('Unexpected file '+f)
  four.writestr(f,data)
print('All RC4 member hashes verified')
