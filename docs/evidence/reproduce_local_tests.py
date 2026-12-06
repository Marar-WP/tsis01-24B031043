from pathlib import Path
from bs4 import BeautifulSoup
import json,csv,subprocess,re
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parents[2]; src=p/'src'; ev=p/'docs/evidence'
rows=[]; errors=[]
def add(ac,cat,steps,expected,ok,actual,evidence='docs/evidence/final-browser-checks.json',fix=''):
 rows.append([f'T-{len(rows)+1:02}',ac,cat,steps,expected,str(actual),'PASS' if ok else 'FAIL','2026-12-06',evidence,fix])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium' if Path('/usr/bin/chromium').exists() else None,headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 c=b.new_context(viewport={'width':1440,'height':900})
 def route(r):
  path=r.request.url.split('https://portfolio.test/',1)[-1].split('?',1)[0] or 'index.html'; f=src/path
  if f.is_file():r.fulfill(status=200,body=f.read_bytes(),content_type={'html':'text/html; charset=utf-8','css':'text/css','js':'application/javascript'}[f.suffix[1:]])
  else:r.fulfill(status=404,body='not found')
 pg=c.new_page();pg.on('pageerror',lambda e: errors.append(str(e)))
 html=(src/'index.html').read_text().replace('<link href="styles.css" rel="stylesheet"/>','<style>'+(src/'styles.css').read_text()+'</style>')
 for name in ['profile','app']:
  html=html.replace(f'<script defer="" src="{name}.js"></script>','<script>'+(src/(name+'.js')).read_text()+'</script>' if False else '')
 html=html.replace('</body>','<script>'+(src/'profile.js').read_text()+'</script><script>'+(src/'app.js').read_text()+'</script></body>')
 pg.set_content(html,wait_until='load');pg.wait_for_timeout(100)
 secs=pg.locator('[data-section]').evaluate_all('(els)=>els.map(e=>e.dataset.section)'); add('AC-01','content','Inspect required section markers','All eight unique markers',set(secs)==set('intro education subjects activities projects plans contact privacy'.split()),secs)
 for l in ['ru','kk','en']:
  pg.get_by_test_id('lang-'+l).click(); actual=pg.evaluate('({lang:document.documentElement.lang,title:document.title,missing:[...document.querySelectorAll("[data-i18n]")].filter(e=>!e.textContent.trim()).length,pressed:document.querySelector("[data-testid=lang-"+document.documentElement.lang+"]").getAttribute("aria-pressed")})');add('AC-02','language',f'Click {l.upper()}','Correct lang, title, populated keys and selected state',actual['lang']==l and actual['missing']==0 and actual['pressed']=='true',actual)
 pg.get_by_test_id('theme-toggle').click();dark=pg.locator('html').get_attribute('data-theme');pg.wait_for_timeout(450);pg.screenshot(path=str(ev/'final-dark.png'));pg.get_by_test_id('theme-toggle').click();light=pg.locator('html').get_attribute('data-theme');pg.wait_for_timeout(450);add('AC-03','theme','Toggle dark, then light','Both themes respond',dark=='dark' and light=='light',str([dark,light]));pg.screenshot(path=str(ev/'final-desktop.png'))
 targets=pg.evaluate('''[...document.querySelectorAll('a[href^="#"]')].every(a=>!!document.querySelector(a.getAttribute("href")))''');add('AC-04','navigation','Inspect all internal anchors','All targets exist',targets,targets);pg.locator('#projects').scroll_into_view_if_needed();pg.screenshot(path=str(ev/'final-projects.png'))
 combos=[]
 for w in [320,375,768,1440]:
  pg.set_viewport_size({'width':w,'height':850})
  for lang in ['kk','ru','en']:
   pg.get_by_test_id('lang-'+lang).click()
   for theme in ['light','dark']:
    if pg.locator('html').get_attribute('data-theme')!=theme:pg.get_by_test_id('theme-toggle').click()
    val=pg.evaluate('({width:innerWidth,scroll:document.documentElement.scrollWidth,lang:document.documentElement.lang,theme:document.documentElement.dataset.theme})');combos.append(val)
 add('AC-05','responsive','Check 24 width/language/theme combinations','No horizontal overflow',all(x['scroll']<=x['width'] for x in combos),f'{sum(x["scroll"]<=x["width"] for x in combos)}/24 combinations')
 pg.set_viewport_size({'width':375,'height':850});pg.get_by_test_id('lang-en').click();
 if pg.locator('html').get_attribute('data-theme')=='dark':pg.get_by_test_id('theme-toggle').click()
 pg.evaluate('window.scrollTo(0,0)');pg.wait_for_timeout(450);pg.screenshot(path=str(ev/'final-mobile.png'));m=pg.get_by_test_id('menu');m.click(); opened=m.get_attribute('aria-expanded');pg.keyboard.press('Escape');add('AC-05','accessibility','Open mobile menu, press Escape','Expanded then collapsed with focus',opened=='true' and m.get_attribute('aria-expanded')=='false' and m.evaluate('(e)=>document.activeElement===e'),{'open':opened,'closed':m.get_attribute('aria-expanded')});
 actual=pg.locator('a[href]').evaluate_all('(as)=>as.map(a=>a.getAttribute("href"))');add('AC-06','links','Inspect active external links','HTTPS and no placeholder URL',all(a.startswith('#') or a.startswith('https://') for a in actual),actual)
 add('AC-06','privacy','Inspect hidden empty contact fields','Empty email/LinkedIn and unlinked airline hidden',all(pg.locator(x).is_hidden() for x in ['#email-link','#linkedin-link','[data-project-link=travel]']),'hidden fields checked');
 missing=pg.evaluate('[...document.querySelectorAll("[data-i18n],[data-aria]")].flatMap(e=>[e.dataset.i18n,e.dataset.aria].filter(Boolean)).filter(k=>["en","ru","kk"].some(l=>!translations[l][k]))');add('AC-02','translation','Check every referenced key across all dictionaries','No missing keys',not missing,missing)
 a11y=pg.evaluate('({images:[...document.images].filter(i=>!i.hasAttribute("alt")).length,buttons:[...document.querySelectorAll("button")].filter(e=>!(e.textContent.trim()||e.getAttribute("aria-label"))).length,h1:document.querySelectorAll("h1").length})');add('AC-07','accessibility','Inspect heading, image alternatives and button names','One H1, zero missing alt or button names',a11y=={'images':0,'buttons':0,'h1':1},a11y)
 meta=pg.evaluate('({charset:document.characterSet,viewport:!!document.querySelector("meta[name=viewport]"),title:document.title})');add('AC-07','metadata','Inspect UTF-8, title and viewport','UTF-8 and viewport/title',meta['charset']=='UTF-8' and meta['viewport'] and bool(meta['title']),meta)
 n=pg.locator('article.project').count();proposal='PROPOSAL' in pg.locator('.ml-project [data-i18n=projectType5]').inner_text().upper();add('AC-08','projects','Count entries and inspect ML label','Five entries; ML proposal labeled',n==5 and proposal,{'count':n,'proposal_label':proposal})
 add('AC-06','error handling','Call safeHttps with insecure and credential URL','Rejected',pg.evaluate('safeHttps("http://example.com") === "" && safeHttps("https://user:pass@example.com") === ""'),'invalid URLs rejected')
 add('AC-07','runtime','Observe pageerror during suite','No errors',not errors,errors)
 b.close()
with (p/'docs/tests.csv').open('w',newline='',encoding='utf8') as f:
 w=csv.writer(f);w.writerow('test_id ac_id category steps expected actual result date evidence fix'.split());w.writerows(rows)
(ev/'final-browser-checks.json').write_text(json.dumps({'method':'Chromium set_content with CSS and JS inlined from actual source; synthetic navigation blocked; no persistence or deployment test','checks':rows,'combinations':combos,'errors':errors},ensure_ascii=False,indent=2))
print('RESULT',len(rows),sum(x[6]=='PASS' for x in rows));print([x for x in rows if x[6]!='PASS'])
