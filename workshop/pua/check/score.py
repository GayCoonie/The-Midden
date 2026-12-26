import json,os,re,sys
num=lambda v:int(re.match(r'\d+',str(v)).group()) if re.match(r'\d+',str(v)) else 0
for x in 'gir':
    K=json.load(open(f'/tmp/pua/key{x}.json')); A={}; F=M=X=N=0; out=[]
    for a in 'ABC':
        t=open(f'/home/claude/blind{x}/answers/{a}.json').read()
        for v in json.loads(t[t.index('['):t.rindex(']')+1]): A[f'{a}/{str(v["picture"])[:2].zfill(2)}']=v
    for k in sorted(K):
        _,key,info=K[k]; a=A.get(k)
        if a is None: print(k,key,'no answer'); continue
        ch={num(w):c for w,c in info['changed'].items()}; di={num(v.get('word')):v.get('what','') for v in a.get('different') or []}; un={num(v.get('word')):v.get('why','') for v in a.get('unsure') or []}; na=a.get('unnatural') or []
        m=[w for w in ch if w not in di]; f=[w for w in di if w not in ch]; F+=len(ch)-len(m); M+=len(m); X+=len(f); N+=len(info['words'])
        if m or f or na or [w for w in un if w not in ch]: out.append(f'  {k} {key} {a.get("legible")} | missed '+' '.join(f'{w}{"?" if w in un else ""}({ch[w][2]})' for w in m)+' | false '+' ; '.join(f'{w}[{info["words"][w-1]}]: {di[w][:150]}' for w in f)+' | unsure '+' ; '.join(f'{w}: {t[:90]}' for w,t in un.items() if w not in ch)+(' | unnat '+str(na)[:150] if na else ''))
    print('==',x,'words',N,'changed',F+M,'found',F,'missed',M,'false',X); print('\n'.join(out))
