"""duployan.py STYLE OUT.ttf - builds the Duployan file from our own drawings, joining rules and places (rules/dupl/duployan.json, made by the programs beside it).
How the rules run: every letter first learns the state of what follows it (from the end of the word forwards); then the letters take their forms one after the other, each from the kind of the form before it and that state; then the letters in front of the one that stands on the line are marked; last, blank counters add up how far a word reaches out to both sides of its pen path, so that words keep their distance"""
import sys,os,time,json,pickle; import numpy as np; from collections import Counter,defaultdict
RULEDIR='/home/claude/w/rules/'
if RULEDIR not in sys.path: sys.path.append(RULEDIR)
from skb import read_oub; import ttf; from bb import Layout; from fontTools.ttLib import TTFont; from fontTools.otlLib import builder as OB; from fontTools.ttLib.tables import otTables as ot
from fontTools.ttLib.tables._g_l_y_f import Glyph,GlyphComponent
VER='1.300'; FAM={'W':'Wodewose','R':'Ringmend'}; FEAT=('rclt',); Q=80; CAP=32; SIDE=85; OUT_=os.environ.get('INKS','/home/claude/w/out/'); RULES=os.environ.get('DUPLOYAN','/home/claude/w/rules/dupl/duployan.json'); FONTS=os.environ.get('FONTS','/home/claude/w/fonts/')
SCR=('DFLT','dupl')
R1={int(c,16)+0x1bc00 for c in '02 04 05 06 07 09 0A 0B 0C 0E 0F 10 14 15 16 17 18 51 52 53 79'.split()}|set(range(0x1bc19,0x1bc41)); LINE={0x1bc03,0x1bc08,0x1bc0d,0x1bc11,0x1bc12,0x1bc13,0x1bc50}; FREE=set(range(0x1bc80,0x1bca0))
def rank(u): return 7 if u in R1 else 3 if u in LINE else 1 if u in FREE or u in(0x1bc00,0x1bc4f,0x1bc78) or 0x1bc70<=u<0x1bc78 else 5
def ty(u): return 'h' if u==0x1bc00 else ('H' if u<0x1bc90 else 'L') if u in FREE else 's' if 0x1bc70<=u<0x1bc78 else 'l'
def code(c): return int(c[:5],16)
def names(st):
    n=TTFont(f'{FONTS}{FAM[st]}-Regular.ttf')['name']; return {i:n.getDebugName(i) for i in (0,8,9,10,13,14)}
class Font:
    def __init__(s,st):
        s.t0=time.time(); s.st=st; s.D=json.load(open(RULES)); s.ink=dict(read_oub(f'{OUT_}{st}_NotoSansDuployan.oub')); s.gid=s.D['ink']; s.B=ttf.Builder(); s.B.add('.notdef',s.ink.get(s.gid['.notdef']),500); s.comp={}; s.box={}; s.q={}; s.cls={}
    def shape(s,name,q,uni=()):
        """a glyph made of the drawings of this form, set together"""
        parts=[(n if isinstance(n,str) else n[0],0 if isinstance(n,str) else n[1],0 if isinstance(n,str) else n[2]) for n in q]; bx=[]
        for n,x,y in parts:
            g=s.ink.get(s.gid[n])
            if g is None or not len(g.x): continue
            if 'i:'+n not in s.B.raw: s.B.add('i:'+n,g,0); s.comp['i:'+n]=None
            bx.append((int(g.x.min())+x,int(g.y.min())+y,int(g.x.max())+x,int(g.y.max())+y))
        b=(min(z[0] for z in bx),min(z[1] for z in bx),max(z[2] for z in bx),max(z[3] for z in bx)) if bx else (0,0,0,0)
        s.B.add(name,None,b[2]+SIDE,uni); s.comp[name]=[(('i:'+n),x,y) for n,x,y in parts if 'i:'+n in s.B.raw]; s.box[name]=b; s.q[name]=q; s.B.met[name]=(max(0,b[2]+SIDE),b[0]); s.B.bb=[min(s.B.bb[0],b[0]),min(s.B.bb[1],b[1]),max(s.B.bb[2],b[2]),max(s.B.bb[3],b[3])]
    def blank(s,name,adv=0,uni=()): s.B.add(name,None,adv,uni); return name
    # ------------------------------------------------------------ the glyphs
    def glyphs(s):
        """letters are named by their code, with a T behind it when they are thick; every one gets its plain glyph, blank ones for the states, and its forms"""
        d=s.D; s.nom={}; s.forms={}; s.kind={}; s.who={}; s.nr=d['states']; s.crossing=lambda c: 0x1bc70<=code(c)<0x1bc78; s.let=list(d['plain']); s.turn=list(d['shapes'])
        for c in s.let: n='L'+c; s.shape(n,d['plain'][c],() if c[-1]=='T' else (code(c),)); s.nom[c]=n; s.who[n]=c; s.cls[n]=3 if s.crossing(c) else 1
        s.st_={(c,r):'L%s.r%d'%(c,r) for c in s.turn for r in range(1,s.nr)}
        for c,k in d['kind'].items(): s.kind['L'+c]=k
        for c,v in d['carried'].items():      # letters that sit across the middle of another one
            for n,q in (('V'+c,v[0]),('V%s.e'%c,v[1])): s.shape(n,q[0]); s.cls[n]=3
        for u,n,k in ((0x1bc9c,'u1BC9C.o_cross',1),(0x1bc9d,'u1BC9D.dtls',1),(0x1bc9e,'u1BC9E.double',3),(0x1bc9f,'u1BC9F.chinook_period',1)): s.shape('L%X'%u,(n,),(u,)); s.cls['L%X'%u]=k
        s.groups=[[c+t for c in g for t in ('','T') if c+t in d['shapes']] for g in d['groups']]
    def out(s,g,k,r):
        """what a letter of the group g becomes behind the kind k (None: at the start of a word) before the state r: (form, its kind)"""
        return s.D['forms'][g][s.D['rows'][g][s.D['table'][g][0 if k is None else k+1]][r]]
    def form(s,c,l,n,mark):
        """the glyph for this letter in this form, leaving with the kind n (mark: a line across the letter before it)"""
        k=(c,l,None if mark else n)
        if k not in s.forms:
            g='F%d'%len(s.forms); s.forms[k]=g; s.shape(g,s.D['shapes'][c][l]); s.who[g]=c; s.cls[g]=3 if mark else 1
            if not mark: s.kind[g]=n
        return s.forms[k]
    # ------------------------------------------------------------ the rules
    def rules(s):
        K=range(len(s.D['kinds'])); own=s.D['kinds']      # kinds: 1 if a line across it counts as a letter of its own
        for g_,cs in enumerate(s.groups):
            for k in (None,*K):
                got={tuple(s.D['forms'][g_][i]) for i in set(s.D['rows'][g_][s.D['table'][g_][0 if k is None else k+1]])}
                for c in cs:
                    for l,n in sorted(got): s.form(c,l,n,s.crossing(c) and k is not None and not own[k])
        for n in 'ZDU': s.blank(n); s.cls[n]=1
        s.done=list(s.kind); s.leadof={}      # finished forms: the letters with one shape, and all the F glyphs that are no marks
        for g in list(s.done):
            if rank(code(s.who[g]))<7: n=g+'.l'; s.shape(n,s.q[g]); s.leadof[g]=n; s.who[n]=s.who[g]; s.cls[n]=1
        s.types()
        for (c,r),n in s.st_.items(): s.blank(n); s.cls[n]=3 if s.crossing(c) else 1
        for c in(0x200b,0x200c,0x200d,0x1bca0,0x1bca1,0x1bca2,0x1bca3): s.blank('u%X'%c,0,(c,))
        s.others(); s.order(); f=s.f=s.B.font(FAM[s.st]+' Duployan','Regular',VER,asc=950,desc=-300,names=names(s.st),post3=True,xh=500 if s.st=='W' else 520); s.lay=y=Layout(f); k=dict(feats=FEAT,scripts=SCR)
        y.single({'u200C':'Z','u1BCA2':'D','u1BCA3':'U'},**k)
        y.liga({('L'+c[:-1],'L1BC9D'):'L'+c for c in s.let if c[-1]=='T'},**k)
        big={'L'+c for c in s.let if c[:5] in s.D['carry']}; sm=list(s.D['carried']); ch={'L'+c for c in sm}; any_=set(s.nom.values())
        l1=y.liga({('u1BCA0','L'+c):'V'+c for c in sm}); l2=y.liga({('u1BCA0','L'+c):'V%s.e'%c for c in sm}); y.chain([([big],[{'u1BCA0'},ch],[any_],{0:l1}),([big],[{'u1BCA0'},ch],[],{0:l2})],**k)
        # 1. the state of the rest, from the end of the word
        sec=frozenset([n for c,n in s.nom.items() if s.crossing(c)]+[n for (c,r),n in s.st_.items() if s.crossing(c)]); see=defaultdict(set)
        for c in s.let:
            see[s.D['end'][c[:5]]].add(s.nom[c])
            if c in s.D['shapes']: [see[x].add(s.st_[c,r]) for r,x in enumerate(s.D['next'][c[:5]],1)]
        y.add('GSUB',[s.back({s.nom[c]:s.st_[c,r] for c in s.turn},[see[r]]) for r in sorted(see) if r],markset=sec,**k)
        # 2. the forms, from the beginning of the word
        drop=y.single({n:s.nom[c] for (c,r),n in s.st_.items()}); every={*s.nom.values(),*s.st_.values()}|set(s.kind); state=lambda c,r: s.st_[c,r] if r else s.nom[c]
        first={state(c,r):s.form(c,*s.out(g_,None,r),False) for g_,cs in enumerate(s.groups) for c in cs for r in range(s.nr)}
        one_=y.single(first); y.chain([([every],[set(first)],[],{}),([],[set(first)],[],{0:one_})],markset=sec,**k)
        subs=[]; outs={}; nr_=0
        for g_,cs in enumerate(s.groups):
            rows=defaultdict(list); sm=s.crossing(cs[0]); cols=[(s.D['rows'][g_][s.D['table'][g_][q+1]],sm and not own[q]) for q in K]
            for r in range(s.nr): rows[tuple((v[r],m) for v,m in cols)].append(r)
            def look(o):
                if (g_,o) not in outs: l,n=s.D['forms'][g_][o[0]]; outs[g_,o]=y.single({s.nom[c]:s.form(c,l,n,o[1]) for c in cs})
                return outs[g_,o]
            chunk=[]; size=0; todo=[]
            for v,rr in sorted(rows.items(),key=lambda z:z[1]):
                dflt=Counter(v).most_common(1)[0][0]; n=sum(o!=dflt for o in v)
                if chunk and size+n*6>52000: todo.append(chunk); chunk=[]; size=0
                chunk.append((v,rr,dflt)); size+=n*6
            todo.append(chunk)
            for chunk in todo:
                same_=defaultdict(list)
                for q in K: same_[tuple(v[q] for v,_,_ in chunk)].append(q)
                num={q:i for i,qs in enumerate(same_.values(),1) for q in qs}; ic={state(c,r):j for j,(v,rr,_) in enumerate(chunk,1) for c in cs for r in rr}
                sets=[[(i,look(o[j])) for i,o in enumerate(same_,1) if o[j]!=dflt]+[(None,look(dflt))] for j,(v,rr,dflt) in enumerate(chunk)]; nr_+=sum(map(len,sets)); subs.append(s.format2({g:num[q] for g,q in s.kind.items()},ic,sets,drop))
        y.add('GSUB',subs,markset=sec,**k); print('rules',nr_,'tables',len(subs),'forms',len(s.forms),round(time.time()-s.t0,1),flush=True)
        # 3. the letters in front of the one on the line
        rk={g:rank(code(s.who[g])) for g in s.done}; lead=set(s.leadof.values()); 
        for R in(7,5,3): y.add('GSUB',[s.back({g:n for g,n in s.leadof.items() if rk[g]<R},[{g for g in s.done if rk[g]==R}|lead])],flag=8,**k)
        un=y.single({n:g for g,n in s.leadof.items()}); y.chain([([set(s.done)],[lead],[],{0:un})],flag=8,**k)
        s.count(k)
        s.places(y); y.finish(s.cls); return s.finish()
    def back(s,m,after):
        x=ot.ReverseChainSingleSubst(); x.Format=1; ks=sorted(m,key=s.gm.__getitem__); x.Coverage=OB.buildCoverage(ks,s.gm); x.BacktrackCoverage=[]; x.BacktrackGlyphCount=0; x.LookAheadCoverage=[OB.buildCoverage(a,s.gm) for a in after]; x.LookAheadGlyphCount=len(after); x.Substitute=[m[g] for g in ks]; x.GlyphCount=len(ks); return x
    def format2(s,bc,ic,sets,drop):
        """behind a kind, a state gives a form; sets: for every kind of state [(kind behind which, lookup)], the last one for all the others"""
        x=ot.ChainContextSubst(); x.Format=2; x.Coverage=OB.buildCoverage(ic,s.gm); cd=lambda t,d: (setattr(t,'classDefs',d),t)[1]; x.BacktrackClassDef=cd(ot.BacktrackClassDef(),bc); x.InputClassDef=cd(ot.InputClassDef(),ic); x.LookAheadClassDef=cd(ot.LookAheadClassDef(),{}); x.ChainSubClassSet=[None]
        for v in sets:
            q=ot.ChainSubClassSet(); q.ChainSubClassRule=[]
            for i,l in v:
                r=ot.ChainSubClassRule(); r.Backtrack=[] if i is None else [i]; r.BacktrackGlyphCount=len(r.Backtrack); r.Input=[]; r.InputGlyphCount=1; r.LookAhead=[]; r.LookAheadGlyphCount=0; r.SubstLookupRecord=[]
                for n in (drop,l): e=ot.SubstLookupRecord(); e.SequenceIndex=0; e.LookupListIndex=n; r.SubstLookupRecord.append(e)
                r.SubstCount=2; q.ChainSubClassRule.append(r)
            q.ChainSubClassRuleCount=len(q.ChainSubClassRule); x.ChainSubClassSet.append(q)
        x.ChainSubClassSetCount=len(x.ChainSubClassSet); return x
    # ------------------------------------------------------------ how far a word reaches out
    def pen(s):
        """for every finished form: where the pen comes in, how far it goes, in the frame of joined letters"""
        P=s.D['places']; ex,en=P['l l out'],P['l l in']; s.pen_={}; mid=lambda v: int(np.median(v)) if len(v) else 0; nm=s.main; t=s.ty; gs=[*s.done,*[g for g in s.forms.values() if s.cls[g]==3]]; ls=[nm(g) for g in s.done if t(g)=='l']; both=[g for g in s.done if nm(g) in en and nm(g) in ex]
        c0=int(np.percentile([en[nm(g)][0]-s.box[g][0] for g in both],3)); ex={n:x-c0 for n,(x,y) in ex.items()}; en={n:x-c0 for n,(x,y) in en.items()}; dist=lambda a,b: mid([a[n]-b[n][0] for n in ls if n in a and n in b])
        shift={a:(dist(ex,P['* %s out'%a]),dist(en,P['%s l in'%a])) for a in 'HLh'}; ws=dist(ex,P['l s out']); vs=dist(en,P['s0 l in'])      # signs that stand free and lines across, seen from the letters
        for g in gs:
            n=nm(g); a=t(g); b=s.box[g]
            if a in 'HLh': e,l=P['* %s in'%a].get(n,(b[0],0))[0]+shift[a][0],P['%s l out'%a].get(n,(b[2],0))[0]+shift[a][1]
            elif s.cls[g]==3: e=l=P['l s in'].get(n,((b[0]+b[2])//2,0))[0]+ws
            elif a=='s': e=l=P['s0 l out'].get(n,(b[2],0))[0]+vs
            else: e=en.get(n,b[0]); l=ex.get(n,e)
            s.pen_[g]=(round((l-e)/Q),max(-CAP,min(CAP,round((e-b[0])/Q))),max(-CAP,min(CAP,round((b[2]-l)/Q))))      # step, reach to the left of the coming in, reach to the right of the going out
    def main(s,g): q=s.q[g][0]; return q if isinstance(q,str) else q[0]
    def ty(s,g):
        u=code(s.who[g]); return 'h' if u==0x1bc00 else ('H' if u<0x1bc90 else 'L') if u in FREE else 's' if 0x1bc70<=u<0x1bc78 else 'l'
    def types(s):
        s.pen(); s.tt={}
        s.pen_.update({'D':(0,0,0),'U':(0,0,0)})
        for v in sorted(set(s.pen_.values())): n='t%d'%len(s.tt); s.tt[v]=s.blank(n); s.cls[n]=3
        for g,n in s.leadof.items(): s.pen_[n]=s.pen_[g]
        s.S=[s.blank('s')]+[s.blank('s.l%d'%i) for i in range(CAP+1)]+[s.blank('s.r%d'%i) for i in range(CAP+1)]; s.Bg=[s.blank('b')]+[s.blank('b.l%d'%i) for i in range(CAP+1)]; s.E_=[s.blank('e')]+[s.blank('e.r%d'%i) for i in range(CAP+1)]
        s.cls.update({n:3 for n in s.S+s.Bg+s.E_}); s.W=[s.blank('w%d'%i,i*Q) for i in range(2*CAP+1)]; s.cls.update({n:1 for n in s.W}); print('counter types',len(s.tt))
    def count(s,k):
        y=s.lay; cnt=frozenset(s.S+s.Bg+s.E_+list(s.tt.values())); T=lambda f: {n for v,n in s.tt.items() if f(*v)}; tt=set(s.tt.values())
        y.multiple_=None
        m={g:['s',g,s.tt[v]] for g,v in s.pen_.items()}; ks=sorted(m,key=s.gm.__getitem__); y.add('GSUB',[OB.buildMultipleSubstSubtable({g:m[g] for g in ks[i:i+3000]}) for i in range(0,len(ks),3000)],**k)
        top={'L1BC9E'}|{n for n in s.B.raw if n[0]=='V'}; toE=y.multiple({t:[t,'e'] for t in tt|top}); toB=y.single({'s':'b'}); y.chain([([],[tt|top],[{'s'}|top],{}),([tt|top],[top],[],{0:toE}),([],[tt],[],{0:toE})],markset=cnt|top,**k); y.chain([([tt],[{'s'}],[],{}),([],[{'s'}],[],{0:toB})],markset=cnt,**k)
        # to the left, from the end: reach before a letter = the greater of its own and what comes behind it less its step
        l_=lambda i: {'s.l%d'%i}; subs=[]; steps=sorted({v[0] for v in s.tt})
        for i in range(CAP+1):
            pair={'s':'s.l%d'%i,'b':'b.l%d'%i}
            for d in steps:
                j=i+d; a=T(lambda D,e,r: D==d and max(e,0)<i)
                if a and 0<=j<=CAP: subs.append(s.back(pair,[a,l_(j)]))
                a=T(lambda D,e,r: D==d and max(e,0)==i)
                if a: subs.append(s.back(pair,[a,{'s','e'}|{'s.l%d'%q for q in range(0,min(CAP,j)+1)}]))
        y.add('GSUB',subs,flag=2,markset=cnt,**k); n1=len(subs)
        es=sorted({v[1] for v in s.tt}); rl=[]
        for e in es: z=y.single({'b.l%d'%i:'w%d'%max(0,i-e if i or e>0 else 0) for i in range(CAP+1)}); rl.append(([],[{'b.l%d'%i for i in range(CAP+1)}],[T(lambda D,E_,r: E_==e)],{0:z}))
        y.chain(rl,flag=2,markset=cnt,**k)
        # to the right, from the beginning
        put=[y.single({**{n:'s.r%d'%i for n in s.S if '.r' not in n},'e':'e.r%d'%i}) for i in range(CAP+1)]; inp={n for n in s.S if '.r' not in n}|{'e'}; rl=[]; last_=[]
        for i in range(CAP+1):
            for d in steps:
                j=i+d; a=T(lambda D,e,r: D==d and max(r,0)<i)
                if a and 0<=j<=CAP: rl.append(([{'s.r%d'%j},a],[inp],[],{0:put[i]}))
                a=T(lambda D,e,r: D==d and max(r,0)==i)
                if a and j>=0: rl.append(([{'s.r%d'%q for q in range(0,min(CAP,j)+1)},a],[inp],[],{0:put[i]}))
            a=T(lambda D,e,r: max(r,0)==i)
            if a: last_.append(([a],[inp],[],{0:put[i]}))      # the first letter of a word
        rl+=last_
        y.chain(rl,flag=2,markset=cnt,**k); rs=sorted({v[2] for v in s.tt}); r2=[]
        for r in rs: z=y.single({'e.r%d'%i:'w%d'%max(0,i-r if i or r>0 else 0) for i in range(CAP+1)}); r2.append(([T(lambda D,e,R_: R_==r)],[{'e.r%d'%i for i in range(CAP+1)}],[],{0:z}))
        y.chain(r2,flag=2,markset=cnt,**k); print('counter rules',n1,len(rl),round(time.time()-s.t0,1),flush=True)
    # ------------------------------------------------------------ places
    def places(s,y):
        P=s.D['places']; A=lambda p: OB.buildAnchor(round(p[0]),round(p[1])); k=dict(scripts=SCR); lead=set(s.leadof.values()); done=set(s.done); both=[g for g in s.gm if g in done|lead]; nm=s.main; t=s.ty; far=lambda g: (s.box[g][2]+SIDE,0); near=lambda g: (s.box[g][0]-SIDE,0); miss=Counter()
        def table(exits,entries):
            x=ot.CursivePos(); x.Format=1; d={}
            for g,p in entries.items(): d.setdefault(g,[None,None])[0]=p
            for g,p in exits.items(): d.setdefault(g,[None,None])[1]=p
            ks=sorted(d,key=s.gm.__getitem__); x.Coverage=OB.buildCoverage(ks,s.gm); x.EntryExitRecord=[]
            for g in ks: r=ot.EntryExitRecord(); r.EntryAnchor=A(d[g][0]) if d[g][0] else None; r.ExitAnchor=A(d[g][1]) if d[g][1] else None; x.EntryExitRecord.append(r)
            x.EntryExitCount=len(ks); return x
        def pick(what,g,other):
            p=P[what].get(nm(g))
            if p is None: miss[what]+=1; return other(g)
            return p
        by=defaultdict(list); [by[nm(g)].append(g) for g in both]
        def subs(left):
            o=[]; is_=lambda ns: [g for n in ns for g in by.get(n,())]
            for a,v in s.D['odd']: o.append(table({g:(0,0) for g in is_(a) if g in left},{g:(-x,-y) for b,(x,y) in v for g in is_(b)}))      # single pairs with a distance of their own
            step={'D':(0,-1040),'U':(0,1040)} if left is done else {}; ins=[g for g in both if t(g)=='l']
            o.append(table({**{g:pick('l l out',g,far) for g in left if t(g)=='l'},**step},{**{g:pick('l l in',g,near) for g in ins},'D':(0,0),'U':(0,0)}))
            o.append(table({g:pick('s0 l out',g,far) for g in left if t(g)=='s'},{g:pick('s0 l in',g,lambda g: pick('l l in',g,near)) for g in ins}))
            for a in 'HLh':
                o.append(table({g:pick(('s0 ' if t(g)=='s' else '* ')+a+' out',g,far) for g in left},{g:pick('* %s in'%a,g,near) for g in both if t(g)==a}))
                o.append(table({g:pick(a+' l out',g,far) for g in left if t(g)==a},{g:pick(a+' l in',g,near) for g in ins}))
            return [x for x in o if any(r.ExitAnchor for r in x.EntryExitRecord) and any(r.EntryAnchor for r in x.EntryExitRecord)]
        y.add('GPOS',subs(lead),flag=1|8,feats=('curs',),**k); y.add('GPOS',subs(done),flag=8,feats=('curs',),**k)
        m={g:(0,pick('l s in',g,lambda g:((s.box[g][0]+s.box[g][2])/2,0))) for g in s.forms.values() if s.cls[g]==3}; base={g:{0:pick('l s out',g,lambda g:((s.box[g][0]+s.box[g][2])/2,(s.box[g][1]+s.box[g][3])/2))} for g in both}
        y.markbase(m,base,feats=('mark',),**k); dbl=s.D['double']; b2={}; of=defaultdict(dict)
        for q,v in dbl.items(): c,l=q.split(' ',1); of[c][l]=v
        lab={g:l for (c,l,n),g in s.forms.items()}; lab.update({n:lab[g] for g,n in s.leadof.items() if g in lab})
        for g in both:
            d=of.get(s.who[g][:5]); d=d and (d.get(lab.get(g,'')) or next(iter(d.values())))
            if d: b2[g]={0:(d[1],d[2])}
        y.markbase({'L1BC9E':(0,(0,0))},b2,feats=('mark',),**k)
        y.markbase({n:(0,(-q[1][0],-q[1][1])) for c,v in s.D['carried'].items() for n,q in (('V'+c,v[0]),('V%s.e'%c,v[1]))},{g:{0:s.D['carry'][s.who[g][:5]]} for g in both if s.who[g][:5] in s.D['carry']},feats=('mark',),**k)
        off={c:v for c,v in s.D['off'].items() if rank(code(c))==1}      # letters that stand off the line when nothing in the word stands on it
        y.push([([set(both)],{g for g in done if s.who[g][:5] in off},[],(0,0))]+[([],{g for g in done if s.who[g][:5]==c},[],(0,v)) for c,v in off.items()],flag=8,feats=('mark',),**k); print('places not known',dict(miss))
    # ------------------------------------------------------------ the file
    def order(s):
        """glyphs in an order that keeps the tables short: same kind side by side"""
        o=s.B.order; key={n:i for i,n in enumerate(o)}; k2=lambda n: (0,key[n]) if n not in s.forms_set else (1,s.kind.get(n,9999),s.pen_.get(n,()),key[n]); s.forms_set=set(s.forms.values()); s.B.order=['.notdef']+sorted((n for n in o if n!='.notdef'),key=k2); s.gm={n:i for i,n in enumerate(s.B.order)}
    def others(s):
        """space, hyphen and a few signs, from our own Regular"""
        class G: pass
        have=set(s.B.cm)
        for v,cs in (('-Regular',(0x20,0xa0,0x2d,0x25cc)),):
            f=TTFont(FONTS+FAM[s.st]+v+'.ttf'); cm=f.getBestCmap(); gl=f['glyf']
            for c in cs:
                if c not in cm: print('not there: %X'%c); continue
                a=f['hmtx'][cm[c]][0]; q=gl[cm[c]]; g=None
                if q.numberOfContours: p,e,fl=q.getCoordinates(gl); g=G(); p=np.array(p); g.x,g.y=p[:,0].astype(np.int16),p[:,1].astype(np.int16); g.ends=np.array(e,np.uint16); g.on=np.array(fl,np.uint8)&1; g.adv=a
                n='u%X'%c; s.B.add(n,g,a,(c,)); s.cls[n]=1
    def finish(s):
        f=s.f; gl=f['glyf']; ncp=0; C=lambda a: None
        for n,p in s.comp.items():
            if not p: continue
            g=Glyph(); g.numberOfContours=-1; g.components=[]
            for i,(m,x,y) in enumerate(p): c=GlyphComponent(); c.glyphName=m; c.x,c.y=x,y; c.flags=0x0002|(0x0200 if 0 else 0); g.components.append(c)
            g.xMin,g.yMin,g.xMax,g.yMax=s.box[n]; gl.glyphs[n]=g
        m=f['maxp']; m.maxComponentDepth=1; m.maxComponentElements=max(len(p) for p in s.comp.values() if p); cnt={}
        for n,p in s.comp.items():
            if p: a=[(lambda g:(len(g.x),len(g.ends)))(s.ink[s.gid[q[0][2:]]]) for q in p]; m.maxCompositePoints=max(m.maxCompositePoints,sum(z[0] for z in a)); m.maxCompositeContours=max(m.maxCompositeContours,sum(z[1] for z in a))
        return f
def make(st,out,keep=False):
    F=Font(st); F.glyphs(); f=F.rules(); f.save(out); print(out,os.path.getsize(out),'bytes',len(f.getGlyphOrder()),'glyphs',len(f.getBestCmap()),'characters',round(time.time()-F.t0,1),flush=True)
    if keep: pickle.dump(dict(order=f.getGlyphOrder(),q=F.q,who=F.who,box=F.box,tt={n:v for v,n in F.tt.items()}),open(out[:-3]+'pkl','wb'))      # for rules/dupl/check.py
if __name__=='__main__': make(*sys.argv[1:3],keep=len(sys.argv)>3)
