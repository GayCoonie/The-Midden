"""grid.py WORDS.json OUT.json [SCRIPT ...] - every short syllable of the scripts that join consonants, laid out in full instead of picked at random: each letter with each sign and end sign, each pair of letters with each sign,
and each group of three or more letters that the dictionaries know, with each sign. lastwords.py and everyword.py take them like words"""
import sys,json,re; from place import *
def grid(sc,W):
    s=load(HOME.get(sc,'liv'),sc); nm=lambda c: NAME.get(ord(c),''); cs=[chr(c) for c in s.cs]; H=s.K['H'] or [next((c for c in cs if re.search('VIRAMA|HALANT|COENG',nm(c))),'')]; h=H[0]; use=Counter(c for w in W for c in w) if len(W)>300 else Counter({c:9 for c in cs})      # without a dictionary every letter counts
    C=[c for c in cs if CAT[ord(c)]=='Lo' and 'LETTER' in nm(c) and use[c]>=3 and c not in s.K['V']]; V=[c for c in cs if CAT[ord(c)][0]=='M' and 'VOWEL SIGN' in nm(c) and use[c]>=3]; E=[c for c in cs if CAT[ord(c)][0]=='M' and use[c]>=3 and c not in V and c not in H and 'NUKTA' not in nm(c)]; dot=[c for c in cs if 'NUKTA' in nm(c) and use[c]>=3]
    last=[h[:1]] if 'COENG' not in nm(h[:1]) else []; end=['']+V+E+last; two=[v+e for v in V for e in E]; ra=[c+h for c in C if re.search(r'LETTER RA$',nm(c))]
    pat=re.compile('(?:[%s][%s]?%s)+[%s][%s]?'%(''.join(C),''.join(dot) or '\ufffe',re.escape(h),''.join(C),''.join(dot) or '\ufffe')); more={m for w in W for m in pat.findall(w) if len(m)>=2*len(h)+3}
    T=[c+e for c in C+[c+d for c in C for d in dot] for e in end+two]+[a+h+b+e for a in C for b in C for e in end]+[m+e for m in more for e in end]+[r+m+e for r in ra for m in C for e in end+two]+[a+h+b+q for a in C for b in C for q in two if R0.random()<.15]
    if len(T)>90000: T=R0.sample(T,90000)
    return sorted({t for t in T if all(ord(c) in s.cm for c in t) and not any('25CC' in g for g in s.S.v(t))})
R0=random.Random(6)
if __name__=='__main__':
    A=json.load(open(sys.argv[1])); from multiprocessing import Pool; S=sys.argv[3:] or ['Deva','Beng','Guru','Gujr','Orya','Taml','Telu','Knda','Mlym']
    WJ=json.load(open('/home/claude/w/rules/words.json'))
    with Pool(int(os.environ.get("JOBS",4))) as P: Q=P.starmap(grid,[(sc,sorted({*A.get(sc,[]),*WJ.get(sc,[])})) for sc in S],1)
    json.dump(dict(zip(S,Q)),open(sys.argv[2],'w'),ensure_ascii=False); print({k:len(v) for k,v in zip(S,Q)})
