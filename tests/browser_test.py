from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]/'site'
# In-memory HTML assembly only for testing, because sandbox blocks navigation.
html=(root/'index.html').read_text().replace('<link rel="stylesheet" href="style.css">','<style>'+(root/'style.css').read_text()+'</style>').replace('<script defer src="config.js"></script>','').replace('<script defer src="app.js"></script>','').replace('</body>','<script>'+(root/'config.js').read_text()+'</script><script>'+(root/'app.js').read_text()+'</script></body>')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=b.new_page(accept_downloads=True,viewport={'width':1280,'height':800}); errors=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content(html);page.get_by_role('heading',name='Volvamos a abrazarnos.').wait_for(); print('PASS inicio')
 page.screenshot(path='/mnt/data/HUMANS_preview.png',full_page=True)
 page.evaluate('huella()');page.get_by_role('heading',name='Mi HUELLA HUMAN').wait_for();page.get_by_label('Solidaridad',exact=True).check();assert 'Solidaridad' in page.locator('#preview svg').get_attribute('aria-label');print('PASS huella interactiva')
 for kind in ['SVG','PNG']:
  with page.expect_download() as dl:page.get_by_role('button',name='Descargar '+kind).click()
  data=Path(dl.value.path()).read_bytes();assert data.startswith(b'\x89PNG' if kind=='PNG' else b'<svg');print('PASS descarga '+kind)
 page.evaluate('account()');assert page.locator('.banner').is_visible();print('PASS aviso backend')
 page.locator('#sound').click();assert page.locator('#sound').get_attribute('aria-pressed')=='true';page.locator('#sound').click();assert page.locator('#sound').get_attribute('aria-pressed')=='false';print('PASS controles audio')
 page.set_viewport_size({'width':390,'height':844});page.evaluate('huella()');assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');print('PASS móvil sin desbordamiento')
 assert not errors,errors;print('PASS sin errores JavaScript no capturados')
 b.close()
