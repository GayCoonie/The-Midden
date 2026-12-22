"""fingertest.py - paints on the playground with a finger, at the size of a phone."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']); cx=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,device_scale_factor=2); pg=cx.new_page(); er=[]; pg.on('console',lambda m:er.append(m.text) if m.type in('error','warning') else None); pg.on('pageerror',lambda e:er.append(str(e)))
    pg.goto('file:///home/claude/w/page/index.html'); pg.wait_for_timeout(2500); pg.evaluate("document.documentElement.style.scrollBehavior='auto'; document.querySelector('#paint canvas').scrollIntoView({block:'center'})"); pg.wait_for_timeout(900)      # no smooth scrolling, or a slow machine measures the paper while it is still moving
    r=pg.evaluate("(()=>{const r=document.querySelector('#paint canvas').getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()"); print('canvas',r,'touch-action',pg.evaluate("getComputedStyle(document.querySelector('#paint canvas')).touchAction"))
    c=cx.new_cdp_session(pg); x,y,w,h=r
    def drag(pts):
        c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':pts[0][0],'y':pts[0][1]}]})
        for q in pts[1:]: c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':q[0],'y':q[1]}]}); pg.wait_for_timeout(12)
        c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
    import math
    sy=pg.evaluate('scrollY')
    for k in range(3): drag([(x+30+i*(w-60)/24,y+h*(.25+.22*k)+34*math.sin(i/3+k)) for i in range(25)]); pg.wait_for_timeout(200)
    print('strokes',pg.evaluate("__paint.strokes()"),'page moved',pg.evaluate('scrollY')-sy,er[:3])
    pg.wait_for_timeout(400); pg.screenshot(path='/tmp/ph-paint.png'); b.close()
