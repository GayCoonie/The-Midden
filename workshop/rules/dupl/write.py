"""write.py OUT.json - Duployan, step 11: everything that code/duployan.py needs, in one file: letters, states, the table of forms, the shapes of the forms, the places"""
import json; from machine import *
def main(out):
    step,lab,K,P=machine(); at=pickle.load(open(WORK+'spots.pkl','rb')); over=pickle.load(open(WORK+'overlap.pkl','rb')); L=[chr(c) for c in Z['L']]; nr=len(states); u=lambda c:'%X'%ord(c); rep={}; [rep.setdefault(GR[c],[]).append(c) for c in L if c in var]
    kinds=[]; ix={}; kd={}
    def num(k):
        if k not in ix: ix[k]=len(kinds); kinds.append(k)
        return ix[k]
    for c in L:
        if c not in var: kd[u(c)]=num(step(None,c,0)[1])
    tab={g_:[] for g_ in rep}; labels={g_:{} for g_ in rep}; rows={g_:{} for g_ in rep}; i=-1
    while i<len(kinds):
        k=None if i<0 else kinds[i]
        for g_,cs in rep.items():
            v=[]
            for r in range(nr): l,n=step(k,cs[0],r); v.append(labels[g_].setdefault((l,num(n)),len(labels[g_])))
            v=tuple(v); tab[g_].append(rows[g_].setdefault(v,len(rows[g_])))
        i+=1
    # shapes
    lb={(c,0,l):q for (c,l),q in lab.items()}; lb.update({(c,1,l):q for (c,l),q in at['thick'].items()}); thick=sorted({c for c,_ in at['thick']}); iso={}; off={}
    for d in (A,B,D):
        for k,(x,_) in d.items():
            if len(k)==1: iso[u(chr(k[0]))]=form(x[0]); off[u(chr(k[0]))]=x[0][0][2]
    def shape(c,t,l): return lb.get((c,t,l)) or next((v for (d,e,m),v in lb.items() if d==c and e==t and m.split('._')[0]==l.split('._')[0]),None) or lb.get((c,t,'')) or next((v for (d,e,m),v in lb.items() if d==c and e==t),None) or iso[u(c)]
    forms={}
    for g_,cs in rep.items():
        for c in cs:
            for t in(0,1):
                if t and c not in thick: continue
                forms[u(c)+'T'*t]={l:shape(c,t,l) for l,_ in labels[g_]}
    plain={u(c):iso[u(c)] for c in L}; plain.update({u(c)+'T':shape(c,1,'') for c in thick})
    names={(q[0] if isinstance(q[0],str) else q[0][0]) for q in [*plain.values(),*(q for d in forms.values() for q in d.values())]}
    twins=defaultdict(list); [twins[v].append(n) for n,v in same.items()]
    def find(d,n):
        if n in d: return d[n]
        m=next((m for m in twins.get(same.get(n),()) if m in d and agree(m,n)),None); return d[m] if m else None
    places={}
    for k,(ex,en) in at['R'].items():
        if k[0][0]=='+': continue
        for w,d in (('out',ex),('in',en)): places[' '.join((k[0],k[1],w))]={n:p for n in sorted(names) for p in [find(d,n)] if p}
    like_=lambda m: [n for n in sorted(names) if n==m or (n in same and same[n]==same.get(m) and agree(n,m))]
    odd=[(like_(p),[(like_(m),xy) for m,xy in v.items()]) for p,v in at['odd'].items()]; odd=[(a,[(b,xy) for b,xy in v if b]) for a,v in odd if a]
    ids={n:i for i,n in enumerate(o)}; every=set()
    def walk(z):
        if isinstance(z,str): every.add(z) if z in ids else None
        elif isinstance(z,dict): [walk(v) for v in z.values()]
        elif isinstance(z,(list,tuple)): [walk(v) for v in z]
    [walk(z) for z in (plain,forms,at['dbl'],over['small'],over['last'],['u1BC9D.dtls','u1BC9E.double','u1BC9C.o_cross','u1BC9F.chinook_period','.notdef'])]
    J=dict(ink={n:ids[n] for n in sorted(every)},letters=[u(c) for c in L],groups=[[u(c) for c in cs] for cs in rep.values()],states=nr,end={u(c):one[c] for c in L},next={u(c):[g[c,r] for r in range(1,nr)] for c in L if c in var},kinds=[int(k[1]) for k in kinds],kind={**kd,**{u(c)+'T':kd[u(c)] for c in thick if c not in var}},
        forms=[[[l,n] for l,n in labels[g_]] for g_ in rep],rows=[[list(v) for v in rows[g_]] for g_ in rep],table=[tab[g_] for g_ in rep],plain=plain,shapes=forms,places=places,odd=odd,off={c:y for c,y in off.items() if y},
        double={u(c)+' '+l:v for (c,l),v in at['dbl'].items()},carry={u(c):v for c,v in over['big'].items()},carried={u(c):[over['small'][c],over['last'][c]] for c in over['small'] if over['last'][c]})
    json.dump(J,open(out,'w'),separators=(',',':'),ensure_ascii=False); print(out,os.path.getsize(out),'kinds',len(kinds),'rows',sum(map(len,J['rows'])),'names',len(names),{k:len(v) for k,v in places.items()})
if __name__=='__main__': main(sys.argv[1])
