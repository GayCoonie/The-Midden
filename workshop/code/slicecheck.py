"""slicecheck.py [FAMILY ...] - does the page set words as the font files do?
It reads the stylesheet as Chromium does: one slice after another gets the letters that the ones before could not set, and a slice sees only the characters of its own unicode-range. Made-up syllables of every script, and real lines from the page, are set that way and with the font file, and sizes, widths and places of all glyphs are compared.
slicecheck.py joiners - which scripts need U+200C, U+200D and U+034F in their unicode-range (NEEDS in webfonts.py)
slicecheck.py pocket - the same check for the page in one file"""
import re,os,sys,random,base64,hashlib,subprocess,tempfile,collections; import uharfbuzz as hb
from fontTools.ttLib import TTFont; from fontTools import unicodedata as UD; from multiprocessing import Pool
P='/home/claude/w/page/'; D='/home/claude/w/fonts/'; KEY={'Wodewose':'wode','Wuduwasa':'wudu','Ringmend':'ring'}; TMP=os.path.join(tempfile.gettempdir(),'slicecheck/'); SKIP={'Zyyy','Zinh','Zzzz','Latn'}
def rng(t): return {c for x in t.split(',') for a,_,b in [x.strip()[2:].partition('-')] for c in range(int(a,16),int(b or a,16)+1)}
def box(F,i,s): e=F.get_glyph_extents(i.codepoint); return s.x_advance,s.x_offset,s.y_offset,(e.x_bearing,e.y_bearing,e.width,e.height) if e else None
def seen(l): return [x for x in l if x[0] or x[3] and x[3][2]]
def plain(u):
    """the slice without its compression, kept in a temporary file"""
    d=base64.b64decode(u.split(',',1)[1]) if u.startswith('data:') else open(P+u,'rb').read(); q=TMP+hashlib.sha256(d).hexdigest()[:20]
    if not os.path.exists(q+'.ttf'):
        os.makedirs(TMP,exist_ok=True); w=f'{q}-{os.getpid()}'; open(w+'.woff2','wb').write(d); subprocess.run(['woff2_decompress',w+'.woff2'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); os.replace(w+'.ttf',q+'.ttf'); os.remove(w+'.woff2')
    return q+'.ttf'
class Page:
    def __init__(s,css,fam):
        s.faces=[[u,rng(r),None] for f,u,r in re.findall(r"@font-face\{font-family:'([^']+)';src:url\(([^)]+)\)[^}]*unicode-range:([^}]+)\}",css) if f==fam][::-1]      # the last rule goes first
    def font(s,f):
        if f[2] is None:
            p=hb.Font(hb.Face(hb.Blob.from_file_path(plain(f[0])))); c=hb.Font(p); F=hb.FontFuncs()
            F.set_nominal_glyph_func(lambda font,ch,data: (p.get_nominal_glyph(ch) or 0) if ch in f[1] else 0); c.funcs=F; f[2]=c,p,F
        return f[2]
    def set(s,t):
        """the glyphs in the order of the text, the slices that a browser fetches for it, and what no slice could set"""
        todo=[(0,len(t))]; done=[]; load=[]; cp=[ord(x) for x in t]
        for f in s.faces:
            if not todo: break
            if not any(c in f[1] for a,b in todo for c in cp[a:b]): continue
            c,p,_=s.font(f); load.append(f[0]); left=[]
            for a,b in todo:
                q=hb.Buffer(); q.add_codepoints(cp,a,b-a); q.guess_segment_properties(); hb.shape(c,q); G=collections.defaultdict(list)
                for i,o in zip(q.glyph_infos,q.glyph_positions): G[i.cluster].append((i.codepoint,box(p,i,o)))
                K=sorted(G)
                for k,e in zip(K,K[1:]+[b]):
                    if all(g for g,_ in G[k]): done.append((k,[x for _,x in G[k]]))
                    elif left and left[-1][1]==k: left[-1]=(left[-1][0],e)
                    else: left.append((k,e))
            todo=left
        return seen(x for _,l in sorted(done,key=lambda d:d[0]) for x in l),load,''.join(t[a:b] for a,b in todo)
def whole(F,t):
    q=hb.Buffer(); q.add_str(t); q.guess_segment_properties(); hb.shape(F,q); G=collections.defaultdict(list)
    for i,s in zip(q.glyph_infos,q.glyph_positions): G[i.cluster].append(box(F,i,s))
    return seen(x for k in sorted(G) for x in G[k])
VIR=('VIRAMA','COENG','SAKOT','ASAT','PANGKON','SUBJOINED','CONJOINER')
def texts(cs,extra='',many=1500):
    """letter and sign, letters joined by a virama, three letters, two signs on one letter, and all of that with a joiner or an accent"""
    r=random.Random(1); ch=[chr(c) for c in sorted(cs)]; M=[c for c in ch if UD.category(c) in('Mn','Mc')]; V=[c for c in M if UD.combining(c)==9 or any(w in UD.name(c,'') for w in VIR)]; L=[c for c in ch if UD.category(c)[0]=='L'] or ch; k=r.choice
    T=[a+m for a in L for m in M]+[a+v+b for a in L for v in V for b in L]; r.shuffle(T); T=T[:many]+[k(L)+k(L)+k(L) for _ in range(many//3)]+([k(L)+k(M)+k(M) for _ in range(many//3)]+[k(L)+k(M)+k(L)+k(M) for _ in range(many//3)] if M else [])
    for x in extra:
        for _ in range(200):
            if x=='\u25cc':      # it only matters below a sign. By itself it's as wide as in the slice that sets it, and not all font files agree on that
                if M: T+=[x+k(M),x+k(M)+k(M)]
                continue
            T+=[k(L)+x+k(L),k(L)+k(L)+x]
            if V: v=k(V); T+=[k(L)+v+x+k(L),k(L)+x+v+k(L),k(L)+v+x]
            if M: T+=[k(L)+k(M)+x+k(L),k(L)+x+k(M)]
    return sorted(set(T))
def korean(cs):
    """syllables, and old ones out of two or three parts, with the dots for the tone. A part by itself isn't Korean, and HarfBuzz puts a dotted circle there that the page doesn't fetch"""
    r=random.Random(1); k=lambda a,b: chr(r.choice([c for c in cs if a<=c<=b])); tone=lambda: r.choice(['','\u302e','\u302f'])
    return sorted({k(0xac00,0xd7a3)+tone()+k(0xac00,0xd7a3)+tone() for _ in range(1500)}|{k(0x1100,0x115e)+k(0x1161,0x11a7)+r.choice(['',k(0x11a8,0x11ff)])+tone() for _ in range(3000)})
def full(p): return hb.Font(hb.Face(hb.Blob.from_file_path(D+p)))
def job(a):
    fam,src,css,sc,cs,extra,drop=a; pg=Page(css,fam)
    if drop: pg.faces=[[u,r-drop,None] for u,r,_ in pg.faces]
    F=full(src); have=set().union(*(f[1] for f in pg.faces)); cs={c for c in cs if c in have}
    if len(cs)<3: return None
    T=korean(cs) if sc=='Hang' and max(cs)>0xd000 and min(cs)<0x1200 else texts(cs,extra); bad=[]; load=0
    for t in T:
        g,l,m=pg.set(t); load=max(load,sum(os.path.getsize(P+x) for x in set(l) if not x.startswith('data:')))
        if m or g!=whole(F,t): bad.append(t)
    odd=lambda q: [t for t in q if any(x in t for x in extra)]
    return fam,sc,len(T)-len(odd(T)),len(bad)-len(odd(bad)),len(odd(T)),len(odd(bad)),sorted(bad,key=lambda t:t in odd(bad))[:4] if len(bad)<99 else bad[:4],load
def jobs(fam,css,extra,drop=None):
    o=[]; got=set()
    for v in ('Variable','Regular','Old-Regular','Signs-Regular','Duployan-Regular','HanA-Regular'):
        src=f'{fam}-{v}.ttf' if v in('Variable','Regular') else f'{fam}{v}.ttf'; by=collections.defaultdict(set)
        for c in TTFont(D+src,lazy=True).getBestCmap():
            if c not in got and UD.script(chr(c)) not in SKIP|{'Hani'}: by[UD.script(chr(c))].add(c)
        got|=set().union(*by.values()); o+=[(fam,src,css,sc,cs,extra,drop) for sc,cs in by.items() if len(cs)>2]
    return o
if __name__=='__main__':
    A=sys.argv[1:]
    if A[:1]==['joiners']:
        for x in '\u200c\u200d\u034f':
            with Pool(4) as p: R=[r for r in p.imap_unordered(job,jobs('Wodewose',open(P+'wode.css').read(),x,{ord(x)})) if r]
            print('U+%04X'%ord(x),' '.join(sorted(f'{r[1]}:{r[5]}' for r in R if r[5])))
        sys.exit()
    pk=A[:1]==['pocket']; css=open(P+'pocket.html',encoding='utf8').read() if pk else None
    for fam in (A if A and not pk else KEY):
        with Pool(4) as p: R=[r for r in p.imap_unordered(job,jobs(fam,css or open(P+KEY[fam]+'.css').read(),'' if pk else '\u200c\u200d\u25cc\u0301')) if r]
        S=lambda n: sum(r[n] for r in R); print(f'{fam}: {len(R)} scripts, {S(2)} syllables, {S(3)} differ. With a joiner, an accent or a dotted circle: {S(4)}, {S(5)} differ. The most that one syllable loads: {max(r[7] for r in R)/1e6:.1f} MB',flush=True)
        for r in sorted(R,key=lambda r:(-r[3],-r[5])):
            if r[3]+r[5]: print('  ',r[1],r[3],'of',r[2],'and',r[5],'of',r[4],' '.join('+'.join('%04X'%ord(c) for c in t) for t in r[6]))
