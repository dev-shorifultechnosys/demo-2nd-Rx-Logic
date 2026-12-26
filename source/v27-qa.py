"""V27 homepage concept and route-level safeguards; markup/asset checks, not browser QA."""
from pathlib import Path
from collections import Counter
from urllib.parse import urlsplit, unquote, parse_qs
from lxml import html
import json,re
root=Path(__file__).resolve().parents[1]
n=0
def check(ok,desc):
 global n
 assert ok,desc
 n+=1
def load(rel):return html.parse(str(root/rel))
def path(dest,href):return (dest.parent/unquote(urlsplit(href).path)).resolve()
expected=['3 Core Products','14 Connected Modules','8 Domains','1 Intelligence Layer']
destinations=['platform/index.html','platform/index.html','solutions/index.html','pvone-ai/index.html']
hero_destinations=['pvone-ai/index.html','platform/pv-case-management/index.html','platform/pv-reports/index.html','platform/pv-signal/index.html','platform/pv-datahub/index.html','platform/architecture/index.html']
def cls(c):return 'contains(concat(" ", normalize-space(@class), " "), " '+c+' ")'
for prefix in ('','ja/'):
 p=root/prefix/'index.html';d=html.parse(str(p))
 hero=d.xpath('//main/section['+cls('v27-hero')+']')[0]
 eq=hero.getnext()
 while eq is not None and not isinstance(eq.tag,str):eq=eq.getnext()
 check(eq is not None and 'v27-equation-section' in eq.get('class',''),'equation directly after hero')
 check(not hero.xpath('.//img|.//picture|.//video'),'hero uses live diagram instead of image')
 check(len(hero.xpath('.//h1'))==1,'one hero headline')
 if not prefix:
  check(' '.join(hero.xpath('.//h1')[0].text_content().split())=='You discover medicines. We power drug safety.','exact required headline')
  check(len(hero.xpath('.//h1')[0].text_content().split())<=10,'headline word limit')
 links=eq.xpath('.//a')
 check(len(links)==4,'exactly four whole-number links')
 check([a.xpath('./strong/text()')[0] for a in links]==['3','14','8','1'],'ordered numbers')
 check(len(eq.xpath('.//i['+cls('v27-times')+'][text()="×"]'))==3,'three multiplication symbols')
 if not prefix:check([a.get('aria-label') for a in links]==expected,'exact accessible English labels')
 for a,target in zip(links,destinations):
  check(path(p,a.get('href'))==root/prefix/target,'localized number destination')
 check(parse_qs(urlsplit(links[0].get('href')).query)=={'group':['core']},'core filter')
 check(not any(urlsplit(a.get('href')).query for a in links[1:]),'14 modules unfiltered and exact other paths')
 graph=hero.xpath('.//div['+cls('v27-network')+']')[0]
 graph_links=graph.xpath('.//a')
 check([path(p,a.get('href')).relative_to(root/prefix).as_posix() for a in graph_links]==hero_destinations,'six unique linked routes')
 nodes=graph.xpath('.//a['+cls('v27-core-node')+']')
 check([len(a.xpath('.//span['+cls('v27-module-dots')+']/i')) for a in nodes]==[4,5,4],'correct family distribution')
 check(all(a.xpath('.//span['+cls('v27-module-count')+']') for a in nodes),'explicit group counts')
 tiles=d.xpath('//main//a['+cls('v27-domain-card')+']')
 check(len(tiles)==8,'eight photo tiles')
 check(len({a.get('href') for a in tiles})==8,'eight unique domain destinations')
 check(len({a.xpath('.//*[@data-v26-scene]/@data-v26-scene')[0] for a in tiles})==8,'eight different contexts')
 check(all(a.xpath('.//*[@role="img"][@aria-label]') for a in tiles),'localized accessible photo descriptions')
 check(bool(d.xpath('//main//p['+cls('v27-image-note')+']')[0].text_content().strip()),'illustrative-photo qualification')
 check(len(d.xpath('//main//a[@data-inline-watch]'))==1,'inline Watch Film retained')
 check(bool(d.xpath('//video[@id="film-video"][@controls][@poster][not(@autoplay)]')),'video controls retained')
 for a in graph_links:check(path(p,a.get('href')).is_file(),'valid architecture destination')
 css='concept-v27.css'
files=list(root.rglob('index.html'))
check(len(files)==148,'all routes preserved')
for p in files:
 doc=html.parse(str(p))
 styles=doc.xpath('//link[@rel="stylesheet"]/@href')
 check(len([s for s in styles if css in s])==1,'V27 stylesheet present once')
 check(css in styles[-1],'V27 stylesheet last')
 check(path(p,styles[-1]).is_file(),'V27 CSS local')
 check(len(doc.xpath('//h1'))==1,'single route heading')
check(len(re.findall(r'^## [A-Z]+-\d+', (root/'docs/V26-WORKBOOK-TRACE.md').read_text(),re.M))==113,'113 inherited requirement rows')
out={'status':'PASS','assertions':n,'route_count':len(files),'homepage_languages':2,'hero_image_removed':True,'architecture_links_per_home':6,'number_selectors_per_home':4,'domain_photo_tiles_per_home':8,'scope':'Static markup and disk references; real browser rendering/interaction not certified.'}
(root/'docs/v27-checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
