from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as w:
 b=w.chromium.launch()
 p=b.new_page(viewport={'width':360,'height':740})
 p.set_default_timeout(1800)
 p.on('pageerror',lambda e:print(e))
 p.goto(Path('assets/index.html').resolve().as_uri())
 for k in range(3):
  p.click('footer button')
  p.select_option('#kind',str(k))
  p.fill('#amt','150.25')
  if k:p.fill('#name','Ali')
  p.fill('#note','Lunch')
  p.click('#entry button')
 p.reload()
 print(p.inner_text('body'))
 assert p.inner_text('#total')=='₹150.25'
 p.click('.k1')
 p.fill('#amt','50')
 p.click('#repay button')
 assert p.inner_text('#receive')=='₹100.25'
 p.click('.k1')
 p.click('#repay button')
 p.reload()
 assert p.inner_text('#receive')=='₹0' and p.inner_text('#owe')=='₹150.25'
 assert p.evaluate('document.documentElement.scrollWidth')==360
 print('passed')
