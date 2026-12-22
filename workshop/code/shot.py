import sys,asyncio
from playwright.sync_api import sync_playwright
def shot(url,out,w=1400,h=1250,wait=800,full=False,scale=1):
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--allow-file-access-from-files']); pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=scale); er=[]; pg.on('console',lambda m:er.append(m.text) if m.type in('error','warning') else None); pg.on('pageerror',lambda e:er.append(str(e))); pg.goto(url); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(wait); pg.screenshot(path=out,full_page=full); print(er[:5]); b.close()
if __name__=='__main__': shot(sys.argv[1],sys.argv[2],*(int(x) for x in sys.argv[3:5]))
