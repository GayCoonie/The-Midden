exec(open('/home/claude/w/rules/ar3.py').read())
CL={g:3 if g in marks else 1 for g in o[1:]}; L.finish(CL); N=Shaper(data(n)); W=[w for w in words() if all(ord(c) in A or c in Z+'\u200c' for c in w) and any(ord(c) in LE for c in w)]; print('words',len(W)); C=Counter(); bad=[]; R=random.Random(1)
def t1(k,s):
    a,b=[x for x in S(s) if x[0]!=zid],[x for x in N(s) if x[0]!=zid]; g=[x[0] for x in a]==[x[0] for x in b]; C[k]+=1; C[k+': same']+=g
    if not g and sum(b[0]==k for b in bad)<6: bad.append((k,s,['%X'%ord(c) for c in s],[o[x[0]] for x in a],[o[x[0]] for x in b]))
for w in W: t1('words',w)
MN=[c for c in A if CAT[c]=='Mn' and c<0x660]
for _ in range(20000): t1('random letters',''.join(chr(R.choice(LE)) for _ in range(R.randint(2,7))))
for _ in range(20000): t1('random letters and vowel signs',''.join(chr(R.choice(LE))+(chr(R.choice(MN)) if R.random()<.5 else '')+(chr(R.choice(MN)) if R.random()<.2 else '') for _ in range(R.randint(2,7))))
print(dict(C)); [print(b) for b in bad]; print(round(time.time()-t0,1))
