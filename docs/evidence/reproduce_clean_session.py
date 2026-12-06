from pathlib import Path
import json
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'src'
html = (SRC/'index.html').read_text(encoding='utf-8')
html = html.replace('<link href="styles.css" rel="stylesheet"/>', '<style>'+(SRC/'styles.css').read_text(encoding='utf-8')+'</style>')
for name in ('profile','app'):
    html = html.replace(f'<script defer="" src="{name}.js"></script>', '')
html = html.replace('</body>', ''.join('<script>'+(SRC/(name+'.js')).read_text(encoding='utf-8')+'</script>' for name in ('profile','app'))+'</body>')
checks=[]
def record(test_id, actual, passed):
    checks.append({'test_id':test_id,'actual':actual,'result':'PASS' if passed else 'FAIL'})
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path='/usr/bin/chromium' if Path('/usr/bin/chromium').exists() else None,headless=True,args=['--no-sandbox'])
    errors=[]
    for width in (1440,375):
        context=browser.new_context(viewport={'width':width,'height':850})
        page=context.new_page()
        page.on('pageerror',lambda error: errors.append(str(error)))
        page.set_content(html,wait_until='load')
        state=page.evaluate('({language:document.documentElement.lang,theme:document.documentElement.dataset.theme,overflow:document.documentElement.scrollWidth>innerWidth})')
        record('T-18' if width==1440 else 'T-19',state,state=={'language':'en','theme':'light','overflow':False})
        if width==375:
            menu=page.get_by_test_id('menu')
            menu.click()
            page.locator('#nav a[href="#projects"]').click()
            page.wait_for_timeout(400)
            state={'menu_expanded':menu.get_attribute('aria-expanded'),'project_visible':page.locator('#projects').evaluate('(e)=>{const r=e.getBoundingClientRect();return r.top<innerHeight && r.bottom>0}'),'overflow':page.evaluate('document.documentElement.scrollWidth>innerWidth')}
            record('T-20',state,state=={'menu_expanded':'false','project_visible':True,'overflow':False})
        context.close()
    record('T-21',errors,not errors)
    version=browser.version
    browser.close()
result={'method':'Automated Chromium set_content from actual release HTML, CSS and JavaScript in fresh isolated contexts. No network navigation.','scope':'Local rendering only; not independent human testing, deployed-site testing or reload persistence testing.','browser_version':version,'checks':checks}
(ROOT/'docs/evidence/clean-session-checks.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2,ensure_ascii=False))
