import sys
from place import *
n,sc=sys.argv[1].split(':'); s=load(n,sc); s.texts(50); N=s.build(); R=random.Random(9); C=Counter(); ex={}; ok=0; n_=4000
s.look(s.texts(3000)) if False else None
for i in range(n_):
    t=s.plain(R); a,b=s.S.v(t),N.v(t)
    if a==b: ok+=1; continue
    for i1,i2,j1,j2 in learn2.edits(b,a): k=(' '.join(b[i1:i2]),' '.join(a[j1:j2])); C[k]+=1; ex.setdefault(k,(t.encode('unicode_escape').decode(),' '.join(a)))
print(ok/n_,sum(C.values()),len(C))
for k,v in C.most_common(int(sys.argv[2])): print(v,k,ex[k])
