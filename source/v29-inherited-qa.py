"""Static semantic checks for V26 inherited structure in V29; no browser rendering claim."""
from pathlib import Path
from lxml import html
from urllib.parse import urlsplit, unquote
import re,json
root=Path(__file__).resolve().parents[1]
modules=['pv-case-management','pv-triage','pv-gateway','pv-portal','pv-reports','pv-central','pv-quality','pv-publisher','pv-agreements','pv-signal','pv-risk-manager','pv-analytics','pv-clinical','pv-datahub']
domains=['human-health','animal-health','medical-devices','cosmetovigilance','product-safety-complaints','medical-affairs','medical-inquiries','medication-errors']
n=0
def ck(cond,reason):
 global n
 assert cond,reason
 n+=1
def doc(p):return html.parse(str(p))
def find(d,q):return d.xpath(q)
files=list(root.rglob('index.html'))
ck(len(files)==148,'route count')
for locale in ('','ja/'):
 lang='ja' if locale else 'en'
 def get(p=''):return root/locale/p/'index.html'
 for slug in modules:
  f=get('platform/'+slug);d=doc(f)
  ck(bool(find(d,'//*[@data-v26-flow="'+slug+'"]')),f'{lang} {slug} workflow')
  ck(len(find(d,'//h1'))==1,'single H1')
  ck(bool(find(d,'//*[@id="product-evidence"]')),'evidence')
  ck(bool(find(d,'//a[contains(@href,"product='+slug+'")]')),'contextual demo')
  ck(bool(find(d,'//*[@id="workflow"]')),'workflow ID')
 for slug in domains:
  f=get('solutions/'+slug);d=doc(f)
  ck(len(find(d,'//*[@data-v26-scene="'+slug+'"]'))==1,'distinct photo')
  ck(bool(find(d,'//a[contains(@href,"domain='+slug+'")]')),'domain demo')
  ck(bool(find(d,'//a[contains(@href,"#workflow")]')),'direct workflow')
  ck(bool(find(d,'//*[@data-v26-scene]//figcaption')),'context caption')
  ck(bool(find(d,'//*[@data-v26-scene]//*[@role="img" and @aria-label]')),'photo accessible name')
 d=doc(get('solutions'));ck(len(find(d,'//*[@data-v26-scene]'))==8,'8 distinct directory photos')
 ck(len(find(d,'//*[@data-select-filter="product"]'))==1,'product filter')
 d=doc(get('leadership'));ck(len(find(d,'//*[contains(@class,"v26-leaders")]//details'))==13,'13 role profiles')
 d=doc(get('careers'));ck(len(find(d,'//*[@data-v26-job]'))==3,'3 archive listings')
 ck(len(find(d,'//*[@data-v26-team or @data-v26-location or @data-v26-reset]'))==3,'two selectors + reset')
 d=doc(get('locations'));ck(len(find(d,'//*[@data-item and @data-region]'))==8,'8 offices')
 d=doc(get('company'));ck(len(find(d,'//*[contains(@class,"v26-milestone-grid")]/article'))==2,'two sourced highlights')
 d=doc(get());ck(bool(find(d,'//*[@data-v26-flow="pv-case-management"]')),'case workflow homepage')
for p in files:
 d=doc(p)
 ck(len(find(d,'//link[contains(@href,"visual-v26.css")]'))==1,'V26 CSS included '+str(p))
 for node in find(d,'//*[@data-v26-scene]//*[@role="img"]'):
  style=node.get('style')
  ck('--scene-image' not in style,'no document-relative URL custom property')
  ck((root/'assets/images/v26-domain-atlas.webp').is_file(),'atlas exists')
  ck(node.get('aria-label'),'atlas aria label')
res={'status':'PASS','assertions':n,'routes':len(files),'module_pages':28,'domain_pages':16,'directory_photo_tiles':16,'leadership_profiles':26,'career_reference_cards':6,'scope':'static generated markup and atlas references, not a browser screenshot'}
(root/'docs'/'v29-inherited-checks.json').write_text(json.dumps(res,indent=2))
print(json.dumps(res,indent=2))
