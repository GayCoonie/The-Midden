"""feat.py - writes the OpenType feature program for the hand-drawn core of either face, with optical kerning measured from the inked shapes."""
import pickle,sys,unicodedata,re,math
import numpy as np
from collections import defaultdict,OrderedDict
from ucd import *
from lgcfont import gn; import ins_face as IN; from ins_face import OLD
O='/home/claude/w/out/'
low='abcdefghijklmnopqrstuvwxyz'; up=low.upper(); dig='0123456789'
def cls(n): return '['+' '.join(n)+']'
class Prof:
    """left and right edges of a glyph, band by band"""
    Y0,DY,NB=-260,20,64
    def __init__(s,o):
        s.adv=o[0]; s.L=np.full(s.NB,9999.); s.R=np.full(s.NB,-9999.); a=0
        for e in o[1]:
            e=int(e); x=o[3][a:e+1].astype(float); y=o[4][a:e+1].astype(float); a=e+1
            if len(x)<3: continue
            if abs(np.dot(x,np.roll(y,-1))-np.dot(y,np.roll(x,-1)))*.5<1800: continue
            x2,y2=np.roll(x,-1),np.roll(y,-1)
            for p,q,u,v in zip(x,y,x2,y2):
                b0=(min(q,v)-s.Y0)/s.DY; b1=(max(q,v)-s.Y0)/s.DY
                for b in range(max(0,int(b0)),min(s.NB-1,int(b1))+1):
                    lo=s.Y0+b*s.DY; hi=lo+s.DY
                    if v==q: xs=(p,u)
                    else:
                        t0=min(1,max(0,(lo-q)/(v-q))); t1=min(1,max(0,(hi-q)/(v-q))); xs=(p+(u-p)*t0,p+(u-p)*t1)
                    s.L[b]=min(s.L[b],*xs); s.R[b]=max(s.R[b],*xs)
def kerning(st,D,M):
    G=M['G']; U=M['UNI']; cap,ming,T0=(105,10,None) if st=='W' else (120,20,None)
    P={}
    def prof(n):
        if n not in P: P[n]=Prof(D[n])
        return P[n]
    def eff(a,b):
        A,B=prof(a),prof(b); ra=np.where(A.R>-9000,A.adv-A.R,cap*1.6); lb=np.where(B.L<9000,B.L,cap*1.6); d=np.minimum(ra,cap*1.0)+np.minimum(lb,cap*1.0); d=np.minimum(d,cap*1.25)
        y=Prof.Y0+np.arange(Prof.NB)*Prof.DY; inkA=A.R>-9000; inkB=B.L<9000; ya=y[inkA]; yb=y[inkB]
        if len(ya)==0 or len(yb)==0: return None
        lo=max(min(ya.min(),yb.min()),-60); hi=min(max(ya.max(),yb.max()),740); lo2=max(ya.min(),yb.min()); hi2=min(ya.max(),yb.max())
        if hi2<lo2: lo2,hi2=lo,hi
        w=((y>=lo)&(y<=hi)).astype(float)*.35+((y>=lo2)&(y<=hi2))*.65
        real=(A.adv-A.R)+B.L; both=inkA&inkB; near=inkA|inkB
        # neighbours one band up or down count for collisions too
        ra2=np.where(inkA,A.adv-A.R,9999); lb2=np.where(inkB,B.L,9999); m=9999
        for s in(-2,-1,0,1,2): m=min(m,float(np.min(ra2[max(0,s):len(ra2)+min(0,s)]+lb2[max(0,-s):len(lb2)+min(0,-s)])))
        return float((d*w).sum()/w.sum()),m
    T=np.median([eff(a,b)[0] for a,b in (('n','n'),('o','n'),('n','o'),('H','H'),('n','u'),('e','n'))]); 
    base={}
    for c,n in U.items():
        if CAT[c][0] in'MZC': continue
        b=block(c); d=unicodedata.normalize('NFD',chr(c)); r=ord(d[0])
        if G[n][2]=='composed' and r in U: base.setdefault(U[r],[]).append(n)
        else: base.setdefault(n,[]).append(n)
    for n in G:
        m=re.match(r'(.+)\.(v2|v3|brm|trk)$',n)
        if m and m[1] in base: base[m[1]].append(n)
    pun=[gn(c) for c in ".,;:!?'\"-()[]{}/&*" ]+[gn(c) for c in '\u2018\u2019\u201c\u201d\u2013\u2014\u2026\u00ab\u00bb\u00b7']; pun=[p for p in pun if p in G]
    lat=[c for c in low+up]+[gn(c) for c in dig]+[gn(c) for c in 'þðæœßøłđŋſꝛȝÞÆŒØŊȜ⁊ı' if gn(c) in G]
    gr=[gn(c) for c in range(0x391,0x3ca) if c in U]; cy=[gn(c) for c in range(0x410,0x450) if c in U]
    out=[]; stats=[]
    for name,ls in (('latin',lat+pun),('greek',gr+pun),('cyrillic',cy+pun)):
        ls=list(dict.fromkeys(ls)); L=[]; pp=set(pun)
        for a in ls:
            for b in ls:
                if a in pp and b in pp: continue
                e=eff(a,b)
                if e is None: continue
                k=(T-e[0])*.9; k=max(-130 if st=='W' else -150,min(40,k)); k=max(k,ming-e[1]); k=min(k,60)
                if a in dict.fromkeys(gn(c) for c in dig) and b in dict.fromkeys(gn(c) for c in dig): k*=.5
                k=int(round(k/4)*4)
                if abs(k)>=8: L.append((a,b,k)); stats.append(k)
        if L:
            s=['  lookup kern_%s {'%name]
            for a in ls: s.append('    @%s_L_%s = %s;'%(name[:2],a.replace('.','_'),cls(base.get(a,[a]))))
            s=['@%s_%s = %s;'%(name[:2],a.replace('.','_'),cls(base.get(a,[a]))) for a in ls]+s[:1]
            for a,b,k in L: s.append('    pos @%s_%s @%s_%s %d;'%(name[:2],a.replace('.','_'),name[:2],b.replace('.','_'),k))
            s.append('  } kern_%s;'%name); out.append((name,s))
    print(st,'kern pairs',len(stats),'target',round(float(T),1),'range',min(stats),max(stats)); return out
def program(st):
    M=pickle.load(open(O+f'lgc_{st}.pkl','rb')); D=pickle.load(open(O+f'{st}_lgc.pkl','rb')); G=M['G']; U=M['UNI']; N=set(G); f=[]
    a=f.append; has=lambda n:n in N
    letters=[U[c] for c in U if CAT[c][0]=='L']+[n for n in G if re.search(r'\.(v2|v3|fin|alt|brm|lomb|sc|swsh)$',n)]+[n for n in ('thorn_e','thorn_t','thorn_u','w_t','q_d') if has(n)]
    a('languagesystem DFLT dflt; languagesystem latn dflt; languagesystem latn TRK; languagesystem latn AZE; languagesystem latn CRT; languagesystem grek dflt; languagesystem cyrl dflt;')
    a('@LETTER = %s;'%cls(letters))
    marks=[n for n in G if G[n][1] and 'mark' in G[n][1]]; bycls=defaultdict(list)
    for n in marks: bycls[G[n][1]['cls']].append(n)
    for k,v in bycls.items(): a('@M_%s = %s;'%(k.upper(),cls(v)))
    cycb=[n for n in G if n+'.v2' in N and n+'.v3' in N]
    a('@CYC1 = %s;'%cls(cycb)); a('@CYC2 = %s;'%cls([n+'.v2' for n in cycb])); a('@CYC3 = %s;'%cls([n+'.v3' for n in cycb]))
    F=OrderedDict()
    def feat(tag,body,name=None): F.setdefault(tag,[]).append((body,name))
    iforms=[x for x in ('i','i.v2','i.v3') if has(x)]; jf=[x for x in ('j','j.v2','j.v3') if has(x)]; di,dj='uni0131','uni0237'
    if has(di): feat('ccmp','lookup dotless_i { sub %s\' @M_TOP by %s; } dotless_i;'%(cls(iforms),di))
    if has(dj): feat('ccmp','lookup dotless_j { sub %s\' @M_TOP by %s; } dotless_j;'%(cls(jf),dj))
    feat('locl','script latn;\n'+'\n'.join('language %s exclude_dflt; lookup %s;'%(l,'trk') for l in('TRK','AZE','CRT')))
    a('lookup trk { sub i by i.trk; } trk;')
    # ligatures
    LIG={'f_f_i':'f f i','f_f_l':'f f l','f_f':'f f','f_i':'f i','f_l':'f l','f_t':'f t','t_t':'t t','c_h':'c h','c_k':'c k','t_z':'t z','longs_t':'uni017F t','longs_longs':'uni017F uni017F','longs_i':'uni017F i'}
    feat('liga','\n'.join('sub %s by %s;'%(s,n) for n,s in LIG.items() if has(n)))
    if st=='W':
        feat('dlig','\n'.join('sub %s by %s;'%(s,n) for n,s in {'s_t':'s t','c_t':'c t'}.items() if has(n)))
        nm={c:gn(c) for c in 'þÞȝȜæÆſꝛ⁊ꝑꝓꝰꝯꝝꝭꝗ'}; miss=[c for c,n in nm.items() if n not in N]; 
        if miss: print('missing scribal',miss)
        a('@BOWED = %s;'%cls([x for x in ['o','b','p','d','h','v','w','y',nm['þ'],gn('ð'),'O','B','P','D','o.v2','o.v3','b.v2','b.v3','p.v2','p.v3','d.v2','d.v3','h.v2','h.v3',gn('ꝑ')] if has(x)]))
        a('@VOWEL = [a e i o u y];')
        a('lookup w_longs { sub s\' @LETTER by %s; } w_longs;'%nm['ſ']); a('lookup w_rot { sub @BOWED r\' by %s; } w_rot;'%nm['ꝛ'])
        a('lookup w_uv { sub @LETTER v\' by u; } w_uv;'); a('lookup w_vu { ignore sub @LETTER u\'; sub u\' by v; } w_vu;')
        a('lookup w_thorn { sub t h by %s; sub T h by %s; sub T H by %s; } w_thorn;'%(nm['þ'],nm['Þ'],nm['Þ'])); a('lookup w_gh { sub g h by %s; sub G h by %s; sub G H by %s; } w_gh;'%(nm['ȝ'],nm['Ȝ'],nm['Ȝ']))
        a('lookup w_y { ignore sub @LETTER y\'; sub y\' @VOWEL by %s; } w_y;'%nm['ȝ']); a('lookup w_ae { sub a e by %s; sub A e by %s; sub A E by %s; } w_ae;'%(nm['æ'],nm['Æ'],nm['Æ']))
        ab=[('and',nm['⁊'],'word'),('the','thorn_e','word'),('that','thorn_t','word'),('thou','thorn_u','word'),('with','w_t','word'),('quod','q_d','word'),('per',nm['ꝑ'],'any'),('par',nm['ꝑ'],'any'),('pro',nm['ꝓ'],'any'),('con',nm['ꝯ'],'start'),('rum',nm['ꝝ'],'end'),('us',nm['ꝰ'],'end'),('is',nm['ꝭ'],'end'),('es',nm['ꝭ'],'end')]; L=[]
        for w,g,wh in ab:
            if not has(g): continue
            k='x_'+w; a('lookup %s { sub %s by %s; } %s;'%(k,' '.join(w),g,k)); q=' '.join(x+"'" for x in w); q2=' '.join([w[0]+"' lookup "+k]+[x+"'" for x in w[1:]]); r=['lookup c_%s {'%w]
            if wh in('word','start'): r.append('  ignore sub @LETTER %s;'%q)
            if wh in('word','end'): r.append('  ignore sub %s @LETTER;'%q)
            if wh=='end': r.append('  sub @LETTER %s;'%q2)
            else: r.append('  sub %s;'%q2)
            r.append('} c_%s;'%w); L.append('\n'.join(r))
        old=[(gn(a_),gn(b_)) for a_,b_ in OLD.items() if has(gn(a_)) and has(gn(b_))]; old+=[(x,y) for x,y in ((gn('i'),gn('ı')),(gn('y'),'y.alt')) if has(x) and has(y)]; od=dict(OLD); two=[]
        for c in U:
            d_=unicodedata.normalize('NFD',chr(c))
            if len(d_)>1 and d_[0] in od and all(has(gn(x)) and G[gn(x)][1] and 'mark' in G[gn(x)][1] for x in d_[1:]): two.append('sub %s by %s;'%(U[c],' '.join([gn(od[d_[0]])]+[gn(x) for x in d_[1:]])))
        a('lookup w_old { sub %s by %s; } w_old;'%(cls([x for x,_ in old]),cls([y for _,y in old]))); a('lookup w_oldacc { %s } w_oldacc;'%'\n'.join(two)); print('old shapes',len(old),'with accents',len(two))
        feat('ss01','lookup w_old; lookup w_oldacc;','Old English shapes for d f g i r s t w y and the ampersand')
        feat('hist','lookup w_old; lookup w_oldacc;')
        feat('ss06','lookup w_longs; lookup w_rot; lookup w_vu; lookup w_uv;','Scribal letters: long s, round r, v and u by place')
        feat('ss02','lookup w_thorn; lookup w_gh; lookup w_y; lookup w_ae;','Thorn, yogh and ash for th, gh and ae')
        feat('ss03','\n'.join(L),'Scribal abbreviations')
        lm=[(c,gn(c)+'.lomb') for c in up+'ÞÐȜÆ' if has(gn(c)+'.lomb')]; body='sub %s by %s;'%(cls([gn(c) for c,_ in lm]),cls([n for _,n in lm])); a('lookup w_lomb { %s } w_lomb;'%body)
        feat('ss04','lookup w_lomb;','Dotted initials, as in the great gospel books'); feat('titl','lookup w_lomb;')
        a('@FINB = %s;'%cls([gn(c) for c in M['ALT']['fin']])); a('@FINF = %s;'%cls([gn(c)+'.fin' for c in M['ALT']['fin']]))
        a('lookup fin { ignore sub @FINB\' @LETTER; sub @LETTER @FINB\' by @FINF; } fin;')
        feat('ss05','lookup fin;','Word-final pen flourishes'); feat('swsh','lookup fin; lookup w_lomb;')
        al=[n for n in G if n.endswith('.alt')]; feat('salt','sub %s by %s;'%(cls([n[:-4] for n in al]),cls(al)))
        ALT={n.replace('ampersand','uni0026')[:-4]:t for n,_,_,_,t in IN.ALT}; assert set(ALT)=={n[:-4] for n in al},set(ALT)^{n[:-4] for n in al}
        pl=[n for n in al if n[:-4] in ('A','E','M','N')]; ol=[n for n in al if n not in pl]
        feat('ss07','sub %s by %s;'%(cls([n[:-4] for n in pl]),cls(pl)),'Straight capitals A E M N'); feat('ss09','sub %s by %s;'%(cls([n[:-4] for n in ol]),cls(ol)),'Older shapes for a e y H T and the ampersand')
        for i,n in enumerate(al): feat('cv%02d'%(i+1),'sub %s by %s;'%(n[:-4],n),ALT[n[:-4]])
        os_=[n for n in G if n.endswith('.os')]; feat('onum','sub %s by %s;'%(cls([n[:-3] for n in os_]),cls(os_))); feat('lnum','sub %s by %s;'%(cls(os_),cls([n[:-3] for n in os_])))
    else:
        a('@FINB = %s;'%cls([gn(c) for c in M['ALT']['fin']])); a('@FINF = %s;'%cls([gn(c)+'.fin' for c in M['ALT']['fin']]))
        a('lookup fin { ignore sub @FINB\' @LETTER; sub @LETTER @FINB\' by @FINF; } fin;'); feat('ss01','lookup fin;','Tails: the last letter of a word grows one')
        pw=[n for n in G if n.endswith('.paw') and n!='orn.paw']; feat('ss02','sub %s by %s;'%(cls([n[:-4] for n in pw]),cls(pw)),'Muddy paws: every dot is a paw print')
        sw=[n for n in G if n.endswith('.swsh')]; b='sub %s by %s;'%(cls([n[:-5] for n in sw]),cls(sw)); a('lookup r_sw { %s } r_sw;'%b); feat('ss06','lookup r_sw;','Capitals sitting on their tails'); feat('swsh','lookup r_sw; lookup fin;')
        W=[('uwu','face_uwu'),('owo','face_owo'),('xwx','face_xwx'),('coon','face_coon')]; L=[]
        for w,g in W:
            if not has(g): continue
            a('lookup f_%s { sub %s by %s; } f_%s;'%(w,' '.join(w),g,w)); q=' '.join(x+"'" for x in w); L.append('lookup d_%s { ignore sub @LETTER %s; ignore sub %s @LETTER; sub %s; } d_%s;'%(w,q,q,' '.join([w[0]+"' lookup f_"+w]+[x+"'" for x in w[1:]]),w))
        L.append('lookup d_mix { sub uni003C uni0033 by face_heart; sub uni003A uni0033 by face_coon; sub o o by o_o.coon; } d_mix;'); feat('dlig','\n'.join(L))
    # shared
    sc=[n for n in G if n.endswith('.sc')]; feat('smcp','sub %s by %s;'%(cls([n[:-3] for n in sc]),cls(sc)))
    cs=[]
    for n in sc:
        b=n[:-3]; c=ord(b) if len(b)==1 else int(b[3:],16); u=gn(ord(chr(c).upper())) if len(chr(c).upper())==1 else None
        if u and has(u): cs.append((u,n))
    feat('c2sc','sub %s by %s;'%(cls([x for x,_ in cs]),cls([y for _,y in cs])))
    d=[gn(c) for c in dig]
    feat('tnum','sub %s by %s;'%(cls(d),cls([x+'.tf' for x in d]))); feat('pnum','sub %s by %s;'%(cls([x+'.tf' for x in d]),cls(d)))
    for t,s in (('sups','sups'),('subs','sinf'),('sinf','sinf'),('numr','numr'),('dnom','dnom')): feat(t,'sub %s by %s;'%(cls(d),cls([x+'.'+s for x in d])))
    feat('frac','lookup frac1 { sub %s by %s; sub uni002F by uni2044; } frac1;\nlookup frac2 { sub [uni2044 %s] %s\' by %s; } frac2;'%(cls(d),cls([x+'.numr' for x in d]),' '.join(x+'.dnom' for x in d),cls([x+'.numr' for x in d]),cls([x+'.dnom' for x in d])))
    if has('uni0030.zero'): feat('zero','sub uni0030 by uni0030.zero;')
    o=[ 'orn.'+k for k in M['orn']]; feat('ornm','sub %s by %s;'%(cls(list(low[:len(o)])),cls(o)))
    feat('calt','lookup cyc { lookupflag IgnoreMarks; sub @CYC1 @CYC1\' by @CYC2; } cyc;\nlookup cyc3 { lookupflag IgnoreMarks; sub @CYC2 @CYC1\' by @CYC3; } cyc3;')
    order=['ccmp','locl','frac','numr','dnom','smcp','c2sc','titl','hist','ss03','ss02','ss01','ss06','ss04','ss07','ss09','salt']+['cv%02d'%i for i in range(1,30)]+['onum','lnum','tnum','pnum','sups','subs','sinf','zero','ornm','dlig','liga','ss05','swsh','calt']
    if st=='R': order=['ccmp','locl','frac','numr','dnom','smcp','c2sc','tnum','pnum','sups','subs','sinf','zero','ornm','dlig','liga','ss01','ss06','swsh','ss02','calt']
    assert set(F)<=set(order),set(F)-set(order)
    skip={'ccmp','locl','calt','frac'}
    a('feature aalt { %s } aalt;'%' '.join('feature %s;'%t for t in order if t in F and t not in skip|{'dlig','liga','hist','titl','swsh','ss03','ss02','ss01','ss06','aalt'}))
    for t in order:
        if t not in F: continue
        a('feature %s {'%t)
        nm=[n for _,n in F[t] if n]
        if nm and t.startswith('ss'): a('  featureNames { name "%s"; };'%nm[0])
        if nm and t.startswith('cv'): a('  cvParameters { FeatUILabelNameID { name "%s"; }; };'%nm[0])
        for b,_ in F[t]: a(b)
        a('} %s;'%t)
    # positioning
    K=kerning(st,D,M)
    for _,s in K:
        for l in s:
            if l.startswith('@'): a(l)
    a('feature kern {'); 
    for _,s in K: a('\n'.join(l for l in s if not l.startswith('@')))
    a('} kern;')
    case=[gn(c) for c in '-\u2010\u2011\u2012\u2013\u2014\u00b7\u2022\u00ab\u00bb\u2039\u203a()[]{}@\u00a1\u00bf' if has(gn(c))]
    a('feature case { pos %s <0 %d 0 0>; } case;'%(cls(case),84 if st=='W' else 88)); a('feature cpsp { pos %s <%d 0 %d 0>; } cpsp;'%(cls([gn(c) for c in up]),(5,8)[st=='R'],(10,16)[st=='R']))
    r=lambda v:int(round(v))
    for n in marks: k=G[n][1]; a('markClass %s <anchor %d %d> @MK_%s;'%(n,r(k['mark'][0]),r(k['mark'][1]),k['cls']))
    B=[n for n in G if G[n][1] and 'top' in G[n][1]]; use=[k for k in ('top','bot','mid') if k in bycls]
    a('feature mark {'); 
    for k in use:
        a(' lookup mk_%s {'%k)
        for n in B: q=G[n][1][k]; a('  pos base %s <anchor %d %d> mark @MK_%s;'%(n,r(q[0]),r(q[1]),k))
        a(' } mk_%s;'%k)
    # accents that span two letters: over the seam between this letter and the next, clear of both
    XH=480 if st=='W' else 520
    for k,at in (('dtop',lambda n:(G[n][0],max(G[n][1]['top'][1],XH+110))),('dbot',lambda n:(G[n][0],min(G[n][1]['bot'][1],0)))):
        if k not in bycls: continue
        a(' lookup mk_%s {'%k)
        for n in B: q=at(n); a('  pos base %s <anchor %d %d> mark @MK_%s;'%(n,r(q[0]),r(q[1]),k))
        a(' } mk_%s;'%k)
    a('} mark;\nfeature mkmk {')
    for k,z in (('top','mtop'),('bot','mbot')):
        L=[n for n in bycls.get(k,[])]
        if not L: continue
        a(' lookup mm_%s {'%k)
        for n in L: q=G[n][1][z]; a('  pos mark %s <anchor %d %d> mark @MK_%s;'%(n,r(q[0]),r(q[1]),k))
        a(' } mm_%s;'%k)
    a('} mkmk;')
    lig=[n for n in G if ('_' in n and not n.endswith('.coon') and not n.startswith('face_'))]+(['o_o.coon']+[n for n in G if n.startswith('face_')] if st=='R' else [])
    a('table GDEF { GlyphClassDef %s, %s, %s, ; } GDEF;'%(cls([n for n in G if n not in marks and n not in lig]),cls(lig) if lig else '',cls(marks)))
    return '\n'.join(f)
if __name__=='__main__':
    for st in sys.argv[1:] or 'WR': t=program(st); open(O+f'{st}.fea','w').write(t); print(st,len(t))
