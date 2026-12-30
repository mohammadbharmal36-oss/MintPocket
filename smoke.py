from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as w:
 b=w.chromium.launch()
 p=b.new_page(viewport={'width':360,'height':740})
 p.set_default_timeout(1800)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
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
 # A failed native write must leave the draft open and totals unchanged.
 q=b.new_page()
 q.on('pageerror',lambda e:errors.append(str(e)))
 q.add_init_script("window.Pocket={read:()=> '[]',save:()=>false}")
 messages=[]
 def dismiss(dialog):
  messages.append(dialog.message)
  dialog.dismiss()
 q.on('dialog',dismiss)
 q.goto(p.url)
 before=q.inner_text('#total')
 q.click('footer button')
 q.fill('#amt','12.34')
 q.click('#entry button')
 assert messages==['Could not save. Check free storage.']
 assert q.inner_text('#total')==before and q.input_value('#amt')=='12.34'
 assert not errors, errors
 print('passed')
