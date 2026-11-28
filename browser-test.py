from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
 errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
 from pathlib import Path
 html=Path(__file__).with_name('index.html').read_text()
 stub="<script>Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]||null},setItem(k,v){this.data[k]=String(v)}}});</script>"
 page.set_content(html.replace('<script>',stub+'<script>',1),wait_until='domcontentloaded',timeout=10000)
 page.evaluate("localStorage.setItem('nutrixGeminiUrl','https://test.workers.dev/scan');localStorage.setItem('nutrixGeminiToken','A'.repeat(64));")
 page.evaluate('openMealSheet(null)')
 page.evaluate("showHybrid({items:[{name:'Ei, roh',grams:55,low:45,high:65}]})")
 assert page.locator('#resultHeader').inner_text().find('79 kcal')>=0
 assert page.get_by_role('button',name='Zum Tagebuch hinzufügen').is_enabled()
 page.locator('#hybridReview input[type=number]').fill('100');page.locator('#hybridReview input[type=number]').press('Tab')
 assert '143 kcal' in page.locator('#resultHeader').inner_text()
 page.screenshot(path='/tmp/nutrix-result.png')
 page.get_by_role('button',name='Zum Tagebuch hinzufügen').click()
 assert page.evaluate('state.entries.length')==1
 page.evaluate('openMealSheet(null);showHybrid({items:[{name:"Unbekannt",grams:50,low:40,high:60}]})')
 assert page.get_by_role('button',name='Zum Tagebuch hinzufügen').is_disabled()
 page.evaluate("window.fetch=async()=>({ok:true,json:async()=>({products:[{code:'4006381333931',product_name:'Testprodukt',nutriments:{'energy-kcal_100g':100,proteins_100g:10,carbohydrates_100g:10,fat_100g:2}}]})})")
 page.get_by_role('button',name='Online suchen').click()
 page.get_by_role('button',name='Testprodukt · 100 kcal / 100 g').click()
 assert page.get_by_role('button',name='Zum Tagebuch hinzufügen').is_enabled()
 assert '50 kcal' in page.locator('#resultHeader').inner_text()
 page.evaluate("document.querySelector('dialog').close()")
 page.wait_for_timeout(100)
 page.evaluate("go('settings');openAISettings(null)")
 assert page.locator('#geminiToken').is_visible()
 page.evaluate("document.querySelector('dialog').close()")
 page.wait_for_timeout(100)
 page.evaluate("go('add');Object.defineProperty(window,'BarcodeDetector',{value:undefined,configurable:true});scan()")
 page.wait_for_timeout(1000)
 assert page.get_by_role('button',name='Barcode fotografieren').is_visible()
 # Feed a clean, synthetic EAN-13 raster to the real photo input.
 from PIL import Image,ImageDraw
 L=['0001101','0011001','0010011','0111101','0100011','0110001','0101111','0111011','0110111','0001011']
 R=[''.join('1' if c=='0' else '0' for c in x) for x in L]
 G=[x[::-1] for x in R]
 code='4006381333931';parity='LGLLGG'
 bits='0000000000'+'101'+''.join((L if t=='L' else G)[int(d)] for d,t in zip(code[1:7],parity))+'01010'+''.join(R[int(d)] for d in code[7:])+'101'+'0000000000'
 im=Image.new('RGB',(len(bits)*5,220),'white');draw=ImageDraw.Draw(im)
 for i,c in enumerate(bits):
  if c=='1':draw.rectangle((i*5,25,i*5+4,195),fill='black')
 im.save('/tmp/nutrix-barcode.png')
 page.evaluate("window.fetch=async()=>({ok:true,json:async()=>({product:{code:'4006381333931',product_name:'Barcode-Testprodukt',nutriments:{'energy-kcal_100g':100,proteins_100g:10,carbohydrates_100g:10,fat_100g:2}}})})")
 page.locator('#barcodePhoto').set_input_files('/tmp/nutrix-barcode.png')
 page.wait_for_function("document.querySelector('#barcode').value==='4006381333931'")
 assert 'Barcode-Testprodukt' in page.locator('#onlineResults').inner_text()
 assert not errors,errors
 print('PASS Chromium mobile viewport: results, amount edit, save, unresolved ingredient lock, profile config, barcode fallback; no JS exceptions')
 b.close()
