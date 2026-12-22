"""pageshot.py URL OUTPREFIX WIDTH HEIGHT [full] : opens the page as a visitor would (no special flags), scrolls through it, and photographs each part."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys
from playwright.sync_api import sync_playwright
url,out,w,h=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); ids=sys.argv[5].split(',') if len(sys.argv)>5 else ['top','mess','paint','tongues','heap','guide','rock']
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1,has_touch=w<600,is_mobile=w<600); er=[]
    pg.on('console',lambda m:er.append(m.type+': '+m.text) if m.type in('error','warning') else None); pg.on('pageerror',lambda e:er.append('PAGE '+str(e))); pg.goto(url); pg.wait_for_timeout(2500)
    for i in ids:
        pg.evaluate("i=>{document.documentElement.style.scrollBehavior='auto';document.getElementById(i).scrollIntoView()}",i); pg.wait_for_timeout(1800); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(700); pg.screenshot(path=f'{out}-{i}.png')
        print(i,pg.evaluate("i=>{const r=document.getElementById(i).getBoundingClientRect();return [r.width,r.height,document.documentElement.scrollWidth]}",i))
    print(er[:12]); b.close()
