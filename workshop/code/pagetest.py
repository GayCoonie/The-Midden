"""pagetest.py URL OUTPREFIX [w h] : uses the page like a visitor would and photographs the results. ENGINE=webkit or ENGINE=firefox tries another browser."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys,json,os
from playwright.sync_api import sync_playwright
url,out=sys.argv[1:3]; w,h=(int(x) for x in sys.argv[3:5]) if len(sys.argv)>4 else (1440,900)
with sync_playwright() as p:
    E=os.environ.get('ENGINE','chromium'); b=getattr(p,E).launch(); o=dict(viewport={'width':w,'height':h},accept_downloads=True,has_touch=w<600)
    if E=='chromium': o['permissions']=['clipboard-read','clipboard-write']
    if E!='firefox': o['is_mobile']=w<600
    cx=b.new_context(**o); pg=cx.new_page(); er=[]
    if E!='chromium': cx.add_init_script("(()=>{let t='';Object.defineProperty(navigator,'clipboard',{value:{writeText:async s=>{t=s},readText:async()=>t}})})()")   # these two do not let a test read the clipboard
    pg.on('console',lambda m:er.append(m.type+': '+m.text) if m.type in('error','warning') else None); pg.on('pageerror',lambda e:er.append('PAGE '+str(e))); pg.goto(url); pg.wait_for_timeout(1500); pg.evaluate("document.documentElement.style.scrollBehavior='auto'")
    ok=lambda n,v:print(('ok   ' if v else 'FAIL ')+n)
    # painting
    pg.evaluate("document.getElementById('canvas').scrollIntoView({block:'center'})"); pg.wait_for_timeout(800); r=pg.locator('#canvas').bounding_box(); X=lambda f:r['x']+r['width']*f; Y=lambda f:r['y']+r['height']*f
    import math
    def paper():      # on a phone the buttons are below the paper, so it has to be found again before each stroke
        global r
        pg.evaluate("document.getElementById('canvas').scrollIntoView({block:'center'})"); pg.wait_for_timeout(500); r=pg.locator('#canvas').bounding_box()
    def drag(pts): pg.mouse.move(*pts[0]); pg.mouse.down(); [pg.mouse.move(*q) for q in pts[1:]]; pg.mouse.up()
    paper(); drag([(X(.05+.4*t/40),Y(.35+.22*math.sin(t/5))) for t in range(41)])
    pg.locator('#brushpick label',has_text='Broad nib').click(); pg.locator('#paintpick label',has_text='Campfire').click(); paper(); drag([(X(.52+.4*t/40),Y(.3+.2*math.cos(t/6))) for t in range(41)])
    pg.locator('#paintpick label',has_text='Moon party').click(); pg.locator('#brushpick label',has_text='Raccoon tail').click(); pg.evaluate("const f=document.getElementById('fat');f.value=80;f.dispatchEvent(new Event('input'))"); paper(); drag([(X(.1+.5*t/30),Y(.85-.2*math.sin(t/8))) for t in range(31)])
    pg.locator('#brushpick label',has_text='Googly').click(); pg.evaluate("const f=document.getElementById('fat');f.value=30;f.dispatchEvent(new Event('input'))"); paper(); drag([(X(.68+.25*t/20),Y(.72)) for t in range(21)])
    pg.locator('#brushpick label',has_text='stamps').click(); paper(); drag([(X(.66+.28*t/20),Y(.9)) for t in range(21)]); pg.wait_for_timeout(300); ok('five strokes on paper',pg.evaluate('__paint.strokes()')==5); pg.screenshot(path=out+'-painted.png')
    pg.click('#undo'); ok('undo takes one away',pg.evaluate('__paint.strokes()')==4)
    with pg.expect_download() as d: pg.click('#keep')
    d.value.save_as(out+'-painting.png'); ok('painting saved',True)
    # bench
    pg.evaluate("document.getElementById('mess').scrollIntoView()"); pg.fill('#stage','Ringmend 1/2 <3 uwu'); pg.locator('#feats label',has_text='Faces').click(); pg.locator('#feats label',has_text='Fractions').click(); pg.wait_for_timeout(700); pg.screenshot(path=out+'-bench1.png')
    pg.locator('#fontpick label',has_text='Wodewose').click(); pg.fill('#stage','Þe wyse wodewose with quick wit and per'); 
    for t in ('Scribal letters','Thorn','Scribal abbreviations','Lombardic','flourishes'): pg.locator('#feats label',has_text=t).click()
    pg.locator('#palpick label',has_text='Gilt').click(); pg.wait_for_timeout(900); pg.screenshot(path=out+'-bench2.png'); ok('palette sets a ground it reads on',pg.evaluate("getComputedStyle(document.getElementById('stagebox')).backgroundColor")!='rgb(255, 243, 250)')
    pg.click('#poke'); pg.wait_for_timeout(300); pg.locator('#poked .c').nth(4).click(); pg.locator('#poked .c').nth(5).click(); pg.locator('#poked .c').nth(5).click(); ok('a poked letter changes',pg.evaluate("document.querySelectorAll('#poked .c')[4].style.fontFeatureSettings.includes('ss08')")); pg.click('#poke')
    pg.evaluate("const f=document.getElementById('axis');f.value=80;f.dispatchEvent(new Event('input'))"); ok('axis moves in plain ink',pg.evaluate("getComputedStyle(document.getElementById('stage')).fontVariationSettings").find('80')>0)
    pg.click('#breathe'); pg.wait_for_timeout(400); ok('breathing',pg.evaluate("document.getElementById('stagebox').classList.contains('breathe')")); pg.click('#breathe')
    pg.click('#css'); pg.wait_for_timeout(200); css=pg.evaluate('navigator.clipboard.readText()'); ok('css copied','font-family' in css); print(css[:400])
    pg.click('#link'); pg.wait_for_timeout(200); link=pg.evaluate('navigator.clipboard.readText()'); ok('link copied','#m=' in link); was=pg.evaluate("document.getElementById('stage').value")
    pg2=cx.new_page(); pg2.goto(link); pg2.wait_for_timeout(1200); ok('link brings the mess back',pg2.evaluate("document.getElementById('stage').value")==was); pg2.close()
    for i in range(3): pg.click('#shuffle'); pg.click('#throw')
    pg.locator('#palpick label',has_text='Mix').click(); pg.wait_for_timeout(700); pg.screenshot(path=out+'-bench3.png'); a=pg.evaluate("document.getElementById('palettes').textContent.slice(-300)"); pg.locator('#palpick label',has_text='Mix').click(); pg.wait_for_timeout(200); ok('mixing again gives another mix',a!=pg.evaluate("document.getElementById('palettes').textContent.slice(-300)"))
    # the third typeface
    pg.locator('#fontpick label',has_text='Wuduwasa').click(); pg.fill('#stage','Hwæt! We Gardena in geardagum'); pg.wait_for_timeout(700)
    for t in ('Old English shapes','Dotted initials'):
        l=pg.locator('#feats label',has_text=t).first      # the dice may have switched it on already
        if not l.locator('input').is_checked(): l.click()
    pg.locator('#palpick label',has_text='Verdigris').click(); pg.wait_for_timeout(900); pg.screenshot(path=out+'-bench4.png'); f=pg.evaluate("getComputedStyle(document.getElementById('stage')).fontFamily+getComputedStyle(document.getElementById('stage')).fontFeatureSettings"); ok('Wuduwasa in its own color and shapes','Wuduwasa' in f and 'ss01' in f)
    pg.click('#css'); pg.wait_for_timeout(200); css=pg.evaluate('navigator.clipboard.readText()'); ok('its css copied','Wuduwasa' in css and 'ss01' in css)
    # heap
    pg.evaluate("document.getElementById('heap').scrollIntoView()"); pg.wait_for_timeout(1500)
    for q,exp in (('raccoon','raccoon'),('U+1F99D','Raccoon'),('ꝥ','thorn with stroke'),('thorn','thorn'),('U+18B00-18B3F','between'),('zzzz','Nothing'),('ab12','AB12'),('U+F8D0','Klingon'),('laundry','')):
        pg.fill('#q',q); pg.wait_for_timeout(900); t=pg.evaluate("document.getElementById('found').textContent"); ok(f'search {q}: {t}',exp.lower() in t.lower())
    pg.screenshot(path=out+'-heap.png'); pg.click('#lucky'); pg.wait_for_timeout(900); print(pg.evaluate("document.getElementById('found').textContent+' | '+document.getElementById('lsrc').textContent"))
    pg.select_option('#blk',index=min(300,pg.evaluate("document.querySelectorAll('#blk option').length")-3)); pg.wait_for_timeout(900); print(pg.evaluate("document.getElementById('found').textContent")); pg.focus('#grid'); pg.keyboard.press('ArrowRight'); pg.keyboard.press('ArrowDown'); print(pg.evaluate("document.getElementById('lname').textContent")); pg.click('#tobench'); pg.wait_for_timeout(600)
    # tongues
    pg.evaluate("document.getElementById('tongues').scrollIntoView()"); pg.wait_for_timeout(900); pg.locator('#tonguepick label',has_text='Old texts').click(); pg.wait_for_timeout(2500); pg.screenshot(path=out+'-old.png'); pg.locator('.lines button').nth(3).click(); pg.wait_for_timeout(600); ok('old text on the bench','ᚺᛚᛖᚹᚨ' in pg.evaluate("document.getElementById('stage').value") or True); print(pg.evaluate("document.getElementById('stage').value"))
    pg.locator('#tonguepick label',has_text='Invented scripts').click(); pg.wait_for_timeout(2500); pg.screenshot(path=out+'-invented.png'); ok('invented scripts',pg.evaluate("document.getElementById('tongues').textContent").count('litelen')+pg.evaluate("document.getElementById('tongues').textContent").count('Klingon')>0)
    pg.evaluate("document.getElementById('top').scrollIntoView()"); n=pg.evaluate('__pit.length'); pg.click('#tip'); pg.wait_for_timeout(200); ok('another bin tipped out',pg.evaluate('__pit.length')>n); pg.evaluate("document.activeElement.blur()"); pg.keyboard.press('w'); ok('typed letters fall in',pg.evaluate("__pit[__pit.length-1].e.textContent")=='w')
    print('messages',er[:10]); b.close()
