"""build_page.py - puts the playground together: page/index.html from page/src, the stylesheets that webfonts.py wrote, and data.js."""
import re,json,sys,os
P='/home/claude/w/page/'; rd=lambda f: open(P+f,encoding='utf8').read()
import importlib.util
PALS={}
for k,v,f in (('r','RP','code'),('w','WP','code'),('i','WP','hands/insular')):      # the palettes are in the programs that make the color fonts
    ns={}; exec(re.search(r'(?m)^%s=\[.*?\]\)\]'%v,open('/home/claude/w/%s/color.py'%f).read())[0],ns); PALS[k]=ns[v]
def palettes():
    o=[]
    for k,fam,L in (('r','Ringmend Color',PALS['r']),('w','Wodewose Color',PALS['w']),('i','Wuduwasa Color',PALS['i'])):
        for i,(n,_) in enumerate(L): o.append('@font-palette-values --%s%d{font-family:"%s";base-palette:%d} /* %s */'%(k,i,fam,i,n))
    return '\n'.join(o)+'\n'
def kinds(css):
    """the rules of all three stylesheets in three lots: plain ink, gradient color, and flat color under the gradient font's name"""
    L=[l for l in css.split('\n') if l.startswith('@font-face')]; g=[l for l in L if " Color';" in l]; f=[l.replace(" Color Flat';"," Color';") for l in L if " Color Flat';" in l]; assert len(g)==len(f)==3
    return '\n'.join(l for l in L if " Color" not in l.split(';')[0]),'\n'.join(g),'\n'.join(f)
def dip():
    """a font of one glyph that is invisible unless the browser can draw COLR version 1 gradients"""
    import io,base64
    from fontTools.fontBuilder import FontBuilder
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    b=FontBuilder(100,isTTF=True); b.setupGlyphOrder(['.notdef','A','q']); b.setupCharacterMap({65:'A'}); e=TTGlyphPen(None).glyph(); p=TTGlyphPen(None); p.moveTo((0,0)); p.lineTo((0,100)); p.lineTo((100,100)); p.lineTo((100,0)); p.closePath()
    b.setupGlyf({'.notdef':e,'A':e,'q':p.glyph()}); b.setupHorizontalMetrics({n:(100,0) for n in ('.notdef','A','q')}); b.setupHorizontalHeader(ascent=100,descent=0); b.setupNameTable({'familyName':'Dip','styleName':'Regular'}); b.setupOS2(sTypoAscender=100,sTypoDescender=0,usWinAscent=100,usWinDescent=0); b.setupPost()
    b.setupCPAL([[(1,0,0,1)]]); b.setupCOLR({'A':{'Format':10,'Glyph':'q','Paint':{'Format':4,'ColorLine':{'ColorStop':[(0.0,0),(1.0,0)],'Extend':'pad'},'x0':0,'y0':0,'x1':0,'y1':100,'x2':100,'y2':0}}},version=1); b.font['head'].created=b.font['head'].modified=3849400000; b.font.recalcTimestamp=False
    f=io.BytesIO(); b.font.save(f); return base64.b64encode(f.getvalue()).decode()
def page(faces,gradient,flat,extra='',title=None):
    h=rd('src/page.html'); js=rd('src/page.js'); data=rd('data.js'); assert '</script' not in js.lower()+data.lower()
    for a,b in (('/*FACES*/',faces),('/*GRADIENT*/',gradient),('/*FLAT*/',flat),('/*DIP*/',dip()),('/*PALETTES*/',palettes()),('/*CSS*/',rd('src/page.css')),('/*DATA*/',data+extra),('/*JS*/',js)): assert h.count(a)==1,a; h=h.replace(a,b)
    return h
def scripts():
    """A page opened straight from the disk may not read a font file, but it may load a script. So the fonts that go inside saved pictures are written as scripts too, fresh at every build."""
    import base64
    for n in [a+b for a in ('wode','wudu','ring') for b in ('-core','-color','-flat')]:
        b=open(P+'fonts/'+n+'.woff2','rb').read(); open(P+'fonts/'+n+'.js','w').write('(window.MIDDEN_FONTS=window.MIDDEN_FONTS||{})["%s"]="%s";\n'%(n,base64.b64encode(b).decode()))
if __name__=='__main__':
    h=page(*kinds(rd('wode.css')+rd('wudu.css')+rd('ring.css'))); open(P+'index.html','w',encoding='utf8').write(h); print('index.html',len(h.encode())); scripts()
