"""V28 homepage concept and route-level safeguards; markup/asset checks, not browser QA."""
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
 check(len(tiles)==8,'eight icon tiles')
 check(len({a.get('href') for a in tiles})==8,'eight unique domain destinations')
 check(all(a.xpath('.//span['+cls('v27-domain-icon')+']/svg') for a in tiles),'eight real domain icons')
 check(all(a.xpath('.//strong/text()') for a in tiles),'eight localized visible labels')
 check(not any(a.xpath('.//*[@data-v26-scene]') for a in tiles),'compact homepage grid without image placeholders')
 check(len(d.xpath('//main//a[@data-inline-watch]'))==1,'inline Watch Film retained')
 check(bool(d.xpath('//video[@id="film-video"][@controls][@poster][not(@autoplay)]')),'video controls retained')
 for a in graph_links:check(path(p,a.get('href')).is_file(),'valid architecture destination')
 css='concept-v29.css'
files=list(root.rglob('index.html'))
check(len(files)==148,'all routes preserved')
for p in files:
 doc=html.parse(str(p))
 styles=doc.xpath('//link[@rel="stylesheet"]/@href')
 check(len([s for s in styles if css in s])==1,'V29 stylesheet present once')
 check(css in styles[-1],'V29 stylesheet last')
 check(path(p,styles[-1]).is_file(),'V29 CSS local')
 check(len(doc.xpath('//h1'))==1,'single route heading')
check(len(re.findall(r'^## [A-Z]+-\d+', (root/'docs/V26-WORKBOOK-TRACE.md').read_text(),re.M))==113,'113 inherited requirement rows')
# Browser URL resolution for ordinary CSS url() is based on the stylesheet location.
cssfile=root/'assets/css/visual-v26.css'
stylesheet=cssfile.read_text()
match=re.search(r"background-image:url\('([^']+)'\)",stylesheet)
check(bool(match),'atlas loaded from ordinary CSS URL')
atlas=(cssfile.parent/match.group(1)).resolve()
check(atlas==(root/'assets/images/v26-domain-atlas.webp').resolve() and atlas.is_file(),'CSS-relative URL correctly resolves to actual atlas')
scenes=0
for p in files:
 doc=html.parse(str(p))
 for node in doc.xpath('//*[@data-v26-scene]//*[@role="img"]'):
  scenes+=1
  check('--scene-image' not in node.get('style',''),'no conflicting document-relative custom property')
  check('--scene-x:' in node.get('style','') and '--scene-y:' in node.get('style',''),'atlas coordinates preserved')
  check(bool(node.get('aria-label')),'accessible scene label present')
check(scenes>=32,'photos retained on domain directory and domain detail pairs')
motion=(root/'assets/css/concept-v28.css').read_text()
check('@keyframes v28-packet' in motion and '@keyframes v28-hero-entry' in motion,'two dedicated animation keyframes')
check('animation:v28-packet 1.05s var(--packet-delay) ease-in-out 3 both' in motion,'finite connection-packet motion')
check('prefers-reduced-motion:reduce' in motion and 'animation:none!important' in motion,'reduced-motion override')
check('infinite' not in re.sub(r'/\*.*?\*/','',motion,flags=re.S),'no perpetual V28 motion')
check('#f8981c' in motion and '#7ac142' in motion,'sampled original logo accent values')
motion29=(root/'assets/css/concept-v29.css').read_text()
check('--flow-cycle:7.2s' in motion29,'one synchronized sequence')
for key in ('v29-ai-stage','v29-upper-center','v29-upper-side','v29-split','v29-core-stage','v29-lower-side','v29-lower-center','v29-merge','v29-data-stage'):
 check('@keyframes '+key in motion29,'stage keyframe '+key)
 check('animation:'+key+' var(--flow-cycle) linear infinite' in motion29,'endless stage '+key)
check('animation-play-state:paused!important' in motion29,'all stages share pause state')
check('prefers-reduced-motion:reduce' in motion29 and 'animation:none!important' in motion29,'reduced motion')
for prefix in ('','ja/'):
 p=root/prefix/'index.html';d=html.parse(str(p))
 flow=d.xpath('//*[@data-v29-flow]')[0]
 check(flow.get('data-flow-motion')=='static','no-JS-safe initial static state')
 check(flow.get('role')=='group','diagram labelled group')
 check(len(flow.xpath('.//*[contains(@class,"v29-horizontal-packet")]'))==4,'four horizontal split/merge packets')
 btn=flow.xpath('.//button[@data-v29-toggle]')[0]
 check(btn.get('hidden') is not None and btn.get('type')=='button','control is hidden without JS')
 check(btn.get('aria-controls')==flow.get('id'),'control relationship')
 for att in ('data-pause-label','data-resume-label','data-pause-name','data-resume-name'):
  check(bool(btn.get(att)),'localized animation state text')
 script=d.xpath('//script[contains(@src,"hero-v29.js")]/@src')
 check(len(script)==1 and path(p,script[0]).is_file(),'homepage animation controller')
check(sum(bool(html.parse(str(p)).xpath('//script[contains(@src,"hero-v29.js")]')) for p in files)==2,'controller only on two homepages')
out={'status':'PASS','assertions':n,'route_count':len(files),'homepage_languages':2,'hero_image_removed':True,'architecture_links_per_home':6,'number_selectors_per_home':4,'domain_icon_tiles_per_home':8,'scene_instances':scenes,'scope':'Static markup and disk references; real browser rendering/interaction not certified.'}
(root/'docs/v29-checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
