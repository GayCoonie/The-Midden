"""rastercheck.py [PART OF A FILE NAME ...] - does FreeType, the renderer of Linux, Android and Chrome, draw every glyph of every file at 16, 100, 300 and 600 pixels? Encoded or not, all of them.
A glyph fails when FreeType returns an error, or when it has an outline but leaves no ink at 100 pixels. The variable fonts are drawn at both ends of their axis.
The first build failed here: a flag that says 'my contours overlap' made FreeType 2.13.2 refuse about 280 wide glyphs at 300 pixels, and U+FDFD from 64."""
import sys,time,json,freetype
from multiprocessing import Pool
F='/home/claude/w/fonts/'; PX=(16,100,300,600)
def called(f,g):
    try: return f.get_glyph_name(g).decode()
    except Exception: return f'glyph {g}'      # some files hold no glyph names
def job(a):
    name,axis=a; f=freetype.Face(F+name); t=time.time(); bad=[]; empty=[]; drawn=0
    if axis is not None: f.set_var_design_coords([axis])
    for px in PX:
        f.set_pixel_sizes(0,px)
        for g in range(f.num_glyphs):
            try: f.load_glyph(g,freetype.FT_LOAD_NO_HINTING|freetype.FT_LOAD_NO_BITMAP); n=f.glyph.outline.n_points; f.glyph.render(freetype.FT_RENDER_MODE_NORMAL)
            except Exception as e: bad.append((px,g,called(f,g),str(e)[:60])); continue
            drawn+=1
            if px==100 and n and not(f.glyph.bitmap.rows and f.glyph.bitmap.width): empty.append((g,called(f,g)))
    return name,axis,f.num_glyphs,drawn,bad,empty,round(time.time()-t)
if __name__=='__main__':
    J=[]
    for fam,top in (('Ringmend',100),('Wodewose',100),('Wuduwasa',100)):
        for s in ('HanB-Regular','-Regular','HanA-Regular','HanC-Regular','Old-Regular','Signs-Regular','Duployan-Regular','Scholar-Regular','Code-Regular','CodeMono-Regular','-Color','-ColorFlat'): J.append((fam+s+'.ttf',None))
        J+=[(fam+'-Variable.ttf',0),(fam+'-Variable.ttf',top)]
    if sys.argv[1:]: J=[j for j in J if any(a in j[0] for a in sys.argv[1:])]
    n=k=b=e=0; R=[]
    with Pool(4) as p:
        for name,axis,g,d,bad,empty,t in p.imap_unordered(job,J): n+=g; k+=d; b+=len(bad); e+=len(empty); R.append((name,axis,g,bad,empty)); print(f'{name:28s} {"" if axis is None else axis!s:>4s} glyphs {g:6d} drawn {d:7d} errors {len(bad)} {bad[:3]} no ink {len(empty)} {empty[:4]} {t} s',flush=True)
    print('freetype','.'.join(map(str,freetype.version())),'| glyphs',n,'| pictures',k,'| errors',b,'| outlines without ink',e); json.dump(R,open('/home/claude/w/out/rastercheck%s.json'%'-'.join(sys.argv[1:2]),'w'))
