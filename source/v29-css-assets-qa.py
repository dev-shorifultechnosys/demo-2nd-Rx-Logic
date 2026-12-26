import re, json
from pathlib import Path
from urllib.parse import unquote, urlsplit
from PIL import Image
root=Path(__file__).resolve().parents[1]
count=0
missing=[]
for f in (root/'assets/css').glob('*.css'):
    for m in re.finditer(r'url\(\s*([\'"]?)(.*?)\1\s*\)',f.read_text(),re.I):
        u=m.group(2)
        if u.startswith(('#','data:','http:','https:','//')):continue
        count+=1
        if not (f.parent/unquote(urlsplit(u).path)).is_file():
            missing.append((str(f.relative_to(root)),u))
assets=[]
for f in sorted(list((root/'assets/images').rglob('*'))+list((root/'assets/media').rglob('*'))):
    if f.suffix.lower() in {'.png','.jpg','.jpeg','.webp','.gif'}:
        with Image.open(f) as im:
            assets.append({'path':str(f.relative_to(root)), 'width':im.width,'height':im.height})
            im.verify()
res={'status':'FAIL' if missing else 'PASS','local_css_urls':count,'missing':missing,'raster_files_verified':len(assets),'images':assets,'scope':'Filesystem URL resolution and image file validation, not rendered appearance.'}
(root/'docs/v29-css-assets.json').write_text(json.dumps(res,indent=2))
print(json.dumps({k:v for k,v in res.items() if k!='images'}))
assert not missing
