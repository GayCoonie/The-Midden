"""seal_fix.py - sweeps scan dirt out of the seal tracings, enlarges them to the em, and assembles the 348 that were never traced from seal parts."""
import re,json,math,sys
from store import *; from skb import *; import kage
from collections import defaultdict,Counter
D=kage.Dic(); SL=skb('seal'); M={}; INV=defaultdict(list)
from seal_repair import ASM as _ASM
for _c in _ASM: SL.pop(_c,None)      # flooded beyond repair: assembled below, and never used as a part
for l in open('/home/claude/w/data/SealSources.txt',encoding='utf8'):
    if l.startswith('U+') and 'kSEAL_MCJK' in l: a=l.rstrip('\n').split('\t'); c=int(a[0][2:],16); m=int(a[2].split()[0],16); M[c]=m; INV[m].append(c)
def bb(q): return (min(p[0] for p in q.p),min(p[1] for p in q.p),max(p[0] for p in q.p),max(p[1] for p in q.p))
def ln(q): return sum(math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(q.p,q.p[1:]))
def clean(ss):
    n=len(ss)
    if n<2: return ss,0
    par=list(range(n))
    def fd(x):
        while par[x]!=x: x=par[x]
        return x
    pts=[densify([p[:3] for p in q.p],25) for q in ss]
    for i in range(n):
        for j in range(i+1,n):
            if fd(i)==fd(j): continue
            a,b=bb(ss[i]),bb(ss[j])
            if a[0]-b[2]>38 or b[0]-a[2]>38 or a[1]-b[3]>38 or b[1]-a[3]>38: continue
            if any((x-u)**2+(y-v)**2<38*38 for x,y,_ in pts[i] for u,v,_ in pts[j]): par[fd(i)]=fd(j)
    G=defaultdict(list)
    for i in range(n): G[fd(i)].append(i)
    if len(G)<2: return ss,0
    L={k:sum(max(ln(ss[i]),20) for i in v) for k,v in G.items()}; tot=sum(L.values()); out=[]; cut=0
    BX={k:(min(bb(ss[i])[0] for i in v),min(bb(ss[i])[1] for i in v),max(bb(ss[i])[2] for i in v),max(bb(ss[i])[3] for i in v)) for k,v in G.items()}
    big=[k for k in G if L[k]>=.10*tot]
    X0=min(BX[k][0] for k in big); Y0=min(BX[k][1] for k in big); X1=max(BX[k][2] for k in big); Y1=max(BX[k][3] for k in big)
    for k,v in G.items():
        b=BX[k]; w=max(p[2] for i in v for p in ss[i].p); size=max(b[2]-b[0],b[3]-b[1])
        off=b[1]>Y1+14 or b[3]<Y0-14 or b[0]>X1+22 or b[2]<X0-22
        if k not in big and ((off and (size<100 or (w<.8 and size<260))) or size<16 or (size<44 and w<.62)): cut+=1; continue
        out+=[ss[i] for i in v]
    return out,cut
RAD={0x2ecc:0x8fb5,0x8fb6:0x8fb5,0x2ed9:0x97cb,0x8279:0x8278,0x2ebe:0x8278,0x2ebf:0x8278,0x2ec0:0x8278,0x6c35:0x6c34,0x5fc4:0x5fc3,0x624c:0x624b,0x72ad:0x72ac,0x4ebb:0x4eba,0x5202:0x5200,0x961d:0x961c,0x706c:0x706b,0x793b:0x793a,0x8864:0x8863,0x98e0:0x98df,0x7cf9:0x7cf8,0x91d2:0x91d1,0x8ba0:0x8a00,0x7f52:0x7f51,0x7f53:0x7f51,0x738b:0x7389,0x2ebc:0x8089,0x5c23:0x5c22,0x2e97:0x5fc3,0x38fa:0x5fc3,0x6534:0x652f,0x6535:0x6534,0x8080:0x807f,0x5182:0x5182,0x34c1:0x51ab,0x7676:0x7676,0x2ea7:0x725b,0x725c:0x725b,0x7259:0x7259,0x2ee4:0x9b3c,0x2ef2:0x4e80,0x9752:0x9751,0x5df3:0x5df1}
for a,b in {'口':'𠙵','食':'𩚁','肉':'𠕎','⺼':'𠕎','頁':'𩑋','魚':'𩺰','阜':'𨸏','尸':'𡰣','角':'𧢲','走':'𧺆','歹':'𣦵','刀':'𠚣','羽':'𦏲','丮':'𠃨','長':'𨱗','首':'𩠐','自':'𦣹','禾':'𥝌','生':'𤯓','廾':'𠬞','共':'𠔏','衣':'𠅃','克':'𠅏','丘':'丠','甘':'𤮺','乃':'𠄎','于':'亏','卯':'戼','申':'𦥔','七':'𠀁','去':'𠙴','堇':'𡏳','赤':'𤆍','爫':'爪','𥫗':'竹','𩙿':'𩚁','衤':'𠅃','刂':'𠚣','彐':'彑','⺕':'彑','𧾷':'足','⺌':'小','𡭗':'小','丸':'𠁽','艹':'艸','⻗':'雨','镸':'𨱗','飠':'𩚁','青':'青','訁':'言','釒':'金','糹':'糸','兹':'玆','⺶':'羊','𦍌':'羊','⺧':'牛','㐅':'乂','亦':'夰','匕':'匕','囟':'囟','臼':'臼','阝':'𨸏','覀':'襾','西':'㢴','面':'𡇢','欠':'欠','无':'兂','毌':'毌','母':'母','每':'𣫭','壬':'𡈼','凡':'凢','卝':'艸','⻏':'邑','⻖':'𨸏','玉':'王','𤣩':'王','⺩':'王'}.items(): RAD[ord(a)]=ord(b)
RAD.pop(0x738b,None)
def follow(name,g=0):
    d=D.d.get(name)
    if d is None: d=D.d.get(name.split('@')[0],'')
    L=[x for x in d.split('$') if x and not x.startswith('0:')]
    if len(L)==1 and L[0].startswith('99:') and g<8:
        c=L[0].split(':')
        if [float(v) for v in c[3:7]]==[0,0,200,200]: return follow(c[7],g+1)
    return name,L
def code(n):
    m=re.match(r'u([0-9a-f]{4,5})',n); return int(m[1],16) if m else None
def sealfor(c):
    for _ in range(3):
        if INV.get(c): break
        if c not in RAD: break
        c=RAD[c]
    L=[x for x in INV.get(c,[]) if x in FX]
    return L[0] if L else None
GE=Counter()
def parts(name,box,depth=0,top=True):
    """[(seal strokes or modern strokes, target box)]"""
    c=code(name)
    if c==0x961d and '-02' in name: c=0x9091
    s=None if top else sealfor(c) if c else None
    if s is None and not top and c:
        # name like u5730-01-itaiji: also try what it points to
        n2,_=follow(name); c2=code(n2); s=sealfor(c2) if c2 else None
    if s is not None: GE['seal']+=1; return [(FX[s],box)]
    n,L=follow(name); c2=code(n)
    if not top and c2 and sealfor(c2) is not None: GE['seal']+=1; return [(FX[sealfor(c2)],box)]
    pl=[x for x in L if x.startswith('99:')]
    if pl and depth<4:
        raw0=D.get(n); A=[v for v in raw0 if v[0]]; 
        out=[]; loose=[]
        for x in L:
            r=D.expand(x) if x.startswith('99:') else D.expand(x); st=kage.to_strokes(r) if r else []
            if not st: continue
            b=bbox(st); b=(MAP(b,box,n))
            if x.startswith('99:'): out+=parts(x.split(':')[7],b,depth+1,False)
            else: loose+=st
        if loose: GE['loose']+=1; out.append((loose,MAP(bbox(loose),box,n)))
        return out
    st=kage.to_strokes(D.get(n)); GE['modern']+=1
    return [(st,box)] if st else []
_full={}
def MAP(b,box,n):
    """where inside `box` does sub-box b of glyph n fall"""
    if n not in _full: _full[n]=bbox(kage.to_strokes(D.get(n)))
    f=_full[n]; sx=(box[2]-box[0])/max(1,f[2]-f[0]); sy=(box[3]-box[1])/max(1,f[3]-f[1])
    return (box[0]+(b[0]-f[0])*sx,box[1]+(b[1]-f[1])*sy,box[0]+(b[2]-f[0])*sx,box[1]+(b[3]-f[1])*sy)
def fit(ss,box,pad=16):
    b=bbox(ss); x0,y0,x1,y1=box[0]+pad,box[1]+pad,box[2]-pad,box[3]-pad
    if x1-x0<20: x0=(x0+x1)/2-10; x1=x0+20
    if y1-y0<20: y0=(y0+y1)/2-10; y1=y0+20
    sx=(x1-x0)/max(30,b[2]-b[0]); sy=(y1-y0)/max(30,b[3]-b[1])
    if sx>sy*3.0: sx=sy*3.0
    if sy>sx*2.6: sy=sx*2.6
    cx,cy=(x0+x1)/2,(y0+y1)/2; mx,my=(b[0]+b[2])/2,(b[1]+b[3])/2
    return [S([(cx+(x-mx)*sx,cy+(y-my)*sy,w if q.kind not in(1,3,4) else w*min(sx,sy)) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in ss]
# --- clean and enlarge
FX={}; dirt=0; K=1.2
for c,d in SL.items():
    ss,n=clean(unpack(d)[1]); dirt+=n>0; b=bbox(ss); k=min(K,960/max(1,b[3]-b[1]),860/max(1,b[2]-b[0])); cx,cy=(b[0]+b[2])/2,(b[1]+b[3])/2
    FX[c]=[S([((x-cx)*k,(y-cy)*k+350,w) for x,y,w in q.p],q.kind,0,0,q.fl,q.ang) for q in ss]
print('cleaned',dirt,'of',len(SL))
from seal_repair import ASM
miss=json.load(open(O+'seal_miss.json')); miss+=[c for c in ASM if c not in miss]; new={}; how={}
for c in miss:
    m=M[c]; g='u%x'%c
    if g in D.d:
        st=kage.to_strokes(D.get(g))
        if st: new[c]=fit(st,(-280,-60,280,760)); how[c]='glyphwiki'; continue
    GE.clear(); sib=[x for x in INV[m] if x in FX]
    n,L=follow('u%04x'%m); wal=None
    # walk radical stands at the left in seal script, full height
    W=None
    for x in L:
        if x.startswith('99:') and code(x.split(':')[7]) in(0x8fb6,0x2ecc,0x8fb5): W=x
    if W is not None:
        o=[]; rest=[x for x in L if x is not W]; full=[(FX[sealfor(0x8fb5)],(-300,-60,-60,760))]
        r=sum((D.expand(x) for x in rest),[]); 
        for x in rest:
            st=kage.to_strokes(D.expand(x)); 
            if st:
                f=bbox(kage.to_strokes(r)); b=bbox(st); sx=330/max(1,f[2]-f[0]); sy=800/max(1,f[3]-f[1]); full+=parts(x.split(':')[7],(-30+(b[0]-f[0])*sx,-50+(b[1]-f[1])*sy,-30+(b[2]-f[0])*sx,-50+(b[3]-f[1])*sy),1,False) if x.startswith('99:') else [(st,(-30,-50,300,750))]
        P=full
    else: P=parts('u%04x'%m,(-300,-60,300,760))
    ss=[q for s,b in P for q in fit(s,b)]; new[c]=ss; how[c]='+'.join('%s%d'%(k,v) for k,v in sorted(GE.items()))
if __name__=='__main__':
    print(len(new),Counter('all seal parts' if 'modern' not in v and 'loose' not in v and v!='glyphwiki' else v if v=='glyphwiki' else 'some modern strokes' for v in how.values()))
    print('empty',[hex(c) for c,s in new.items() if not s])
    recs=[]
    for c,ss in sorted({**FX,**new}.items()):
        b=bbox(ss); a=max(760,b[2]-b[0]+170); recs.append(pack(c,[S([(x+a/2,y,w) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in ss],a))
    write_skb(O+'sk_sealx.skb',recs); json.dump({str(k):v for k,v in how.items()},open(O+'seal_how.json','w')); print('written',len(recs))
    pr=dict(l.strip().split('=',1) for l in open('params.sh') if '=' in l and l[0]!='#'); ks=sorted(new)[:int(sys.argv[1]) if len(sys.argv)>1 else 96]
    A=read_skb(O+'sk_sealx.skb'); o=run('W',[A[k] for k in ks],"H=45 FRAC=0 ROUGH=0.8 SLIT=0.8 RHO=0.30 HMIN=6 CELL=5 TOL=2.0 MINA=90 AXIS=0"); 
    hw=run('W',[pack(i+1,kage.to_strokes(D.get('u%04x'%M[k])),1000) for i,k in enumerate(ks)],"H=30 FRAC=0 ROUGH=0 SLIT=0 HMIN=5 CELL=5 TOL=2 AXIS=0")
    rows=[]
    for i in range(0,len(ks),16):
        r1=[hw[j+1] for j in range(i,min(i+16,len(ks)))]; r2=[o[k] for k in ks[i:i+16]]
        for g in r1+r2: g.adv=1000
        rows+=[r1,r2]
    sheet(rows,O+'../wip/seal_missing_01.png',size=88,w=1460,lead=1.1)
