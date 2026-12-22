if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import json,glob,sys
from collections import Counter
sys.path.insert(0,'/home/claude/w/code')
from ucd import *
from fontTools.ttLib import TTFont
L=set(json.load(open('/home/claude/w/out/left.json')))
SK={'Seal','Egyptian Hieroglyphs Extended-A','Jurchen','Archaic Cuneiform Numerals','Braille Patterns','Box Drawing','Block Elements','Variation Selectors Supplement','Variation Selectors'}
W={c for c in L if block(c) not in SK}; print('wanted',len(W)); left=set(W)
for f in glob.glob('/home/claude/w/src/extra/**/*.ttf',recursive=True):
    try: cm=set(TTFont(f,lazy=True).getBestCmap())
    except Exception as e: print(f,e); continue
    h=cm&W
    if h: print(f.split('extra/')[1],len(cm),'has',len(h),Counter(block(c) for c in h).most_common(30)); left-=h
import json as J
print('still',len(left),Counter(block(c) for c in left).most_common())
