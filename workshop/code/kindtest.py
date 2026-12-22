"""kindtest.py [OUTPREFIX] [OLD_CHROMIUM] - does the page load the color fonts that the browser can draw?
OLD_CHROMIUM is the path of a chrome from before version 98 came out. It draws flat color fonts but no gradients, as Safari does. Playwright still offers one at https://cdn.playwright.dev/builds/chromium/939194/chromium-linux.zip"""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys
from playwright.sync_api import sync_playwright
P='file:///home/claude/w/page/'; OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/kind'; OLD=sys.argv[2] if len(sys.argv)>2 else None
C=[('chromium','chromium','','gradient',None),('chromium-flat','chromium','?flat','flat',None),('webkit','webkit','','gradient',None),('firefox','firefox','','gradient',None)]+([('old-chromium','chromium','','flat',OLD)] if OLD else [])
with sync_playwright() as p:
    for name,eng,q,want,exe in C:
        b=getattr(p,eng).launch(**({'executable_path':exe} if exe else {}))
        for f in ('index.html','pocket.html'):
            o=dict(viewport={'width':390,'height':844})
            if eng!='firefox': o.update(is_mobile=True,has_touch=True)
            pg=b.new_context(**o).new_page(); er=[]; pg.on('console',lambda m:er.append(m.text[:120]) if m.type in('error','warning') else None); pg.on('pageerror',lambda e:er.append('PAGE '+str(e)[:200])); pg.goto(P+f+q); k=pg.evaluate('MIDDEN_KIND'); pg.wait_for_timeout(4000)
            got=pg.evaluate("[...document.fonts].filter(f=>/Color/.test(f.family)).map(f=>f.status).join()"); fine=k==want and 'error' not in got and (not er or exe); print('ok  ' if fine else 'FAIL',name,b.version,f,k,'| color fonts',got,'| messages',er[:2]); pg.screenshot(path=f'{OUT}-{name}-{f[:-5]}.png'); pg.close()
        b.close()
