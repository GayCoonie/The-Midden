"""fontsused.py URL - asks Chromium which font files it really used for every sample text of the playground. Anything but our own is a fault."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys
from playwright.sync_api import sync_playwright
import json
_s=open('/home/claude/w/page/data.js',encoding='utf8').read(); D=json.loads(_s[_s.index('window.MIDDEN=')+14:_s.index('window.MIDDEN_Z')].rstrip().rstrip(';'))
import re
_j=open('/home/claude/w/page/src/page.js',encoding='utf8').read(); PH=re.findall(r"\['[RWI]', '((?:[^'\\\\]|\\\\.)*)'",_j)
T=[r[2] for k in ('raccoon','old','autonyms','invented') for r in D[k]]+PH
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files'] if len(sys.argv)>2 else []); pg=b.new_page(viewport={'width':1200,'height':900}); er=[]; pg.on('console',lambda m:er.append(m.text) if m.type in('error','warning') else None); pg.goto(sys.argv[1]); pg.wait_for_timeout(1500)
    pg.evaluate("""T=>{const d=document.createElement('div');d.id='zz';for(const f of ['Ringmend','Wodewose','Wuduwasa'])for(const t of T){const e=document.createElement('p');e.style.cssText='font:20px "'+f+'"';e.textContent=t;e.className='zz';d.append(e)}document.body.prepend(d)}""",T)
    for _ in range(12): pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(700)
    c=pg.context.new_cdp_session(pg); c.send('DOM.enable'); c.send('CSS.enable'); root=c.send('DOM.getDocument',{'depth':0})['root']['nodeId']; ids=c.send('DOM.querySelectorAll',{'nodeId':root,'selector':'.zz'})['nodeIds']; bad=0
    for i,n in enumerate(ids):
        f=c.send('CSS.getPlatformFontsForNode',{'nodeId':n})['fonts']; ok=all(x['isCustomFont'] for x in f); bad+=not ok; print('ok  ' if ok else 'BAD ',['Ringmend','Wodewose','Wuduwasa'][i//len(T)],T[i%len(T)],[(x['familyName'],x['isCustomFont'],x['glyphCount']) for x in f] if not ok else '')
    pg.screenshot(path='/tmp/pg/plat.png',clip={'x':0,'y':0,'width':700,'height':900}); print('bad',bad,er[:4]); b.close()
