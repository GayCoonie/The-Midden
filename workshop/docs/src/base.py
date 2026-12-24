"""base.py - page furniture shared by the manuals, the specimens and the making-of book. Pages are HTML, printed to PDF by Chrome with the fonts themselves."""
import html,os,subprocess,sys,json,re
F='/home/claude/w/fonts/'; OUT='/home/claude/w/docs/'
def samples():
    """the texts of the playground: old writings, the raccoon in forty languages, what languages call themselves"""
    s=open('/home/claude/w/page/data.js',encoding='utf8').read(); return json.loads(s[s.index('window.MIDDEN=')+14:s.index('window.MIDDEN_Z')].rstrip().rstrip(';'))
def faces():
    o=[]
    for k,fam in (('W','Wodewose'),('I','Wuduwasa'),('R','Ringmend')):
        for s,f in (('v','-Variable'),('c','-Color'),('m','-Regular'),('o','Old-Regular'),('a','HanA-Regular'),('b','HanB-Regular'),('k','HanC-Regular'),('s','Signs-Regular'),('d','Duployan-Regular'),('h','Scholar-Regular'),('e','Code-Regular')): o.append("@font-face{font-family:%s%s;src:url('file://%s%s%s.ttf')}"%(k,s,F,fam,f))
        for i in range(6): o.append('@font-palette-values --%s%d{font-family:%sc;base-palette:%d}'%(k.lower(),i,k,i))
    return '\n'.join(o)
STACK={k:','.join(k+s for s in 'vmoabksd') for k in 'WIR'}
CSS='''*{box-sizing:border-box}html,body{margin:0;padding:0}
body{font:11.4pt/1.46 %(R)s;font-variation-settings:"MEND" 100;-webkit-print-color-adjust:exact;print-color-adjust:exact;font-synthesis:none;font-kerning:normal}
.pg{position:relative;width:148mm;height:210mm;padding:12mm 12mm 13mm;overflow:hidden;contain:strict;break-after:page;background:var(--bg);color:var(--fg)}
.pg>.no{position:absolute;right:12mm;bottom:6mm;font-size:9pt}
.w{font-family:%(W)s;font-variation-settings:"BLED" 0}.r{font-family:%(R)s;font-variation-settings:"MEND" 0}
.i{font-family:%(I)s;font-variation-settings:"BLED" 0}.wc{font-family:Wc,%(W)s}.ic{font-family:Ic,%(I)s}.rc{font-family:Rc,%(R)s}
h1,h2,h3{font-weight:400;margin:0;line-height:1.02}h1{font-size:44pt;margin:0 0 5mm -1mm}h2{font-size:23pt;margin:4mm 0 1.5mm}h3{font-size:15pt;margin:3mm 0 1mm}
p{margin:0 0 2.6mm}ul{margin:0 0 3mm;padding:0 0 0 5mm}li{margin:0 0 1.2mm}
.big{font-size:30pt;line-height:1.14}.huge{font-size:60pt;line-height:1.02}.mid{font-size:20pt;line-height:1.2}.small{font-size:9.6pt;line-height:1.42}
code,.tag{font-family:%(R)s;font-variation-settings:"MEND" 100;background:var(--chip,#0002);border-radius:2.4mm 1.4mm 2.6mm 1.6mm;padding:.1em .4em .16em;white-space:nowrap}
pre{font:9.4pt/1.42 %(R)s;font-variation-settings:"MEND" 100;background:#1d1129;color:#ece6ff;border-radius:4mm 2.5mm 5mm 3mm;padding:3mm 4mm;margin:1mm 0 3mm;white-space:pre-wrap}
table{border-collapse:collapse;width:100%%;font-size:10pt;line-height:1.32}td,th{text-align:left;vertical-align:top;padding:1.1mm 2.4mm 1.3mm 0;font-weight:400;border-top:.5mm solid currentColor}th{border:0;font-size:9.6pt}
td.n,th.n{text-align:right;white-space:nowrap}
.pair{display:grid;grid-template-columns:1fr;gap:0}.was{opacity:.55}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:3mm 6mm}
.fill{position:absolute;inset:0;overflow:hidden;z-index:0;color:var(--wall);line-height:1;word-break:break-all}.fill+*{position:relative}.pg>*{position:relative}.pg>.fill,.pg>.no,.pg>.abs,.pg>.heap{position:absolute}
.heap{left:0;right:0;bottom:0;z-index:0}.heap span{position:absolute;line-height:1;transform-origin:50%% 80%%}.pg>.no{z-index:3;background:var(--bg);border-radius:4mm 3mm 5mm 3mm;padding:.6mm 2.4mm 1mm;bottom:5mm;right:9mm}
'''%STACK
THEME={'ox':('#5b0f1f','#fff1e0','#6b1628'),'parch':('#f6e6c4','#22140c','#eedab0'),'moss':('#12382b','#f0ffe6','#174536'),'night':('#262a86','#ece6ff','#30359b'),'ink':('#1d1129','#ece6ff','#291a39'),'pink':('#ff8cc3','#1d1129','#f87db7'),'milk':('#ece6ff','#1d1129','#ded6fb'),'gilt':('#f4b53a','#1d1129','#eba722'),'slime':('#d9f99d','#0b2a14','#cbef8a'),'rubric':('#b8163a','#fff1e6','#c42445'),'plum':('#5b2a86','#fff0ff','#673595'),'mint':('#9ff0d0','#0b2a2a','#8de3c1')}
def pg(theme,body,style='',wall='',wallfont='w',wsize='40mm'):
    b,f,w=THEME[theme]; fill=''
    if wall:
        L=[c for c in wall if c.strip()]; n=int(148*210/(float(wsize[:-2])**2*.62))+6; fill='<div class="fill %s" style="font-size:%s;margin:-6mm -9mm;transform:rotate(-6deg)">%s</div>'%(wallfont,wsize,' '.join(L[(i*7+i//len(L))%len(L)] for i in range(n)))
    return '<section class="pg" data-theme="'+theme+'" style="--bg:%s;--fg:%s;--wall:%s;%s">%s%s</section>'%(b,f,w,style,fill,body)
def number(pages): return [p if i==0 or 'data-bare' in p else p.replace('</section>','<div class="no">%d</div></section>'%(i+1)) for i,p in enumerate(pages)]
HEAP={'W':('Wc','🌲🍄🌿🦉🌳🍂🐌🌲🪨🦇🕯🍄🦔🌾🪵🗝🐺🍃🐸🦌','w',{'ox':[3],'parch':[2,0,1,5],'moss':[3,4],'milk':[2,0,1],'gilt':[1,2,0],'rubric':[3],'ink':[4,3],'night':[4,3],'pink':[2,0],'slime':[2,1],'plum':[3,4],'mint':[2,1]}),
 'I':('Ic','🪿📖🐈🕯🦢🌾🐑🪶🐟🔔🌿🐝🦡🍞🪵🦆🐁🧀🐇🦉','i',{'ox':[3],'parch':[0,1,2],'moss':[3],'milk':[0,1,4],'gilt':[0,1,4],'rubric':[3],'ink':[3,5],'night':[3,5],'pink':[0,4],'slime':[2,0],'plum':[3,5],'mint':[2,0]}),
 'R':('Rc','🗑🥫🦴🍕👢🧸🐟🍌🥡🧦🪣📼🎃🔑🍩🦷🐚🎲🧤☎','r',{'night':[1,2,5],'pink':[3,4,0],'milk':[1,3,4],'gilt':[3,1,0],'slime':[1,3,4],'ink':[1,2,5],'plum':[2,5,1],'mint':[3,1,4],'moss':[5,2,1],'ox':[2,1],'parch':[1,3],'rubric':[2,5]})}
JS='''<script>document.fonts.ready.then(()=>{let k=0;const rnd=()=>{k=(k*16807+11)%2147483647;return k/2147483647};k=SEED;for(const s of document.querySelectorAll('.pg:not([data-bare])')){const r=s.getBoundingClientRect();let m=0;for(const e of s.querySelectorAll('*')){if(e.closest('.fill,.abs,.no,.heap'))continue;const q=e.getBoundingClientRect();if(q.height)m=Math.max(m,q.bottom-r.top)}const free=r.height-m-14;if(free<52)continue;const [fam,set,pre,pal]=HEAPS,L=[...set],P=pal[s.dataset.theme]||[0],top=Math.min(free,r.height*.31),d=document.createElement('div');d.className='heap';const put=(size,x,y,z)=>{const e=document.createElement('span');e.textContent=L[rnd()*L.length|0];e.style.cssText=`font-family:${fam};font-palette:--${pre}${P[rnd()*P.length|0]};font-size:${size}px;left:${x}px;bottom:${y}px;rotate:${(rnd()*34-17).toFixed(1)}deg;z-index:${z}`;d.append(e)};if(top>120){for(let x=-top*.25;x<r.width;x+=top*.62){const z=top*(.62+rnd()*.24);put(z,x+rnd()*12,-z*.16+rnd()*6,0)}}const b=Math.min(top*.62,r.height*.121);for(let x=-b*.3;x<r.width;x+=b*.66){const z=b*(.66+rnd()*.34);put(z,x+rnd()*8,-z*.2+rnd()*8,1)}s.append(d)}document.body.dataset.done=1})</script>'''
def doc(title,pages,extra='',heap='W'):
    f,g,p,m=HEAP[heap]; return page_html(title,pages,extra)+JS.replace('SEED',{'W':'7','I':'41'}.get(heap,'23')).replace('HEAPS',json.dumps([f,g,p,m],ensure_ascii=False))
def page_html(title,pages,extra=''): return '<!doctype html><html lang="en"><meta charset="utf-8"><title>%s</title><style>@page{size:148mm 210mm;margin:0}\n%s\n%s\n%s</style><body>%s'%(html.escape(title),faces(),CSS,extra,''.join(number(pages)))
PRINT='''import sys
from playwright.sync_api import sync_playwright
src,out,w,h=sys.argv[1:5]; shots=sys.argv[5] if len(sys.argv)>5 else ''
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']); pg=b.new_page(viewport={'width':1200,'height':1600},device_scale_factor=float(sys.argv[6]) if len(sys.argv)>6 else 1); er=[]
    pg.on('console',lambda m:er.append(m.text) if m.type in('error','warning') else None); pg.on('pageerror',lambda e:er.append(str(e))); pg.goto('file://'+src); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(2500); pg.evaluate('document.fonts.ready'); pg.wait_for_function('document.body.dataset.done')
    bad=pg.evaluate("""()=>[...document.querySelectorAll('.pg')].map((s,i)=>{const r=s.getBoundingClientRect();let m=0,x=0;for(const e of s.querySelectorAll('*')){if(e.closest('.fill,.abs,.no,.heap'))continue;const q=e.getBoundingClientRect();m=Math.max(m,q.bottom-r.top);x=Math.max(x,q.right-r.left)}return [i+1,Math.round(m),Math.round(r.height),Math.round(x),Math.round(r.width)]}).filter(a=>a[1]>a[2]-34||a[3]>a[4]-10)""")
    print('pages',pg.evaluate("document.querySelectorAll('.pg').length"),'over the edge [page,bottom,height,right,width]:',bad,er[:4])
    if shots:
        for i,s in enumerate(pg.query_selector_all('.pg'),1): s.screenshot(path=f'{shots}{i:02d}.png')
    if out!='-': pg.pdf(path=out,width=w,height=h,print_background=True,prefer_css_page_size=True)
    b.close()
'''
def build(name,title,pages,extra='',heap='W',size=('148mm','210mm'),shots='',scale='1'):
    src=OUT+'src/'+re.sub(r'\W+','-',name.lower())+'.html'; open(src,'w',encoding='utf8').write(doc(title,pages,extra,heap)); open('/tmp/print_%d.py'%os.getpid(),'w').write(PRINT)
    r=subprocess.run([sys.executable,'/tmp/print_%d.py'%os.getpid(),src,OUT+name+'.pdf' if shots!='only' else '-',*size]+([OUT+'src/shots/'+re.sub(r'\W+','-',name.lower())+'-',scale] if shots else []),capture_output=True,text=True); print(name,r.stdout.strip(),r.stderr[-600:],os.path.getsize(OUT+name+'.pdf') if os.path.exists(OUT+name+'.pdf') else '')
