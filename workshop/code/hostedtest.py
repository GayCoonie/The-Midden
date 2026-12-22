"""hostedtest.py - opens the playground from a small web server, the way a sandboxed viewer would, and saves a picture through the viewer. It serves up/artifact itself."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
from playwright.sync_api import sync_playwright
import threading,functools,http.server
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/w/up/artifact')); threading.Thread(target=srv.serve_forever,daemon=True).start(); PORT=srv.server_address[1]
with sync_playwright() as p:
    b=p.chromium.launch(); cx=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,device_scale_factor=2); pg=cx.new_page(); er=[]; got=[]
    pg.on('console',lambda m:er.append(m.text) if m.type in('error','warning') else None); pg.on('pageerror',lambda e:er.append(str(e))); pg.on('response',lambda r:got.append((r.url.rsplit('/',1)[-1],r.status)) if 'fonts/' in r.url else None)
    pg.add_init_script("window.claude={use:async n=>n==='downloads'?{save:async r=>{window.__saved=[r.filename,r.data.size,r.data.type];return{status:'saved'}}}:null}")
    pg.goto(f'http://127.0.0.1:{PORT}/index.html'); pg.wait_for_timeout(3500); print('first view loads',[g[0] for g in got])
    print('print hidden',pg.locator('#print').is_hidden(),'link hidden',pg.locator('#link').is_hidden())
    pg.locator('#save').scroll_into_view_if_needed(); pg.click('#save'); pg.wait_for_function('window.__saved',timeout=60000); print('saved through the host',pg.evaluate('window.__saved'))
    pg.evaluate("document.getElementById('heap').scrollIntoView()"); pg.wait_for_timeout(2500); print('after the heap',sorted({g[0] for g in got}),'errors',er); b.close()
