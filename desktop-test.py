from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in [390,768,1440,1920]:
  page=b.new_page(viewport={'width':w,'height':900});page.set_content(Path(__file__).with_name('index.html').read_text(),wait_until='domcontentloaded');r=page.locator('#nav').bounding_box();assert abs(r['x']+r['width']/2-w/2)<2,(w,r);page.close()
 print('PASS navigation centered at 390, 768, 1440, 1920 px')
 b.close()
