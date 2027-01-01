from playwright.sync_api import sync_playwright
from pathlib import Path
from datetime import datetime, timezone

def assert_layout(page, width, days):
 assert page.locator("#bars > div").count()==days
 assert page.evaluate("document.documentElement.scrollWidth")==width
 chart=page.locator("#bars").evaluate("(chart)=>({visible:chart.clientWidth, content:chart.scrollWidth})")
 assert chart["content"]==chart["visible"], chart

with sync_playwright() as w:
 b=w.chromium.launch()
 p=b.new_page(viewport={'width':360,'height':740},timezone_id='Asia/Kolkata')
 p.clock.set_fixed_time(datetime(2026,12,15,12,tzinfo=timezone.utc))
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
 assert_layout(p,360,31)
 # Cover all month lengths at narrow phone widths, including leap February.
 for year,month,days in [(2026,2,28),(2028,2,29),(2026,4,30),(2026,12,31)]:
  p.clock.set_fixed_time(datetime(year,month,15,12,tzinfo=timezone.utc))
  p.reload()
  for width in (320,360,390):
   p.set_viewport_size({'width':width,'height':740})
   assert_layout(p,width,days)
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
