"""making.py - the book about how both faces were made, with figures drawn by the engine itself."""
import sys,json,math,re,html; sys.path.insert(0,'/home/claude/w/docs/src'); sys.path.insert(0,'/home/claude/w/code')
from base import *; import numpy as np
from skb import *; from store import skb as store,unpack,cmap,get
P={}
for l in open('/home/claude/w/code/params.sh'):
    m=re.match(r'(\w+)="(.*)"',l)
    if m: P[m[1]]=m[2]
def outline(g,t=0.0):
    d=[]; a=0; X=g.x+(g.dx*t if t and g.dx is not None else 0); Y=g.y+(g.dy*t if t and g.dy is not None else 0)
    for e in g.ends:
        e=int(e); n=e-a+1; q=[(float(X[i]),-float(Y[i]),int(g.on[i])) for i in range(a,e+1)]; a=e+1
        if n<2: continue
        f=[]
        for i,(x,y,o) in enumerate(q):
            x2,y2,o2=q[(i+1)%n]; f.append((x,y,o))
            if not o and not o2: f.append(((x+x2)/2,(y+y2)/2,1))
        s=next(i for i,v in enumerate(f) if v[2]); f=f[s:]+f[:s]+[f[s]]; s='M%.0f %.0f'%f[0][:2]; i=1
        while i<len(f):
            if f[i][2]: s+='L%.0f %.0f'%f[i][:2]; i+=1
            else: s+='Q%.0f %.0f %.0f %.0f'%(*f[i][:2],*f[i+1][:2]); i+=2
        d.append(s+'Z')
    return ''.join(d)
def pathline(ss,col='#e3174a',w=13):
    o=''
    for q in ss:
        if q.kind==1: o+='<circle cx="%.0f" cy="%.0f" r="%.0f" fill="none" stroke="%s" stroke-width="%d"/>'%(q.p[0][0],-q.p[0][1],max(8,q.p[0][2]*.7),col,w); continue
        pts=[(x,-y) for x,y,_ in q.p]; pts=pts+[pts[0]] if q.fl&CLOSED else pts
        o+='<polyline points="%s" fill="none" stroke="%s" stroke-width="%d" stroke-linecap="round" stroke-linejoin="round"/>'%(' '.join('%.0f,%.0f'%p for p in pts),col,w)
        o+='<circle cx="%.0f" cy="%.0f" r="%d" fill="%s"/>'%(pts[0][0],pts[0][1],w*1.5,col)
    return o
def svg(inner,x0=-20,x1=1020,y0=-300,y1=980,mm=34,style=''): return '<svg viewBox="%d %d %d %d" style="height:%.1fmm;display:block;overflow:visible;%s" fill="currentColor">%s</svg>'%(x0,-y1,x1-x0,y1-y0,mm,style,inner)
def ink(st,rec,par): return run(st,rec,par,'/tmp/mk%s'%st)
def row(cells,cap=None,gap='3mm'): return '<div style="display:flex;gap:%s;justify-content:space-between;align-items:flex-end;margin:2mm 0 1mm">%s</div>'%(gap,''.join('<div style="text-align:center">%s<div class="small">%s</div></div>'%c for c in cells))
def ch(c,where=None):
    c=ord(c); 
    if where: adv,ss=unpack(store(where)[c]); return adv,ss
    return get(c)
def fig_two():
    o=''; L=[('देख'[0],None,'SCR'),('熊','han','HAN'),('🦝','NotoEmoji','SYM')]
    for c,w,p in L:
        adv,ss=get(ord(c),w) if w=='NotoEmoji' else ch(c,w); rec=[pack(1,ss,adv)]; a=max(adv,600); W_=ink('W',rec,P[p+'W'])[1]; R_=ink('R',rec,P[p+'R'])[1]
        o+=row([(svg(pathline(ss,w=9 if p!='SCR' else 13),0,a,mm=26),'the pen path'),(svg('<path d="%s"/>'%outline(W_),0,a,mm=26),'the nib'),(svg('<path d="%s"/>'%outline(R_),0,a,mm=26),'the tail')])
    return o
def steps(st,ss,adv,L,mm=33): return ''.join(row([(svg(pathline(ss) if par is None else '<path d="%s"/>'%outline(ink(st,[pack(1,ss,adv)],par)[1]),0,max(adv,500),-220,820,mm=mm),cap) for par,cap in r]) for r in L)
def fig_nib():
    adv,ss=get(ord('ಕ')); b='H=47 CELL=4 TOL=1.2 HMIN=6 '
    return steps('W',ss,adv,[[(None,'a path'),(b+'FRAC=0 ROUGH=0 SLIT=0 SPLAT=0','a flat nib at 40 degrees'),(b+'FRAC=16 ROUGH=0 SLIT=0 SPLAT=0','curves break')],[(b+'FRAC=16 ROUGH=1.4 SLIT=0 SPLAT=0','the edge tears'),(b+'FRAC=16 ROUGH=1.2 SLIT=2.4 SPLAT=0','the ink runs dry'),(b+'FRAC=16 ROUGH=1.2 SLIT=2 SPLAT=3','the pen spits')]])
def fig_tail():
    adv,ss=get(ord('ಕ')); b='H=64 CELL=4 TOL=1.3 HMIN=9 RHO=0.27 GAP=0.14 GAPMIN=11 PITCH=0.60 '
    return steps('R',ss,adv,[[(None,'a path'),(b+'NMAX=0 FLARE=0 TOOTH=0 ROOT=1 TIP=1 MOAT=0 ROUGH=0','a round brush'),(b+'NMAX=0 FLARE=0 TOOTH=0 MOAT=0 ROUGH=0','fat root, thin tip')],[(b+'NMAX=3 FLARE=0 TOOTH=0 MOAT=0 ROUGH=0','rings'),(b+'NMAX=3 FLARE=0.3 TOOTH=0.2 MOAT=0 ROUGH=1','ragged hems that flare'),(b+'NMAX=3 FLARE=0.22 TOOTH=0.17 MOAT=9 NICK=1.4 ROUGH=1','a moat where tails cross, and nicks in the fur')]])
def fig_middle():
    from fontTools.ttLib import TTFont; from outl import polys
    o=[]
    for c in 'ஐश':
        f=TTFont('/home/claude/w/out/sub/liv.ttf',lazy=True); g=f.getBestCmap()[ord(c)]; gs=f.getGlyphSet(); d=''.join('M'+'L'.join('%.0f %.0f'%(x,-y) for x,y,_ in q)+'Z' for q in polys(gs,g,1000/f['head'].unitsPerEm)); adv,ss=get(ord(c),'liv'); a=max(adv,500); lo=-330
        o.append(row([(svg('<path d="%s" opacity=".32"/>'%d,0,a,lo,900,mm=43),'an outline from Noto'),(svg('<path d="%s" opacity=".32"/>'%d+pathline(ss),0,a,lo,900,mm=43),'its middle'),(svg('<path d="%s"/>'%outline(ink('W',[pack(1,ss,adv)],P['SCRW'])[1]),0,a,lo,900,mm=43),'inked')]))
    return ''.join(o)
def fig_han():
    o=''; T='人从产紧桑'
    for cap,ex in (('before','WEDGE=0 PCT=0.36 TURN=0'),('after','')):
        o+='<div style="display:flex;gap:3mm;align-items:center;margin:1mm 0"><span class="small" style="width:14mm">%s</span>'%cap
        for st in 'WR': 
            for c in T[:5 if st=='W' else 0] if st=='W' else T: adv,ss=ch(c,'han'); o+=svg('<path d="%s"/>'%outline(ink(st,[pack(1,ss,adv)],P['HAN'+st]+' '+ex)[1]),0,1000,-120,880,mm=9.2)
        o+='</div>'
    return o
def fig_pixels():
    from unif import bm; from px2path import paths
    o=[]
    for c,p in ((0x18E20,'HGL'),(0x11393,'SCR')):
        a=np.array(bm(c)); H,W=a.shape; u=70; sq=''.join('<rect x="%d" y="%d" width="62" height="62" rx="8"/>'%(x*u,(y-14)*u) for y in range(H) for x in range(W) if a[y,x]); name='xjur' if c>=0x18E00 else 'xpx'; adv,ss=unpack(store(name)[c]); w=W*u
        o.append(row([(svg(sq,0,w,-200,960,mm=27),'16 by 16 pixels'),(svg(pathline(ss),0,max(adv,w),-200,960,mm=27),'a pen path'),(svg('<path d="%s"/>'%outline(ink('W',[pack(1,ss,adv)],P[p+'W'])[1]),0,max(adv,w),-200,960,mm=27),'the nib'),(svg('<path d="%s"/>'%outline(ink('R',[pack(1,ss,adv)],P[p+'R'])[1]),0,max(adv,w),-200,960,mm=27),'the tail')]))
    return ''.join(o)
def fig_axis():
    import pickle; o=''
    for st,c in (('W','g'),('R','g')):
        D=pickle.load(open('/home/claude/w/out/%s_lgc.pkl'%st,'rb')); v=D[c]
        class Q: pass
        g=Q(); g.adv,g.ends,g.on,g.x,g.y,g.dx,g.dy=v; o+=''.join('<div style="text-align:center">%s<div class="small">%d</div></div>'%(svg('<path d="%s"/>'%outline(g,t/100),0,g.adv,-260,560,mm=44),t) for t in (0,50,100))
    return '<div style="display:flex;justify-content:space-between;margin:3mm 0">%s</div>'%o
BEFORE='\n'.join("@font-face{font-family:%sq%d;src:url('file:///home/claude/w/out/fonts-before/%s%s.ttf')}"%(k,i,fam,f) for k,fam in (('W','Wodewose'),('R','Ringmend')) for i,f in enumerate(('-Regular','Old-Regular','HanA-Regular','HanB-Regular','HanC-Regular','Signs-Regular')))+'''
.sl{display:grid;grid-template-columns:repeat(2,1fr);gap:1.6mm 7mm;margin:2mm 0 3mm}.sl>div{display:grid;grid-template-columns:1fr 1fr 2mm 1fr 1fr;align-items:center;text-align:center;border-top:.4mm solid currentColor;padding-top:1mm}.sl span{font-size:24pt;line-height:1.2;font-feature-settings:"calt" 0}.sl .o{opacity:.5}.sl small{grid-column:1/-1;font-size:9pt;line-height:1.2;text-align:left}'''
def fig_second():
    q=lambda k: ','.join(k+'q%d'%i for i in range(6)); n=lambda k: ','.join(k+x for x in 'moabks'); L=[('ȼ','c with a stroke'),('ϒ','upsilon with a hook'),('ᗳ','Carrier gi'),('\u0879','alef with a dot below'),('ᚔ','Ogham i, five notches'),('ⴱ','Tifinagh yab'),('☂','an umbrella'),('👸','a princess'),('𜻓','Moon and Jupiter'),('屮','a sprout')]
    return '<div class="sl">'+''.join('<div>'+''.join('<span%s style="font-family:%s">%s</span>'%(' class="o"' if o else '',f,c) if f else '<i></i>' for o,f in ((1,q('W')),(0,n('W')),(0,''),(1,q('R')),(0,n('R'))))+'<small>%s</small></div>'%t for c,t in L)+'</div>'
def recipe():
    import wode_latin,ring_latin; o=[]
    for st,mod,par in (('W',wode_latin.W,'LATW'),('R',ring_latin.R,'LATR')):
        adv,rec=mod['n']; ss=parse(rec); o.append((st,adv,rec,row([(svg(pathline(ss,w=9),0,adv,-30,520,mm=30),'the recipe, joined up'),(svg('<path d="%s"/>'%outline(ink(st,[pack(1,ss,adv)],P[par])[1]),0,adv,-30,520,mm=30),'the letter')])))
    return o
def book(checks):
    S=json.load(open('/home/claude/w/out/sources.json')); n=lambda k:format(S.get(k,0),','); SIGNS=sum(v=='sign' for v in json.load(open('/home/claude/w/out/geo_kind.json')).values()); L=[]; a=L.append; r=recipe()
    a(pg('ink','<div class="rc" style="font-size:27mm;line-height:1;font-palette:--r1;margin-top:14mm">How they</div><div class="wc" style="font-size:33mm;line-height:1.02;font-palette:--w3">were made</div><div class="abs" style="position:absolute;left:-4mm;bottom:-6mm;font-size:70mm;line-height:1;white-space:nowrap"><span class="rc" style="font-palette:--r5">🦝</span><span class="wc" style="font-palette:--w4;font-size:62mm">🖌</span></div>',wall='ꝏ⸙✎❦',wsize='34mm').replace('class="pg"','class="pg" data-bare'))
    a(pg('milk','<h1 class="r">One path, two brushes</h1><p>Every character in both fonts starts as a pen path. That is a list of points down the middle of each stroke, with a width at every point, and nothing else. A small program then paints the path twice, once with a broad nib that runs dry and once with a raccoon’s tail.</p>'+fig_two()+'<p style="margin-top:2mm">So the two fonts share their bones for most of the world’s scripts. Latin, Greek and Cyrillic are the exception. Those have two sets of bones, because a blackletter a and a plush a are not the same letter in different clothes.</p>'))
    a(pg('parch','<h1 class="w">The nib</h1><p>The nib is a flat edge held at 40 degrees. Dragged along a path it draws thick strokes one way and thin ones the other, as a medieval pen does. Then the program spoils it a little at a time:</p>'+fig_nib()+'<p>Each glyph gets its own dice rolls, but the dice are loaded: the same character always tears in the same place, so the font builds the same way twice.</p>'))
    a(pg('pink','<h1 class="r">The tail</h1><p>The tail starts out as a round brush with pressure in it, fat where it begins and thin where it ends. The rings come next. They are gaps, not stripes, so they work in one color, and they always sit near the tip.</p>'+fig_tail()+'<p>Where one tail lies over another, the program cuts a thin moat around the upper one, or a crowded letter would melt into a blot.</p>'))
    a(pg('gilt','<h1 class="w">Letters as recipes</h1><p>Latin, Greek and Cyrillic were drawn by typing. Each letter is a short recipe of points, and the program connects them. This is the whole of an n, first for Wodewose and then for Ringmend:</p>'+''.join('<pre>%s</pre>%s'%(html.escape(x[2]),x[3]) for x in r)+'<p>%s letters, figures and signs were typed out like this for Wodewose. Another %s are put together from them: accented letters, small capitals, fractions, letters in circles. Every basic letter is inked three times with different dice, and the font takes turns with the three.</p>'%(format(S['drawn by hand for this font']-SIGNS,','),n('built from hand-drawn letters'))))
    a(pg('mint','<h1 class="r">The middle of a stroke</h1><p>Nobody could draw the rest of Unicode by hand in one night. For %s characters I took the outlines of the Noto fonts and found the line that runs down the middle of each stroke. That line, with its width, is a pen path like any other.</p>'%n('Noto')+fig_middle()+'<p>The outline itself is thrown away. In the first version the shaping rules of the source fonts came along. Now the fonts have rules of their own. A program gives a Noto font thousands of words, looks at what comes out, and works out rules that do the same. Only Duployan, a shorthand, was too much for that. Its rules come from the font program that David Corbett wrote for it.</p>'))
    a(pg('rubric','<h1 class="w">A hundred thousand characters</h1><p>The Han characters come from GlyphWiki, where volunteers have drawn them stroke by stroke for years. That is %s characters here, with Tangut and the old kana.</p><p>The hard part was the weight. Twenty strokes need a thinner brush than two, so the program looks at how much room each stroke has. My first rule got that wrong. It saw the two legs of 人 close together at the top and thinned the whole character to a hair:</p>'%n('GlyphWiki')+fig_han()+'<p style="margin-top:2mm">Now it knows that strokes which spring from one point are a fork, not a pair of rails, and it lets them run together there. The nib also turns its wrist for strokes that would run along its own edge.</p>'))
    a(pg('slime','<h1 class="r">The ones nobody had drawn</h1><p>For some characters I found no free drawing at all. GNU Unifont has them, but only as dots, 16 to a side. A program walks through the dots, smooths the corners and gets a pen path out:</p>'+fig_pixels()+'<p>%s characters came that way, most of them Jurchen. The shapes are right, but plain.</p><p>Small Seal has 11,328 characters and Kaiyuan Small Seal had traced 10,980 of them from an old book. The other 348 are pieced together from parts of its seals, and so are twelve that had drowned in ink on the scanned page. Hangul is the opposite case: %s characters, all from one small set of parts drawn for these fonts.</p>'%(n('Unifont pixels'),n('original Hangul design'))))
    a(pg('night','<h1 class="r">Eyes on everything</h1><p>There are no glyphs with eyes on them. Switch the eyes on, and the font slips a tiny pair of eyes in after every glyph and hangs it from a point on top. The font holds one such point for each of its glyphs, so the eyes sit right on a comma, a camel or a cuneiform sign.</p><div class="rc" style="font-size:48pt;line-height:1.34;font-palette:--r1;%s">, 🐫 Ж ? 🍕 ß</div><h2 class="w">Hieroglyphs in groups</h2><p>Egyptian signs are written in little stacks. Each of the 5,067 signs comes with about seven smaller copies of itself, one for each place in a stack. A copy costs almost nothing, because it only says: that sign, this small, over there. When you type a joiner, the font swaps in the right copies and centers the rows.</p><div class="w" style="font-size:52pt;line-height:1.15">𓊵𓐰𓏏𓐱𓊪 𓇋𓏠𓐰𓈖 𓅱𓐰𓏏</div>'%'font-feature-settings:&quot;ss03&quot;,&quot;ss04&quot;'))
    a(pg('ox','<h1 class="w">Ink, color, bleed</h1><p>For the color fonts, the program sorts the pieces of each glyph. In Ringmend the rings have already cut every tail into bands, so each band gets a color of its own. In Wodewose the ink gets a gradient, a halo and a differently colored splatter. Chrome and Firefox show the gradients. Safari and iPhones cannot, so there is a second color font for them, in flat shades.</p><div style="white-space:nowrap"><span class="rc" style="font-size:52pt;font-palette:--r5">Bin</span> <span class="wc" style="font-size:52pt;font-palette:--w3">Bog</span> <span class="rc" style="font-size:52pt;font-palette:--r1">🦝</span> <span class="wc" style="font-size:52pt;font-palette:--w4">🍄</span></div><p>The slider works because every point on an outline knows two places, one dry and one drowned, or one ringed and one mended:</p>'+fig_axis()+'<p>The gaps between letters are not guessed. The program measures the white between every pair and evens it out, which came to 22,405 adjusted pairs for Wodewose and 23,891 for Ringmend.</p>'))
    a(pg('plum','<h1 class="r">What went wrong</h1><ul><li>Round dots disappeared from Arabic, because the middle of a dot is a single point and the program threw single points away.</li><li>Khitan came out nearly invisible. GlyphWiki draws each of its strokes as two overlapping ones, and the brush thought it had no room. Those characters now follow Noto instead.</li><li>Some small Arabic honorifics had an empty box in the middle, where a space should have been.</li><li>The skull was ugly. It is a new skull.</li><li>In color, Wodewose’s playing cards and dice filled up with ink. Where rough ink let a hole poke out past its frame, the program had thrown the hole away.</li><li>The table of shaping rules for the dead scripts grew too big to pack, so the eyes had to be grafted on afterwards, byte by byte.</li><li>Hieroglyph joiners showed up as boxes until I taught the font what to do with them.</li><li>Gothic <span style="font-size:1.4em;line-height:1">𐌹̈</span> was a box too. The letter lived in one file and its two dots in another, and no program will fetch them from both. Now each file has its own accents.</li><li>Rules that a program works out by watching can fool themselves. In Khmer, a letter turned up that nobody had typed, until the program had seen more words with the rarer signs.</li><li>The Hindi word <span style="font-size:1.4em;line-height:1">राष्ट्र</span> fell apart, because the merged Noto font swaps its letters so late that a shaper cannot see which ones hang below. Mine start with the right letters.</li></ul><p>The drafts are all in the WIP folder, warts included.</p>'))
    a(pg('ink','<h1 class="w">The second look</h1><p>The first finished build had every character, but some of them were wrong. So I went through all the drawings again and held them against other people’s, wherever there are any. About 35,400 characters in each font are drawn differently now, two thirds of them only by a hair. These changed by more. The pale drawing is the old one.</p>'+fig_second()+'<ul><li>Strokes had vanished inside heavy letters.</li><li>Dots that sit on a line had melted into it. Ogham vowels are told apart only by the number of their notches.</li><li>Solid symbols had been traced as if they were made of lines.</li><li>3,696 seals still carried scraps of the ruled lines on the old page.</li><li>GlyphWiki builds characters from parts with version numbers, and my program had ignored the numbers.</li></ul>'))
    a(pg('moss','<h1 class="w">How it was checked</h1>'+checks))
    a(pg('gilt','<h1 class="r">Make it again</h1><p>The Workshop folder has everything: the program, the recipes, the settings, the pen paths of all 172,636 characters and the logs. BUILD.md lists the steps in order. On a small machine with two cores, inking both fonts takes 25 minutes, building the files eight, and cutting them into slices for the page another quarter of an hour.</p><p>To change the look, change the settings. The file params.sh has one line for each kind of script and each brush. H is the thickness, SLIT the dryness, NMAX the number of rings. To draw with a brush of your own, give brush.c a third style. The pen paths do not care who paints them.</p><p>The code, the fonts and these books are free under the SIL Open Font License, CC BY 4.0, MIT or Apache 2.0, whichever you like. The two Duployan files hold work by David Corbett, too, and his part stays under Apache 2.0.</p>'))
    return L
if __name__=='__main__':
    c=open('/home/claude/w/docs/src/checks.html').read() if __import__('os').path.exists('/home/claude/w/docs/src/checks.html') else '<p>…</p>'
    build('How the fonts were made','How Wodewose and Ringmend were made',book(c),BEFORE,heap='R',shots='1')
