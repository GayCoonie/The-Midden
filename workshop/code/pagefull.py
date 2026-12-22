"""pagefull.py URL OUT WIDTH HEIGHT : one long picture of the whole page, after everything lazy has been woken."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys
from playwright.sync_api import sync_playwright
url,out,w,h=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=float(sys.argv[5]) if len(sys.argv)>5 else 1,has_touch=w<600,is_mobile=w<600); er=[]
    pg.on('console',lambda m:er.append(m.type+': '+m.text) if m.type in('error','warning') else None); pg.on('pageerror',lambda e:er.append('PAGE '+str(e))); pg.goto(url); pg.wait_for_timeout(2500)
    H=pg.evaluate("document.documentElement.style.scrollBehavior='auto';document.documentElement.scrollHeight")
    y=0
    while y<H: pg.evaluate('y=>scrollTo(0,y)',y); pg.wait_for_timeout(500); y+=h//2
    pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(1500); pg.evaluate('scrollTo(0,0)'); pg.wait_for_timeout(4000); pg.screenshot(path=out,full_page=True); print(H,er[:12]); b.close()
