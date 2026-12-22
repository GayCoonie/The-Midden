from derive import *
from wode_latin import W,M as WM; from ring_latin import R,M as RM
from ucd import in_block
FW=Face(W,WM,'W'); FR=Face(R,RM,'R')
import corefix; corefix.apply(FW); corefix.apply(FR)
B=['Basic Latin','Latin-1 Supplement','Latin Extended-A','Latin Extended-B','IPA Extensions','Spacing Modifier Letters','Combining Diacritical Marks','Greek and Coptic','Cyrillic','Cyrillic Supplement','Phonetic Extensions','Phonetic Extensions Supplement','Combining Diacritical Marks Supplement','Combining Diacritical Marks Extended','Latin Extended Additional','Greek Extended','General Punctuation','Superscripts and Subscripts','Currency Symbols','Letterlike Symbols','Number Forms','Enclosed Alphanumerics','Latin Extended-C','Latin Extended-D','Latin Extended-E','Latin Extended-F','Latin Extended-G','Cyrillic Extended-A','Cyrillic Extended-B','Cyrillic Extended-C','Cyrillic Extended-D','Alphabetic Presentation Forms','Halfwidth and Fullwidth Forms','Mathematical Alphanumeric Symbols','Enclosed Alphanumeric Supplement','Dingbats','Supplemental Punctuation','Mathematical Operators','Arrows']
if __name__=='__main__':
    tw=tr=0
    for b in B:
        cs=in_block(b); w=[c for c in cs if FW.glyph(c)]; r=[c for c in cs if FR.glyph(c)]; tw+=len(w); tr+=len(r); print(f"{b[:22]} {len(cs)} W{len(w)} R{len(r)}",end=' | ')
    print('\ntotal',tw,tr)
    import subprocess
    pr=dict(l.strip().split('=',1) for l in open('params.sh') if '=' in l and l[0]!='#')
    txt=["Ăąćđéğħîłńőřşţůźżǆǅ ĳŉß","Ḝṩẵệợửỹ Ấḗṏ ǻǿ ɐɥɯɹʇʌʍʎ","ᴀʙᴄᴅᴇꜰɢʜɪᴊ ᵃᵇᶜₐₑ ⁿ₂³ ½⅞⅔","①⑫Ⓐⓐ❶🅐🄰🅰🇼🇦 ⑴⒜Ⅷⅻ","ΆἍὮΐῆᾷ ёйїќў Ӂӑӵ","𝐀𝐚𝐴𝑎𝑨𝔄𝔞𝕬 ＡａＷ�℀℅™"]
    for F,st in((FW,'W'),(FR,'R')):
        G=[c for c in dict.fromkeys(''.join(txt)) if F.glyph(ord(c))]
        o=run(st,[pack(ord(c),F.glyph(ord(c)).s,F.glyph(ord(c)).adv,F.glyph(ord(c)).hs,fine=1) for c in G],pr['LAT'+st].strip('"'))
        sheet([[o.get(ord(c)) for c in l] for l in txt],f'/home/claude/w/wip/derive_{st}_01.png',size=80,w=1500,lead=1.5)
