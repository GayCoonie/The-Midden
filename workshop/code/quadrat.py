"""quadrat.py - lets hieroglyphs sit in groups. The joiners U+13430 (:) and U+13431 (*) stack signs and set them side by side:
A:B  A:B:C  A*B:C  A:B*C  A*B:C*D  with any of the 5,067 signs. Every sign gets smaller copies (composites of itself), a chaining
substitution picks the copies, and chaining positioning centres the rows. Longer or nested groups fall back to a plain line of signs."""
import struct,re
from fontTools.ttLib.tables import _g_l_y_f
STEP=120; MAXW=12; Y0,YT=-15,995; GAP=50
V,H=0x13430,0x13431
f2=lambda v:max(-32768,min(32767,int(round(v*16384))))
def rng(g):
    g=sorted(g); R=[]
    for x in g:
        if R and x==R[-1][1]+1: R[-1][1]=x
        else: R.append([x,x])
    return R
def cov(g):
    g=sorted(g); R=rng(g)
    if 4+6*len(R)<4+2*len(g):
        o=struct.pack('>HH',2,len(R)); k=0
        for a,b in R: o+=struct.pack('>HHH',a,b,k); k+=b-a+1
        return o
    return struct.pack('>HH',1,len(g))+struct.pack('>%dH'%len(g),*g)
def classdef(d):
    R=[]
    for x in sorted(d):
        if R and x==R[-1][1]+1 and d[x]==R[-1][2]: R[-1][1]=x
        else: R.append([x,x,d[x]])
    return struct.pack('>HH',2,len(R))+b''.join(struct.pack('>HHH',*r) for r in R)
def single(mp):
    k=sorted(mp); return struct.pack('>HHH',2,6+2*len(k),len(k))+struct.pack('>%dH'%len(k),*[mp[x] for x in k])+cov(k)
def chain2(first,bdef,idef,ldef,sets,n):
    """class-based chaining rule: sets[class]=[(backtrack,rest of input,lookahead,[(position,lookup)])]"""
    b=bytearray(struct.pack('>HHHHHH',2,0,0,0,0,n)+b'\0\0'*n)
    def put(x): o=len(b); b.extend(x); b.extend(b'\0'*(-len(b)%2)); return o
    for c,rs in sorted(sets.items()):
        body=bytearray(struct.pack('>H',len(rs))+b'\0\0'*len(rs))
        for i,(bt,ip,la,rec) in enumerate(rs):
            struct.pack_into('>H',body,2+2*i,len(body)); body+=struct.pack('>H%dH'%len(bt),len(bt),*bt)+struct.pack('>H%dH'%len(ip),len(ip)+1,*ip)+struct.pack('>H%dH'%len(la),len(la),*la)+struct.pack('>H',len(rec))+b''.join(struct.pack('>HH',*r) for r in rec)
        o=put(bytes(body)); assert o<65536,o; struct.pack_into('>H',b,12+2*c,o)
    # coverage and classes come last but are reached by 16-bit offsets, so they are written in front of nothing big
    tail=[cov(first),classdef(idef)]; o=put(tail[0]); assert o<65536; struct.pack_into('>H',b,2,o); o=put(tail[1]); assert o<65536
    for at in (4,6,8): struct.pack_into('>H',b,at,o)
    return bytes(b)
def chain3(inp,look,rec):
    b=bytearray(struct.pack('>HH',3,0)+struct.pack('>H',len(inp))+b'\0\0'*len(inp)+struct.pack('>H',len(look))+b'\0\0'*len(look)+struct.pack('>H',len(rec))+b''.join(struct.pack('>HH',*r) for r in rec)); seen={}
    for i,c in enumerate(list(inp)+list(look)):
        at=6+2*i if i<len(inp) else 8+2*i; k=bytes(c)
        if k not in seen: seen[k]=len(b); b+=k
        struct.pack_into('>H',b,at,seen[k])
    return bytes(b)
def singlepos(cv,place,adv): return struct.pack('>HHHhh',1,10,5,place,adv)+cv      # one value for every glyph in the coverage: XPlacement and XAdvance
def prepare(base,B,sign):
    """adds the small copies; sign = {glyph name: is it from Extended-A}. Returns what the rules need."""
    G=B.order; gid={n:i for i,n in enumerate(G)}; S=[n for n in sign if B.box.get(n)]; info={}
    for n in S:
        x0,y0,x1,y1=B.box[n]; k=.905 if sign[n] else 1.0; info[n]=(x0,y0,x1,y1,k,(y1-y0)*k<=390)
    row={'50':(YT-Y0-GAP)/2,'64':620,'36':YT-Y0-GAP-620,'33':(YT-Y0-2*GAP)/3}
    want=[]
    for n in S:
        flat=info[n][5]
        for r in ('t50','t64','b50','b64','t33','m33','b33')+(('t36','b36') if flat else ()):
            x0,y0,x1,y1,k,_=info[n]; h=row[r[1:]]; s=min(k,h/(y1-y0)); w=(x1-x0)*s
            c=max(1,-int(-(w+34)//STEP))
            if c>MAXW: s*=(MAXW*STEP-34)/w; w=(x1-x0)*s; c=MAXW
            ybase={'t':YT-h,'m':Y0+row['33']+GAP,'b':Y0}[r[0]]; role={'t':0,'b':1}[r[0]] if r[1:]!='33' else {'t':2,'m':3,'b':4}[r[0]]
            want.append((role,c,gid[n],r,n,s,ybase+(h-(y1-y0)*s)/2))
    want.sort(); glyf=base['glyf']; hm=base['hmtx'].metrics; made={}; roles={}; wide={}
    for i,(role,c,g,r,n,s,yb) in enumerate(want):
        name='q%d'%(i+1); x0,y0,x1,y1=B.box[n]; adv=c*STEP if role in(0,2) else 0; cx=adv/2; dx=round(cx-(x0+x1)/2*s); dy=round(yb-y0*s); q=f2(s)
        bx=[round(x0*s)+dx,round(y0*s)+dy,round(x1*s)+dx,round(y1*s)+dy]; glyf.glyphs[name]=_g_l_y_f.Glyph(struct.pack('>hhhhh',-1,*bx)+struct.pack('>HHhhh',0x0001|0x0002|0x0008|0x1000,g,dx,dy,q))
        hm[name]=(adv,bx[0]); B.order.append(name); B.box[name]=tuple(bx); made[(n,r)]=name; roles.setdefault(role,[]).append(name); wide[name]=c
    # the sixteen format controls: nothing to see, but never an empty box
    ctl=[]
    for c in range(0x13430,0x13440):
        if c in B.cm: continue
        n='u%X'%c; glyf.glyphs[n]=_g_l_y_f.Glyph(b''); hm[n]=(0,0); B.order.append(n); B.box[n]=None; B.cm[c]=n; ctl.append(n)
    base.setGlyphOrder(B.order); glyf.glyphOrder=B.order; base['maxp'].numGlyphs=len(B.order); mx=base['maxp']; mx.maxCompositePoints=mx.maxPoints; mx.maxCompositeContours=mx.maxContours; mx.maxComponentElements=max(1,mx.maxComponentElements); mx.maxComponentDepth=max(1,mx.maxComponentDepth)
    gid={n:i for i,n in enumerate(B.order)}; print('   groups: signs',len(S),'flat',sum(v[5] for v in info.values()),'small copies',len(want),'glyphs now',len(B.order)); assert len(B.order)<65535
    return dict(S=S,flat={n:info[n][5] for n in S},made=made,roles=roles,wide=wide,gid=gid,ctl=ctl,cm=B.cm)
def rules(q):
    """returns two functions: given the number of the first new lookup, the GSUB and the GPOS entries for graft()"""
    gid=q['gid']; S=q['S']; v,h=gid[q['cm'][V]],gid[q['cm'][H]]
    def gsub(first):
        K=['t50','b50','t64','b64','t36','b36','t33','m33','b33']; ix={r:first+1+i for i,r in enumerate(K)}; nested=[(None,None,1,[single({gid[n]:gid[q['made'][(n,r)]] for n in S if (n,r) in q['made']})],False,0) for r in K]
        F,T,VJ,HJ=1,2,3,4; cd={gid[n]:F if q['flat'][n] else T for n in S}; cd[v]=VJ; cd[h]=HJ; sets={F:[],T:[]}
        def act(rows):      # rows = lists of flat/tall, one list per row
            if len(rows)==3: return ['t33','m33','b33']
            a,b=(all(x==F for x in r) for r in rows); return ['t36','b64'] if a and not b else ['t64','b36'] if b and not a else ['t50','b50']
        from itertools import product
        pats=[((2,2),),((1,1,1),),((2,1),),((1,2),),((1,1),)]
        for (shape,) in pats:
            for cl in product((F,T),repeat=sum(shape)):
                rows=[]; i=0; seq=[]; pos=[]
                for m,r in enumerate(shape):
                    if m: seq.append(VJ)
                    row=cl[i:i+r]; i+=r; rows.append(row)
                    for j,x in enumerate(row):
                        if j: seq.append(HJ)
                        pos.append((len(seq),m)); seq.append(x)
                A=act(rows); rec=[(p,ix[A[m]]) for p,m in pos]
                for jn in (VJ,HJ): sets[seq[0]].append(([],seq[1:],[jn],[]))
                sets[seq[0]].append(([],seq[1:],[],rec))
        for c in (F,T): sets[c]=[([VJ],[],[],[]),([HJ],[],[],[])]+sets[c]
        return [('ccmp',None,6,[chain2([gid[n] for n in S],None,cd,None,sets,5)],True,0)]+nested
    def gpos(first):
        R={k:[gid[n] for n in L] for k,L in q['roles'].items()}; wd={gid[n]:c for n,c in q['wide'].items()}; allq=cov([g for L in R.values() for g in L]); T2,B2=cov(R[0]),cov(R[1]); nest=[]; idx={}; HEAD=6
        def val(place,adv):
            k=(place,adv)
            if k==(0,0): return None
            if k not in idx: idx[k]=first+HEAD+len(nest); nest.append((None,None,1,[singlepos(allq,place,adv)],False,8))
            return idx[k]
        def rec(*vals): return [(i,x) for i,x in vals if x is not None]
        P=STEP; W=range(1,MAXW+1); byw=lambda role,w:cov([g for g in R[role] if wd[g]==w])
        have={role:[w for w in W if any(wd[g]==w for g in R[role])] for role in R}
        # two over two: four additive passes, each looks at the width of one sign
        d2=lambda n,sel,rs:[chain3([sel(i) if False else x for i,x in enumerate(c)],[],r) for c,r in rs]
        p5a=[chain3([byw(0,w),T2,B2,B2],[],rec((2,val(-w*P//2,0)),(3,val(-w*P//2,0)))) for w in have[0]]
        p5b=[chain3([T2,byw(0,w),B2,B2],[],rec((2,val(-w*P//2,0)),(3,val(-w*P//2,0)))) for w in have[0]]
        p5c=[chain3([T2,T2,B2,byw(1,w)],[],rec((2,val(-w*P//2,0)))) for w in have[1]]
        p5d=[chain3([T2,T2,byw(1,w),B2],[],rec((3,val(w*P//2,0)))) for w in have[1]]
        cd={g:wd[g] for g in R[0]}; cd.update({g:MAXW+wd[g] for g in R[1]}); n=2*MAXW+1; b=lambda w:MAXW+w
        # two beside each other over one
        s4={a:[([],[c,b(z)],[],rec((0,val(((max(a+c,z)-a-c)*P)//2,((max(a+c,z)-a-c)*P)//2)),(1,val(0,((max(a+c,z)-a-c)*P)//2)),(2,val(-max(a+c,z)*P//2,0)))) for c in have[0] for z in have[1]] for a in have[0]}
        s3={a:[([],[b(y),b(z)],[],rec((0,val((max(a,y+z)-a)*P//2,(max(a,y+z)-a)*P)),(1,val(-(max(a,y+z)+z)*P//2,0)),(2,val((y-max(a,y+z))*P//2,0)))) for y in have[1] for z in have[1]] for a in have[0]}
        s1={a:[([],[b(z)],[],rec((0,val((max(a,z)-a)*P//2,(max(a,z)-a)*P)),(1,val(-max(a,z)*P//2,0)))) for z in have[1]] for a in have[0]}
        two=[chain3([T2,T2,B2],[B2],[])]+[chain2(R[0],None,cd,None,x,n) for x in (s4,s3,s1)]
        c3={g:wd[g] for r in (2,3,4) for g in R[r]}
        t3={a:[([],[y,z],[],rec((0,val((max(a,y,z)-a)*P//2,(max(a,y,z)-a)*P)),(1,val(-max(a,y,z)*P//2,0)),(2,val(-max(a,y,z)*P//2,0)))) for y in have[3] for z in have[4]] for a in have[2]}
        three=[chain2(R[2],None,c3,None,t3,MAXW+1)]
        main=[('dist',None,8,x,True,8) for x in (p5a,p5b,p5c,p5d,two,three)]; assert len(main)==HEAD; return main+nest
    return gsub,gpos
