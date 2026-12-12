from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as w:
 b=w.chromium.launch(args=['--no-sandbox','--disable-gpu'])
 p=b.new_page(viewport={'width':1040,'height':700},device_scale_factor=1.5)
 p.goto(Path('index.html').resolve().as_uri())
 def shot(name):
  p.evaluate('window.scrollTo(0,0)')
  p.screenshot(path=name+'.png',full_page=True)
 def ask(q):
  p.fill('input',q);p.click('form button');return p.locator('#chat p').last.inner_text()
 shot('home')
 assert 'splits' in ask('What is tokenization?')
 shot('chat')
 p.reload();p.click('#start');p.locator('.option').first.click();shot('retry')
 p.reload();assert 'Retry' in p.inner_text('#start')
 for i in [1,0,2,1]:
  p.click('#start');p.locator('.option').nth(i).click()
  assert 'Correct!' in p.inner_text('#feedback')
  p.reload()
 assert '4 / 4' in p.inner_text('#count');shot('done')
 assert 'four topics' in ask('Where is Paris?')
 p.on('dialog',lambda d:d.accept());p.click('#reset');assert '0 / 4' in p.inner_text('#count')
 p.set_viewport_size({'width':375,'height':800});p.click('#start');assert p.evaluate('document.documentElement.scrollWidth<=375')
 print('PASS')
