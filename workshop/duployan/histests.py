"""histests.py FONT.otf FILE.. - runs the tests of David Corbett's repository (texts with the glyphs and places that he expects) with the HarfBuzz that is in Python"""
import sys,re,os; import uharfbuzz as hb; from fontTools.ttLib import TTFont
f=hb.Font(hb.Face(open(sys.argv[1],'rb').read())); O=TTFont(sys.argv[1]).getGlyphOrder(); V='-v' in sys.argv; tot=[0,0]
def shape(cps,opt):
    b=hb.Buffer(); b.add_codepoints([int(c,16) for c in cps.split()]); fe={}
    b.guess_segment_properties()
    for o in re.findall(r'--(\S+(?: [^-]\S*)?)',opt):
        k,_,v=o.replace(' ','=',1).partition('=')
        if k=='features':
            for x in v.strip('"').split(','):
                m=re.match(r'([+-]?)(\w+)(?:=(\d+))?$',x); fe[m[2]]=int(m[3]) if m[3] else m[1]!='-'
        elif k=='script': b.script=v
        elif k=='language': b.language=v
        elif k=='direction': b.direction=v
        else: raise ValueError(o)
    hb.shape(f,b,fe); x=y=0; r=[]
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        n=O[i.codepoint]
        if n[0]!='_': r.append('%s@%d,%d'%(re.sub(r'\._[0-9A-F]+$','',n),x+p.x_offset,y+p.y_offset))
        x+=p.x_advance; y+=p.y_advance
    return '|'.join(r+['_@%d,%d'%(x,y)])
for p in sys.argv[2:]:
    if p=='-v': continue
    g=b_=0
    for l in open(p):
        l=l.strip()
        if not l or l[0]=='#': continue
        c,o,e=l.split(':'); 
        try: a='['+shape(c,o)+']'
        except Exception as x: a=repr(x)
        if a==e: g+=1
        else:
            b_+=1
            if V and b_<4: print('  ',c,o,'\n     is  ',a[:300],'\n     want',e[:300])
    print(f"{os.path.basename(p):36} {g:5} right {b_:4} wrong"); tot[0]+=g; tot[1]+=b_
print(tot)
