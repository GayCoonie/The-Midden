"""fixrules.py - repairs to the stored rules, made when they are read (the files in sol/ stay as they are). Found and written for the font Fieldhand on 24 December 2026, the same for every font of the family.
Lao: uni0EB1.center, the sign in ເ◌ັ◌ (ເປັນ, ເຫັນ), was taken for a letter: it had a width and stood on the next letter. It stands 151 units further left than the plain sign, and what stands on it 28 units further right.
pairs.json: 1,708 pairs of a letter and a sign that the learned texts did not contain (most of them Telugu). pairs2.json: a sign on another sign.
miao.json: 33 classes of places for every vowel, letter and tone position instead of the pairs that were in the learned texts."""
import sys,os,json; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.append(HERE)
import book
D=HERE+'/repairs/'; load0=book.load; PAIRS=json.load(open(D+'pairs.json')); PAIRS2={k:v for k,v in json.load(open(D+'pairs2.json')).items() if 'Arab' not in k}
def lao(d):
    g,h='uni0EB1.center','uni0EB1'; d['marks'].add(g); p=d['place']; c,(x,y)=p['own'][h]; p['own'][g]=(c,(x+151,y)); n=0
    for k in [p['K2'],*[s[1:] for s in p.get('sides',())]]:
        for t in k:
            for q in (t if isinstance(t,list) else [t]):
                if isinstance(q,dict) and h in q and g not in q and isinstance(q[h],(tuple,list)) and len(q[h])==2 and not isinstance(q[h][1],(tuple,list)): q[g]=(q[h][0]+28,q[h][1]); n+=1
    d['wide']={a:b for a,b in d.get('wide',{}).items() if a!=g}; return n
def miao(d):
    q=json.load(open(D+'miao.json')); p=d['place']; old={g:v for g,v in p['own'].items() if g not in q['own']}; n=len(q['K']); used=sorted({v[0] for v in old.values()}); K=[{b:tuple(v) for b,v in k.items()} for k in q['K']]+[p['K'][i] for i in used]
    p['own']={**{g:(k,tuple(o)) for g,(k,o) in q['own'].items()},**{g:(n+used.index(k),o) for g,(k,o) in old.items()}}; p['K']=K; p['nudge']=[]; d['marks']|=set(q['own']); return len(old)
FIX={'liv_Laoo.json':lao,'liv_Plrd.json':miao}
def pairs(d,L,own,K):
    p=d['place']; n=0
    for g,b,x,y in L:
        k=p[K][p[own][g][0]]
        if b not in k: k[b]=(x,y); n+=1
    return n
def load(p):
    d=load0(p); n=os.path.basename(str(p)); f=FIX.get(n)
    if not isinstance(d,dict) or 'place' not in d: return d
    if n in PAIRS: pairs(d,PAIRS[n],'own','K')
    if n in PAIRS2: pairs(d,PAIRS2[n],'own2','K2')
    if f: f(d)
    return d
def install(): book.load=load
if __name__=='__main__':
    install(); t=0; import glob
    for p in sorted(glob.glob(HERE+'/sol/*_*.json')):
        n=os.path.basename(p)
        if n in PAIRS or n in PAIRS2 or n in FIX:
            a,b=load0(p),load(p); c=lambda d,K: sum(map(len,d['place'].get(K,()) or ())); print(n,'places',c(a,'K'),'->',c(b,'K'),'| signs on signs',c(a,'K2'),'->',c(b,'K2'),'| signs',len(a['marks']),'->',len(b['marks']))
