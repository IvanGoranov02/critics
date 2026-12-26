# Optional Playwright smoke test. Serve the rental fixture as described in evals/README.md.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/critics/scripts"))
from budget import Budget
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium')
 page=b.new_page()
 page.add_init_script(path='skills/critics/scripts/checks.js')
 page.goto('http://127.0.0.1:8765')
 def scan():
  for i in range(6):page.keyboard.press('Tab')
  return page.evaluate("criticsChecks({required:['price','phone','hours'],links:['/terms.html'],tabCycle:true})")
 results=scan()
 page.evaluate("document.querySelector('footer').hidden=true")
 assert 'Check missing hours' in scan()
 page.evaluate("document.querySelector('footer').hidden=false")
 page.click('main a')
 page.select_option('select','Park')
 page.fill('input','2')
 page.click('button')
 results+=scan()
 page.click('button')
 page.click('button')
 results+=scan()
 print(results)
 for issue in ['Low contrast','Broken link','missing price','missing phone','keyboard focus','Console error']:
  assert issue in str(results),issue
 for width,height in [(320,568),(430,932),(1440,900)]:
  page.set_viewport_size(dict(width=width,height=height))
  page.goto('http://127.0.0.1:8765/#review')
  page.wait_for_selector('#pay',state='attached')
  assert page.is_visible('#pay') == (width>360)
 page.add_style_tag(content='html{font-size:200%}')
 assert page.evaluate('getComputedStyle(document.documentElement).fontSize')=='32px'
 print('PASS matrix')
 gate = Budget('quick', screenshots=1)
 assert gate.dispatch(page.screenshot, actions=1, screenshots=1)
 try:
  gate.dispatch(lambda: page.click('#pay'), actions=1)
 except RuntimeError as err:
  assert str(err)=='Critics budget exhausted'
 else:
  raise AssertionError('Click was allowed after screenshot cap')
 assert page.url.endswith('#review')
 print('PASS budget stopped confirmation')
 page.close()
 fresh=b.new_page()
 fresh.goto('http://127.0.0.1:8765/#basket')
 assert fresh.input_value('input')=='1'
 assert fresh.evaluate('localStorage.length')==0
 print('PASS fresh context reset')
 fresh.context.set_offline(True)
 fresh.set_content(Path('examples/yoga/report.html').read_text())
 assert fresh.locator('footer a').get_attribute('href')=='https://igoranov.com'
 assert fresh.locator('img').first.evaluate('el=>el.naturalWidth')>0
 assert 'iGoranov' in fresh.locator('footer').inner_text()
 print('PASS offline report')
