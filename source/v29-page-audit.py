"""Route-by-route static release checks. Browser visual review and linguistic
acceptance are not implied. Includes bilingual metadata, IDREFs, labels, assets,
and local routing; records an individual row for each canonical route."""
from pathlib import Path
from collections import Counter
from urllib.parse import urlsplit,unquote
from lxml import html
import json,re,subprocess
root=Path(__file__).resolve().parents[1]
files=sorted(root.rglob('index.html'))
docs={p:html.parse(str(p)) for p in files}
results=[]; errors=[]; counts=Counter()
for p,d in docs.items():
 path=p.relative_to(root).as_posix()
 ja=path.startswith('ja/')
 locale='ja' if ja else 'en'
 route=path[3:] if ja else path
 route=route.removesuffix('index.html')
 other=(root/route/'index.html') if ja else (root/'ja'/route/'index.html')
 row={'route':path,'language':locale,'heading':'','checks':0,'errors':[],'browser_visual':'NOT RUN'}
 def ck(cond,name):
  row['checks']+=1;counts[name]+=1
  if not cond:row['errors'].append(name)
 main=d.xpath('//main');h=d.xpath('//main//h1')
 ck(len(main)==1 and len(d.xpath('//header'))>=1 and len(d.xpath('//footer'))==1,'main/header/footer')
 ck(len(h)==1 and len(d.xpath('//h1'))==1,'single primary heading')
 row['heading']=' '.join(h[0].text_content().split()) if h else ''
 ck(bool(row['heading']),'heading not empty')
 ck(d.xpath('//html/@lang')==[locale],'document language')
 ck(d.xpath('//body/@data-page')==[route],'route identity')
 ck(other in docs,'language counterpart')
 ck(bool(d.xpath('//meta[@name="viewport"]')),'responsive viewport')
 ck(bool(d.xpath('//title/text()')) and bool(d.xpath('//meta[@name="description"]/@content')),'page metadata')
 ck('noindex' in ' '.join(d.xpath('//meta[@name="robots"]/@content')),'private preview indexing')
 for lang in ['en','ja']:
  ar=d.xpath('//link[@rel="alternate" and @hreflang=$lang]/@href',lang=lang)
  dest=root/('ja/' if lang=='ja' else '')/route/'index.html'
  ck(len(ar)==1 and (p.parent/unquote(urlsplit(ar[0]).path)).resolve()==dest.resolve(),'localized alternate')
 ids=Counter(d.xpath('//*[@id]/@id'))
 ck(all(n==1 for n in ids.values()),'unique IDs')
 for e in d.xpath('//*[@aria-controls or @aria-labelledby or @aria-describedby or @for]'):
  for att in ['aria-controls','aria-labelledby','aria-describedby','for']:
   for v in (e.get(att) or '').split():ck(v in ids,'ID references')
 for e in d.xpath('//input[not(@type="hidden")]|//select|//textarea'):
  ck(bool(e.xpath('ancestor::label') or e.get('aria-label') or e.get('aria-labelledby') or d.xpath('//label[@for=$i]',i=e.get('id') or 'non-existing')),'control has label')
 for e in d.xpath('//button|//a[@href]'):
  ck(bool(''.join(e.itertext()).strip() or e.get('aria-label') or e.get('aria-labelledby') or e.xpath('.//img[@alt]')),'control text or accessible name')
  if e.tag=='a':
   ref=e.get('href')
   ck(bool(ref.strip()) and ref!='#' and not ref.lower().startswith('javascript:'),'non-placeholder link')
   if e.get('target')=='_blank':ck(bool({'noopener','noreferrer'} & set((e.get('rel') or '').split())),'safe new window')
 for e in d.xpath('//img'):
  ck('alt' in e.attrib,'image alt attribute')
  src=e.get('src') or ''
  ck(bool(src),'image source')
 for e in d.xpath('//main//video'):
  ck(bool(e.xpath('./source[@src]') or e.get('src')),'video source')
  ck(e.get('controls') is not None and e.get('autoplay') is None and bool(e.get('poster')),'video user controls and poster')
  tracks=e.xpath('.//track[@kind="captions"][@src]')
  # lxml's HTML4 parser nests HTML5 void source/track elements. Check descendants.
  ck({t.get('srclang') for t in tracks}=={'en','ja'},'video bilingual captions')
  ck([t.get('srclang') for t in tracks if t.get('default') is not None]==[locale],'video localized default caption')
 if ja and main:
  ck(bool(re.search('[\u3040-\u30ff\u3400-\u9fff]',main[0].text_content())),'Japanese main content exists')
 row['status']='PASS' if not row['errors'] else 'FAIL'
 results.append(row)
 errors.extend(f'{path}: {e}' for e in row['errors'])
assertion_count=sum(r['checks'] for r in results)
# Verify all generated runtime JS files parse (does not execute every interaction).
js_files=sorted((root/'assets/js').glob('*.js'))
for js in js_files:
 proc=subprocess.run(['node','--check',str(js)],capture_output=True,text=True)
 if proc.returncode:errors.append(str(js.relative_to(root))+': JavaScript syntax error '+proc.stderr)
# Check representative design-token colour pairs using WCAG relative luminance.
def lum(hex):
 c=[int(hex[i:i+2],16)/255 for i in (1,3,5)]
 c=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]
 return sum(x*y for x,y in zip(c,[.2126,.7152,.0722]))
pairs=[('#132e3a','#ffffff'),('#a94314','#ffffff'),('#132e3a','#f8981c'),('#ffffff','#132e3a'),('#38545f','#ffffff')]
contrast=[]
for fg,bg in pairs:
 a,b=sorted((lum(fg),lum(bg)),reverse=True); ratio=(a+.05)/(b+.05)
 contrast.append({'text':fg,'background':bg,'contrast':round(ratio,2),'normal_text_4_5':ratio>=4.5})
 if ratio<4.5:errors.append('new token contrast under 4.5: '+fg+'/'+bg)
result={'status':'PASS' if not errors and len(results)==148 and sum(r['language']=='ja' for r in results)==74 else 'REVIEW','routes':len(results),'pass_routes':sum(r['status']=='PASS' for r in results),'checks':assertion_count,'categories':dict(counts),'runtime_js_syntax_files':len(js_files),'representative_palette_contrast':contrast,'errors':errors,'pages':results,'scope':'Static route-level semantic checks and representative palette contrast; not a browser, WCAG certification, Japanese translation review, or external link review.'}
(root/'docs/v29-all-pages-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ['pages','categories']},ensure_ascii=False,indent=2))
if result['status']!='PASS':raise SystemExit(1)
