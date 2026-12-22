if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import json,sys
from collections import Counter,defaultdict
from ucd import *
import kage,proc
L=json.load(open('/home/claude/w/out/left.json')); D=kage.Dic()
U=json.load(open('/home/claude/w/data/unifont.json'))
SK={'Seal','Egyptian Hieroglyphs Extended-A','Jurchen','Archaic Cuneiform Numerals','Braille Patterns','Box Drawing','Block Elements','Variation Selectors Supplement','Variation Selectors'}
T=defaultdict(Counter)
for c in L:
    b=block(c)
    if b in SK: continue
    k='u%04x'%c
    p=False
    try: p=bool(proc.build(c,'W'))
    except Exception as e: p=False
    T[b]['n']+=1; T[b]['proc' if p else ('gw' if k in D.d else ('uni' if ('%X'%c in U or str(c) in U or c in U) else 'none'))]+=1
for b,v in T.items(): print(b,dict(v))
