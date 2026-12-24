"""machine.py - Duployan, step 8: the table of fill.py as a machine that a font can run. Every form of a letter carries one number, its kind of leaving; the next form follows from the letter, that number and the state of the rest"""
import fill as fill_; from fill import *
def machine():
    P=pickle.load(open(WORK+'fill.pkl','rb')); F,K,lab,KD=P['F'],P['K'],P['lab'],P['KIND']; K_of={p:i for i,v in enumerate(K) for p in v}; n1=max(KD.values())+1; fill_.KIND.update(KD)
    mem={}      # kind -> what a loop behind it remembers
    for i,v in enumerate(K): mem[i]='m%d'%i if i<n1 else Counter(p[2] for p in v if loop(p)).most_common(1)[0][0]
    by=defaultdict(Counter); [by[p[:2]].update([i]) for p,i in K_of.items() if loop(p)]
    tang={p for p in K_of if isinstance(p,tuple) and p[0] in TANG}
    def nxt(k,c,l):
        """kind of leaving of this form behind a form of the kind k (None: the word begins)"""
        if c not in var: return K_of.get('f%d'%PK[c],0)
        if c in SEC and k is not None and not k[1]: return k
        if 'circle' in l:
            p=(GR[c],l,mem[k[0]] if k else 'm0'); return K_of[p] if p in K_of else by[p[:2]].most_common(1)[0][0] if p[:2] in by else 0
        return K_of.get((GR[c],l),0)
    start=K_of['|']; F2={}; row=defaultdict(Counter)
    for (g_,k,r),l in F.items(): row[g_,r][l]+=1
    best={q:v.most_common(1)[0][0] for q,v in row.items()}
    def pick(k,c,r): return F.get((GR[c],k[0] if k else start,r)) if (GR[c],k[0] if k else start,r) in F else best.get((GR[c],r),'')
    def step(k,c,r):
        l=pick(k,c,r) if c in var else ''
        if c in var and (c,l) not in lab: l=best.get((GR[c],r),'')
        if c in var and (c,l) not in lab: l=next((m for d,m in lab if d==c and m==''),None) or next(m for d,m in lab if d==c)
        n=nxt(k,c,l); return l,(n if isinstance(n,tuple) else (n,c in var and GR[c] in TANG))
    return step,lab,K,P
if __name__=='__main__':
    step,lab,K,P=machine(); test=split()[0]; same_=lambda a,b: agree(a[0],b[0]) and [(same[z[0]],*z[1:]) for z in a[1:]]==[(same[z[0]],*z[1:]) for z in b[1:]]
    n=ok=0; bad=Counter()
    for s,x in test:
        if any(not q or q[0].startswith('uni25CC') for q in x): continue
        r=rests(s); k=None; w=[]
        for i,c in enumerate(s):
            l,k=step(k,c,r[i])
            if c in var and not same_(lab[c,l],x[i]): w.append(i)
        n+=1; ok+=not w
        if w: bad['%X'%ord(s[w[0]])]+=1
    print('words right %.4f of %d'%(ok/n,n),bad.most_common(8))
