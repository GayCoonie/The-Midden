"""report.py FILE ... - turns what final.py printed for the volumes of both families into one table for docs/CHECKS.md. Each figure is the lower one of the two families"""
import sys,re; from fontTools import unicodedata as UD
D={}
for f in sys.argv[1:]:
    for l in open(f,encoding='utf8'):
        m=re.match(r'(\S+) (\w{4}) ((?:word|syllable|ordinary|wild) .*)',l)
        if not m: continue
        for k,a,b in re.findall(r'(word|syllable|ordinary|wild) ([\d.]+) placed ([\d.]+)',m[3]): d=D.setdefault((UD.script_name(m[2]).replace('_',' '),m[1]),{}).setdefault(k,[1,1]); d[0]=min(d[0],float(a)); d[1]=min(d[1],float(b))
per=lambda v: '–' if v is None else '100' if v>=.99995 else f'{100*v:.2f}'.rstrip('0').rstrip('.')
two=[n for n,_ in D]; rows=[]; full=[]
for (n,src),d in sorted(D.items()):
    v=[d.get(k,[None])[0] for k in('word','syllable','ordinary','wild')]; p=min(q[1] for k,q in d.items() if k!='wild')
    if all(x is None or x>=.9995 for x in v) and p>=.9995: full.append(n); continue
    rows.append(f"| {n}{' ('+src+')' if two.count(n)>1 else ''} | "+' | '.join(map(per,v))+f' | {per(p)} |')
print('| Script | Real words | Syllables | Made-up words | Wild strings | Marks in place |\n| --- | --- | --- | --- | --- | --- |'); print('\n'.join(rows)); print(f"\nThe figures are percentages. {len(full)} more scripts give the same result in 99.95% of all texts or more, shapes and places alike: {', '.join(full)}.")
