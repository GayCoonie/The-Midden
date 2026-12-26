"""final.py STYLE VOLUME [SOURCE:SCRIPT ...] - gives the same texts to a finished volume and to the source fonts, and compares the shapes and the places of the marks"""
from place import *; import uharfbuzz as hb
FAM={'W':'Wodewose','R':'Ringmend'}; VN={1:'',2:'Old',6:'Signs'}
PARTS={}; HF=None; FD=os.environ.get('FDIR','/home/claude/w/fonts/')
def shape(F,t):
    b=hb.Buffer(); b.cluster_level=hb.BufferClusterLevel.MONOTONE_CHARACTERS; b.flags=hb.BufferFlags.PRESERVE_DEFAULT_IGNORABLES; b.add_str(t); b.guess_segment_properties(); hb.shape(F,b,{}); x=0; r=[]
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        k=PARTS.get(i.codepoint) if F is HF else None      # a syllable that rulefix.py put together as one glyph: its parts
        if k:
            for g,dx,dy,w in k: r.append((g,i.cluster,x+p.x_offset+dx,p.y_offset+dy,w))
        else: r.append((i.codepoint,i.cluster,x+p.x_offset,p.y_offset,p.x_advance))
        x+=p.x_advance
    return r[::-1] if b.direction=='rtl' else r
def signs(st,n=20000):
    """SignWriting: every sign with every fill and turn, and faces of a head and its features"""
    s=Solver('NotoSansSignWriting','Sgnw'); O='/home/claude/w/out/'; A=pickle.load(open(O+f'asm_{st}6.pkl','rb')); nm,dx,_=pickle.load(open(O+f'own_names_{st}6.pkl','rb'))['NotoSansSignWriting']; order=A['order']; F=hb.Font(hb.Face(open(f'{FD}{FAM[st]}Signs-Regular.ttf','rb').read())); back={b:a for a,b in nm.items()}; R=random.Random(5)
    B=[chr(c) for c in s.cs if CAT[c]=='So']; M=[chr(c) for c in s.cs if CAT[c]=='Mn' and not 0x1da9b<=c<=0x1daaf]; fi=['']+[chr(x) for x in range(0x1da9b,0x1daa0)]; ro=['']+[chr(x) for x in range(0x1daa1,0x1dab0)]
    ink=lambda x: [q[0] for q in s.S.raw(x) if q[0] in s.ink]; H=[b+r for b in '\U0001d9ff\U0001da00' for r in ro if len(ink(b+r))==1]; V=[m+f+r for m in M for f in fi for r in ro if [q[4]>0 for q in s.S.raw('\U0001d9ff'+m+f+r) if q[0] in s.ink]==[True,False]]      # parts that the source has as one sign
    T=[('signs',b+f+r) for b in B for f in fi for r in ro]; T=R.sample(T,min(n,len(T)))+[('faces',R.choice(H)+''.join(R.choice(V) for _ in range(R.choice((1,2,2,3,3,4))))) for _ in range(n//2)]; o=Counter(); bad=[]
    gl=s.t['glyf']; z=1000/s.t['head'].unitsPerEm; memo={}
    def form(g):      # the shape without its place, and the place of its corner
        if g not in memo:
            q=gl[g]; c,e,f=q.getCoordinates(gl); x0,y0=min(p[0] for p in c),min(p[1] for p in c); memo[g]=(hash((tuple((p[0]-x0,p[1]-y0) for p in c),tuple(e))),round(x0*z),round(y0*z))
        return memo[g]
    for k,t in T:
        a=[(form(q[0])[0],q[2]+form(q[0])[1],q[3]+form(q[0])[2]) for q in s.S.raw(t) if q[0] in s.ink and 'ircle' not in q[0] and '25CC' not in q[0]]; b=[]
        for g,c,x,y,w in shape(F,t):
            n_=back.get(order[g])
            if n_ in s.ink and 'ircle' not in n_ and '25CC' not in n_: f=form(n_); b.append((f[0],x+f[1]+dx.get(n_,0),y+f[2]))
        o[k]+=1; a.sort(); b.sort()
        if [q[0] for q in a]!=[q[0] for q in b]: bad.append((k,'shapes',t.encode('unicode_escape').decode())); continue
        o[k,'ok']+=1
        if not a: continue
        if all(abs((p[1]-a[0][1])-(q[1]-b[0][1]))<=60 and abs((p[2]-a[0][2])-(q[2]-b[0][2]))<=8 for p,q in zip(a,b)): o[k,'pl']+=1
        else: bad.append((k,'places',t.encode('unicode_escape').decode(),[(p[1]-a[0][1],p[2]-a[0][2],q[1]-b[0][1],q[2]-b[0][2]) for p,q in zip(a,b)]))
    print(st,'SignWriting',{k:(o[k],round(o[k,'ok']/o[k],4),round(o[k,'pl']/max(1,o[k,'ok']),4)) for k in('signs','faces')},flush=True)
    for w_ in(('faces','shapes'),('faces','places'),('signs','places')):
        for q in [q for q in bad if q[:2]==w_][:4]: print('  ',*q)
def start(st,v):
    """what every worker needs: the finished font and the names of its glyphs"""
    global A,NM,ORD,HF; O='/home/claude/w/out/'; A=pickle.load(open(O+f'asm_{st}{v}.pkl','rb')); NM=pickle.load(open(O+f'own_names_{st}{v}.pkl','rb')); ORD=A['order']; HF=hb.Font(hb.Face(open(f'{FD}{FAM[st]}{VN[v]}-Regular.ttf','rb').read()))
    global PARTS; from fontTools.ttLib import TTFont; f=TTFont(f'{FD}{FAM[st]}{VN[v]}-Regular.ttf',lazy=True); go=f.getGlyphOrder(); gl=f['glyf']; hm=f['hmtx'].metrics; ix={n:i for i,n in enumerate(go)}; PARTS={}
    for i in range(len(ORD),len(go)):
        g=gl[go[i]]
        if g.isComposite(): PARTS[i]=[(ix[c.glyphName],c.x,c.y,hm[c.glyphName][0]) for c in g.components]
    for i in list(PARTS):
        while any(g in PARTS for g,*_ in PARTS[i]): PARTS[i]=[q for g,x,y,w in PARTS[i] for q in ([(a,x+b,y+c,d) for a,b,c,d in PARTS[g]] if g in PARTS else [(g,x,y,w)])]
    ORD=list(ORD)+['new']*(len(go)-len(ORD))
def one(src_,sc,say,n=3000):
    """one script: real words, texts made like words, and wild ones, in both fonts"""
    nm,dx,_=NM[src_]; back=defaultdict(list); s=load(src_,sc); wide=book.load(SOLD+f'{src_}_{sc}.json').get('wide',{})      # a sign with a cell of its own stands where that cell puts it
    if 'C' not in s.K or sc=='Sgnw' or len(s.cs)<4: return
    circle=None if 0x25cc in s.cm else 'n0.u25CC'      # some sources have no dotted circle, ours has
    for g,q in nm.items(): back[q].append(g)
    R=random.Random(4321); T=[t for t in (s.plain(R) for _ in range(n)) if t]; m=len(T); T+=[t for t in (s.rnd(R) for _ in range(n)) if t]; W=s.words()[:3000]; Y=[] if sc in JOIN and sc!='Tibt' or sc in PLAIN else [t for t in ((tib if sc=='Tibt' else s.ordered if k%2 and (s.K['C'] or s.K['X']) else s.cluster)(R) for k in range(n)) if t and not any('25CC' in g for g in s.S.v(t))]; o=Counter(); bad=[]; badp=[]
    for k,t in [('word',t) for t in W]+[('syllable',t) for t in Y]+[('ordinary',t) for t in T[:m]]+[('wild',t) for t in T[m:]]:
        a=[q for q in s.S.raw(t) if q[0] in s.ink]; b=[]
        for g,c,x,y,w in shape(HF,t):
            q=ORD[g]; z=back.get(q)
            if circle and q[-5:]=='u25CC': continue
            if z: b.append((z,c,x,y,w,q))
            elif A['box'].get(q): b.append(([q],c,x,y,w,q))
        b=[q for q in b if any(x in s.ink for x in q[0]) or A['box'].get(q[5]) and q[5] not in nm.values()]; o[k]+=1
        if len(a)!=len(b) or any(x[0] not in y[0] for x,y in zip(a,b)): bad.append((t,[x[0] for x in a],[y[0][0] for y in b])); continue
        o[k,'ok']+=1; fine=True; base=last=None; cl={x[1] for x in a if x[0] in wide}
        for x,y in zip(a,b):
            if x[0] in s.marks and base and '25CC' in base[1][5] or x[0] in wide or x[1] in cl and x[0] in s.marks: pass      # the dotted circle is drawn in another size
            elif x[0] in s.marks and base:
                at=lambda b: abs((x[2]-b[0][2])-(y[2]-b[1][2]-b[2]))<=6 and abs((x[3]-b[0][3])-(y[3]-b[1][3]))<=6
                end=abs(x[2]-base[0][2]-base[0][4])<=6 and abs(y[2]-base[1][2]-base[1][4])<=6 and abs(x[3]-y[3])<=6      # it stands where the letter's cell ends, in both fonts
                if not (at(base) or last and at(last) or end): fine=False      # a sign may belong to the letter before the last one
            else:
                last=base; base=(x,y,dx.get(x[0],0))
                if abs(x[3]-y[3])>6 and '25CC' not in y[5]: fine=False      # a letter that sits higher or lower than the line
        if fine: o[k,'pl']+=1
        else: badp.append(t)
    r=f'{src_} {sc} '+'; '.join(f"{k} {o[k,'ok']/o[k]:.4f} placed {o[k,'pl']/max(1,o[k,'ok']):.4f}" for k in('word','syllable','ordinary','wild') if o[k])
    r+=' | '+' '.join(f"{k}:{o[k]}:{o[k,'ok']}:{o[k,'pl']}" for k in('word','syllable','ordinary','wild') if o[k])
    if say:
        for t,x,y in bad[:8]: r+='\n   '+t.encode('unicode_escape').decode()+f' {x} {y}'
        for t in badp[:8]: r+='\n   placed '+t.encode('unicode_escape').decode()+f' {[(q[0],q[2],q[3]) for q in s.S.raw(t) if q[0] in s.ink]} {[(ORD[g],x,y,dx.get((back.get(ORD[g]) or [0])[0])) for g,c,x,y,w in shape(HF,t)]}'
    return r
def main(st,v,only=()):
    from multiprocessing import Pool
    start(st,v); J=[(a,sc,bool(only)) for a,(_,_,scs) in NM.items() for sc in scs if not only or f'{a}:{sc}' in only]
    with Pool(int(os.environ.get('JOBS',4)),start,(st,v)) as P:
        for r in [P.apply_async(one,j) for j in J]:
            x=r.get()
            if x: print(x,flush=True)
if __name__=='__main__': signs(sys.argv[1]) if sys.argv[2]=='6' else main(sys.argv[1],int(sys.argv[2]),sys.argv[3:])
