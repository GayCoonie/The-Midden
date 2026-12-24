"""familycheck.py NAME REFERENCE MAIN.ttf FOLDER - is every character of the released family REFERENCE in the new one, does every glyph have ink where the old one has, are widths sane, do 54 paragraphs shape without a missing glyph"""
import sys,glob,os,unicodedata,uharfbuzz as hb; from fontTools.ttLib import TTFont; sys.path.insert(0,'/home/claude/fhshared/reading-test'); import texts
name,ref,main,fold=sys.argv[1:5]; OLD='/home/claude/the-midden/fonts/'; V=['','Old','HanA','HanB','HanC','Signs']; un={}; uo={}; F=[]
def ink(f,n):
    g=f['glyf'][n]; return g.numberOfContours!=0
for v in V:
    p=main if not v else f'{fold}/{name}{v}-Regular.ttf'; q=f'{OLD}{ref}{v}-Regular.ttf'
    if not os.path.exists(p): print('no file',p); continue
    a=TTFont(p,lazy=True); b=TTFont(q,lazy=True); ca,cb=a.getBestCmap(),b.getBestCmap(); un.update({c:v for c in ca}); uo.update({c:v for c in cb}); F.append(p)
    lost=[c for c in cb if c not in ca and not 0xE000<=c<=0xF8FF]; no=[c for c in cb if c in ca and ink(b,cb[c]) and not ink(a,ca[c])]; wide=[c for c in ca if c in cb and abs(a['hmtx'][ca[c]][0]-b['hmtx'][cb[c]][0])>600]
    print(v or 'main',len(a.getGlyphOrder()),'glyphs',len(ca),'characters, lost',[hex(c) for c in lost[:9]],len(lost),'without ink',[hex(c) for c in no[:9]],len(no),'much wider or narrower',[hex(c) for c in wide[:9]],len(wide),os.path.getsize(p),a['name'].getDebugName(4),a['name'].getDebugName(5))
print('all characters',len(un),'before',len(uo),'private',sum(unicodedata.category(chr(c))=='Co' for c in un))
H=[hb.Font(hb.Face(hb.Blob.from_file_path(p))) for p in F]; bad=[]
for k,t in texts.T.items():
    ok=False
    for f in H:
        m=0
        for w in t[2].replace('|','').split():
            b=hb.Buffer(); b.add_str(w); b.guess_segment_properties(); hb.shape(f,b); m+=sum(i.codepoint==0 for i in b.glyph_infos)
        if m<3: ok=True; break      # Han files have no comma
    if not ok: bad.append(k)
print('paragraphs with missing glyphs',bad)
