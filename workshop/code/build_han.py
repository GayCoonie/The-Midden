"""build_han.py - centre lines for everything GlyphWiki holds as strokes, plus our own Hangul."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import time,sys
from ucd import *; from kage import *; from skb import *; import hangul
t0=time.time()
HAN=[c for c in GRAPHIC if (0x3400<=c<=0x4dbf) or (0x4e00<=c<=0x9fff) or (0x20000<=c<=0x323af) or (0x323b0<=c<=0x3347f) or (0xf900<=c<=0xfaff and 'CJK' in NAME[c]) or (0x2f800<=c<=0x2fa1f)]
SINI=in_block('Tangut')+in_block('Tangut Components')+in_block('Tangut Supplement')+in_block('Tangut Components Supplement')+in_block('Khitan Small Script')+in_block('Jurchen Radicals')
KANA=[]
for b in ('Kangxi Radicals','CJK Radicals Supplement','CJK Strokes','Ideographic Description Characters','CJK Symbols and Punctuation','Hiragana','Katakana','Katakana Phonetic Extensions','Kana Supplement','Kana Extended-A','Kana Extended-B','Small Kana Extension','Bopomofo','Bopomofo Extended','Kanbun','Enclosed CJK Letters and Months','CJK Compatibility','Enclosed Ideographic Supplement','CJK Compatibility Forms','Vertical Forms','Small Form Variants','Halfwidth and Fullwidth Forms','Ideographic Symbols and Punctuation','Tai Xuan Jing Symbols','Yijing Hexagram Symbols','Counting Rod Numerals'):
    KANA+=in_block(b)
JO=len(sys.argv)>1 and sys.argv[1]=='jamo'
NAMED={0x5C6E:'u5c6e-g',0x2010C:'u2010c-g'}      # two characters whose plain GlyphWiki page shows another form than Unicode's chart (found by hancheck.py)
D=Dic() if not JO else None; print('dic',time.time()-t0,flush=True)
miss=[]
def dump(cs,path):
    recs=[]
    for c in cs:
        raw=D.get(NAMED.get(c,'u%04x'%c))
        ss=to_strokes(raw) if raw else []
        if not ss: miss.append(c); continue
        recs.append(pack(c,ss,1000))
    write_skb(path,recs); print(path,len(recs),round(time.time()-t0,1),flush=True)
O='/home/claude/w/out/'
if not JO: dump(HAN,O+'sk_han.skb'); dump(SINI,O+'sk_sini.skb'); dump(KANA,O+'sk_kana.skb')
if len(sys.argv)>1 and sys.argv[1]=='gw': print('missing',len(miss),'unresolved parts',len(D.miss)); sys.exit()
recs=[pack(c,hangul.syllable(*hangul.decompose(c)),1000) for c in range(0xac00,0xd7a4)]
write_skb(O+'sk_hangul.skb',recs)
rj=[]; zero=[]
for b in ('Hangul Jamo','Hangul Jamo Extended-A','Hangul Jamo Extended-B','Hangul Compatibility Jamo'):
    for c in in_block(b):
        s=hangul.jamo(c,NAME[c]); rj.append(pack(c,s,1000))
        if b!='Hangul Compatibility Jamo': zero.append(pack(0x1000000+c,hangul.jamo(c,NAME[c],True),1000 if 'CHOSEONG' in NAME[c] else 0,seed=c*7+1))
write_skb(O+'sk_jamo.skb',rj+zero); print('hangul',len(recs),len(rj),len(zero),round(time.time()-t0,1))
if JO: sys.exit()
print('missing',len(miss),[hex(c) for c in miss[:60]]); print('unresolved parts',len(D.miss))
json.dump(miss,open(O+'han_missing.json','w'))
