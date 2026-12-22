"""savetest.py [OUTFOLDER] - presses "Save as a picture" in three browsers, with gradient and with flat colors, and keeps what comes out."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys,os
from playwright.sync_api import sync_playwright
P='file:///home/claude/w/page/'; OUT=(sys.argv[1] if len(sys.argv)>1 else '/tmp/saved')+'/'; os.makedirs(OUT,exist_ok=True)
with sync_playwright() as p:
    for eng in ('chromium','webkit','firefox'):
        b=getattr(p,eng).launch()
        for f in ('index.html','index.html?flat','pocket.html?flat'):
            pg=b.new_context(viewport={'width':760,'height':900},accept_downloads=True).new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:200])); pg.on('console',lambda m:er.append(m.text[:200]) if m.type in('error','warning') else None)
            pg.goto(P+f); pg.wait_for_timeout(2500); pg.evaluate("document.getElementById('mess').scrollIntoView()"); pg.fill('#stage','Raccoons quilt 🦝🃏'); pg.locator('#palpick label',has_text='Mix').click(); pg.wait_for_timeout(1500)
            with pg.expect_download(timeout=60000) as d: pg.click('#save')
            n=f"{eng}-{f.split('.')[0]}-{'flat' if 'flat' in f else 'gradient'}."+d.value.suggested_filename.split('.')[-1]; d.value.save_as(OUT+n); pg.wait_for_timeout(700); print(n,os.path.getsize(OUT+n),er[:3]); pg.close()
        b.close()
