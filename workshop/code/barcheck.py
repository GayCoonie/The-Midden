"""barcheck.py FILE... : opens a page with real, visible scrollbars (Windows and many Macs show them) and lists anything that scrolls sideways or sticks out of the window.
The other page tests run in a browser that hides scrollbars, so they cannot see this kind of fault."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys
from playwright.sync_api import sync_playwright
JS='''()=>{const o=[];const d=document.documentElement,W=d.clientWidth;
for(const e of document.querySelectorAll('body *')){const s=getComputedStyle(e);if(/(auto|scroll)/.test(s.overflowX)&&e.scrollWidth>e.clientWidth+1)o.push((e.id?'#'+e.id:e.className||e.tagName)+' '+e.scrollWidth+'>'+e.clientWidth);}
return {win:innerWidth,client:W,page:d.scrollWidth,sideways:o}}'''
bad=0
with sync_playwright() as p:
    b=p.chromium.launch(ignore_default_args=['--hide-scrollbars'])
    for f in sys.argv[1:]:
        for w,h in ((1440,900),(1200,800),(820,1100),(390,844)):
            pg=b.new_page(viewport={'width':w,'height':h}); pg.goto('file://'+f); pg.wait_for_timeout(1200); pg.evaluate("document.documentElement.style.scrollBehavior='auto'")
            H=pg.evaluate('document.documentElement.scrollHeight'); y=0
            while y<H: pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(120); y+=h
            pg.evaluate("document.getElementById('heap').scrollIntoView()"); pg.wait_for_timeout(1500); r=pg.evaluate(JS); g=pg.evaluate("(()=>{const g=document.getElementById('grid');return [g.offsetWidth-g.clientWidth-2*parseFloat(getComputedStyle(g).borderLeftWidth),g.scrollWidth,g.clientWidth]})()")
            fault=bool(r['sideways']) or r['page']>r['client']; bad+=fault; print('FAIL' if fault else 'ok  ',f.split('/')[-1],w,'x',h,r,'heap scrollbar %d px'%g[0]); pg.close()
    b.close()
sys.exit(bad>0)
