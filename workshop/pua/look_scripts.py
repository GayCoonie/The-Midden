"""look_scripts.py MAIN.ttf OUT.png NAME - the sets that came from the registry and Fairfax HD, one line each: a run of letters, with a sign on every fourth one where the script has signs"""
import sys,json,cairocffi as cairo; sys.path.insert(0,'/home/claude/w/pua'); import shape
from fontTools.ttLib import TTFont
path,out,title=sys.argv[1:4]; f=shape.setup(path); up=f.face.upem; T=TTFont(path,lazy=True); gd=T['GDEF'].table.GlyphClassDef.classDefs; cm=T.getBestCmap()
M={int(k,16):v for k,v in json.load(open('/home/claude/w/pua/trace/regnames.json')).items()}; S={}
for c in sorted(M): S.setdefault(M[c][0],[]).append(c)
FULL={'Aui':'aUI','Dni':"D'ni",'Zirinka':'Ziri:nka','Sylabitsa':'Sylabitsa, Sylabica','Martin Hexadecimal Numerals':'Martin numerals','Whitaker Hexadecimal Numerals':'Whitaker numerals','Seussian Latin Extensions':'Seussian letters'}
SKIP={'Tengwar','Klingon','Shidinn','Titi Pula'}; names=[s for s in sorted(S,key=lambda s:FULL.get(s,s).lower()) if s not in SKIP]
START={'Pikto':0xF0E70,'Sadalian':0xF2000,'Voynich':0xFF410}
W=2400; cols=3; cw=(W-60)//cols; rows=-(-len(names)//cols); rh=128; H=150+rows*rh; sf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); cr=cairo.Context(sf); cr.set_source_rgb(.985,.972,.94); cr.paint(); cr.set_source_rgb(.13,.1,.08)
shape.draw(cr,f,shape.line(f,title),50,100,84/up)
for i,s in enumerate(names):
    x=50+i//rows*cw; y=150+i%rows*rh; L=[c for c in S[s] if gd.get(cm[c])!=3 and c>=START.get(s,0)]; mk=[c for c in S[s] if gd.get(cm[c])==3]; step=max(1,len(L)//22) if s in('Pikto','Sadalian','Hacm') else 1; L=L[::step][:30]
    cr.select_font_face('DejaVu Sans'); cr.set_font_size(18); cr.set_source_rgb(.55,.42,.3); cr.move_to(x,y+18); cr.show_text('%s, %s'%(FULL.get(s,s),f'{len(S[s]):,}')); cr.set_source_rgb(.13,.1,.08)
    t=''; k=54/up; j=0; b=None
    for n,c in enumerate(L):
        u=t+chr(c)
        if mk and n%4==1 and s!='Visible Speech' and s!='Glaitha-B': u+=chr(mk[j%len(mk)]); j+=1
        q=shape.line(f,u)
        if sum(p.x_advance for p in q.glyph_positions)*k>cw-50: break
        t,b=u,q
    shape.draw(cr,f,b,x,y+82,k)
sf.write_to_png(out); print(out,W,H,len(names),sum(len(S[s]) for s in names))
