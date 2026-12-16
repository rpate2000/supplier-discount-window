from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path('index.html').resolve().as_uri()
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width in [320,390,1440]:
  page=b.new_page(viewport={'width':width,'height':850},accept_downloads=True,reduced_motion='reduce')
  page.goto(p)
  assert page.get_by_role('heading',name='What changed?').is_visible()
  assert '$14,716.80' in page.locator('#metrics').inner_text()
  page.locator('[name=delay]').fill('2')
  assert '0 funded' in page.locator('.day').first.inner_text()
  page.locator('[name=reserve]').fill('250000')
  assert 'No invoices funded' in page.locator('#summary').inner_text()
  with page.expect_download() as e:page.locator('#csv').click()
  assert Path(e.value.path()).read_text().splitlines()[1].startswith('1,0,0,0,')
  page.get_by_role('button',name='Restore baseline').click()
  page.wait_for_function("document.querySelector('#summary').innerText.startsWith('Baseline')")
  assert '$14,716.80' in page.locator('#metrics').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  page.close()
print('Chromium 320/390/1440: baseline, delay, reserve+delay, CSV, reset and overflow passed')
