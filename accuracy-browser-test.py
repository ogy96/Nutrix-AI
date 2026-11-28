from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
 errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
 html=Path(__file__).with_name('index.html').read_text();stub="<script>Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]||null},setItem(k,v){this.data[k]=String(v)}}});</script>"
 page.set_content(html.replace('<script>',stub+'<script>',1),wait_until='domcontentloaded')
 page.evaluate("localStorage.setItem('nutrixGeminiUrl','https://test.workers.dev/scan');localStorage.setItem('nutrixGeminiToken','A'.repeat(64));openMealSheet(null)")
 page.evaluate('''window.fetch=async (url,opts)=>{let path=new URL(url||'https://test.workers.dev/noop').pathname;let response=path==='/scan'?{items:[{name:'Spaghetti, gegart',grams:500,low:450,high:550},{name:'Olivenöl',grams:15,low:5,high:40},{name:'Knoblauch',grams:15,low:5,high:20}]}:path==='/foods'?{foods:[]}:path==='/estimate-foods'?{foods:[{name:'Unbekanntes Gericht',k:160,p:5,c:26,f:4}]}:{products:[]};return {ok:true,json:async()=>response}}''')
 page.locator('#mealDescription').fill('500g garlic pasta');page.locator('#geminiScan').click();page.wait_for_selector('#resultSummary .big');assert '891 kcal' in page.locator('#resultSummary').inner_text();assert page.get_by_role('button',name='Zum Tagebuch hinzufügen').is_enabled();page.get_by_role('button',name='Zum Tagebuch hinzufügen').click();assert abs(page.evaluate('state.entries.reduce((a,r)=>a+r.grams,0)')-500)<1e-8
 page.evaluate('openMealSheet(null);window.fetch=async (url,opts)=>({ok:true,json:async()=>new URL(url).pathname==="/scan"?{items:[{name:"Unbekanntes Gericht",grams:100,low:80,high:120}]}:new URL(url).pathname==="/estimate-foods"?{foods:[{name:"Unbekanntes Gericht",k:160,p:5,c:26,f:4}]}: {foods:[],products:[]}})')
 page.locator('#mealDescription').fill('100 g Unbekanntes Gericht');page.locator('#geminiScan').click();page.wait_for_selector('#resultSummary .big');assert '160 kcal' in page.locator('#resultSummary').inner_text();assert 'KI-Schätzung' in page.locator('#hybridReview').inner_text();assert page.get_by_role('button',name='Zum Tagebuch hinzufügen').is_enabled();page.get_by_role('button',name='Zum Tagebuch hinzufügen').click();assert page.evaluate('state.entries.at(-1).food.source')=='KI-Schätzung';assert not errors,errors
 print('PASS mobile garlic pasta full scan + automatic fallback + source persisted');b.close()
