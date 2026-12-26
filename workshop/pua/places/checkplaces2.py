"""checkplaces2.py - checkplaces.py with syllables a person could write: consonant (+ nukta) (+ vowel sign) (+ one sign after it), or two consonants joined."""
import sys,unicodedata as U; sys.path.insert(0,'/home/claude/par/fam'); import checkplaces as K
from ucd import CAT,NAME
VOW={'A','AA','I','II','U','UU','E','EE','O','OO','AI','AU','OE','AE','AAE','EY','OI','UE','UUE','EEE','LL','AW'}
def nm(c): 
    try: return NAME.get(c) or U.name(chr(c),'')
    except Exception: return U.name(chr(c),'')
def vowel(c):
    n=nm(c); w=n.split(); return 'VOCALIC' in n or 'INDEPENDENT VOWEL' in n or ' VOWEL ' in n or w[-1:] and w[-1] in VOW and 'LETTER' in w
def texts(cs,sc):
    C=chr; L=[c for c in cs if CAT.get(c)=='Lo' and not vowel(c)]; M=[c for c in cs if CAT.get(c) in('Mn','Mc') and c!=K.V.get(sc)]; h=K.V.get(sc)
    N=[c for c in M if 'NUKTA' in nm(c)]; A=[c for c in M if 'VOWEL SIGN' in nm(c) or 'MEDIAL' in nm(c)]; S=[c for c in M if c not in N and c not in A]
    yield from (C(a)+C(m) for a in L for m in M)
    yield from (C(p)+C(a)+(C(m) if m else '')+(C(k) if k else '') for p in K.PRE.get(sc,()) for a in L for m in [0]+A for k in [0]+S)
    yield from (C(a)+C(m)+C(k) for a in L for m in A for k in S)
    yield from (C(a)+C(n)+C(m) for a in L for n in N for m in A+S)
    if h: yield from (C(a)+C(h)+C(b)+(C(m) if m else '') for m in [0]+A for a in L for b in L)
K.texts=texts
if __name__=='__main__':
    src=open('/home/claude/par/fam/checkplaces.py').read().split("if __name__=='__main__':")[1]; import textwrap; exec(textwrap.dedent(src).replace('job,J','K.job,J').replace('REF','K.REF').replace('TIB','K.TIB').replace('UD.','K.UD.').replace('CAT','K.CAT').replace('collections','K.collections').replace('TTFont','K.TTFont'))
