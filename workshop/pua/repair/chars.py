"""chars.py - which stored sign a character really gets in the finished fonts: the rules may choose another one than the plain table does. -> also.json {store: {code point: number}} where the two differ"""
import sys,os,json,pickle,glob
sys.path[:0]=['/home/claude/w/code','/home/claude/w/rules']; os.chdir('/home/claude/w/code')
import book
from fontTools.ttLib import TTFont
W=pickle.load(open('/home/claude/w/out/where.pkl','rb')); out={}
for p in sorted(glob.glob('/home/claude/w/rules/sol/*.json')):
    if '_' not in os.path.basename(p): continue
    name,sc=os.path.basename(p)[:-5].rsplit('_',1); q=f'/home/claude/w/out/sub/{name}.ttf'
    if not os.path.exists(q): continue
    t=TTFont(q,lazy=True); cm=t.getBestCmap(); ids=t.getReverseGlyphMap()
    for c,g in book.load(p)['CM'].items():
        if c in cm and g in ids and ids[g]!=ids[cm[c]]: out.setdefault(name,{})[f'{c:X}']=(ids[g],ids[cm[c]],W.get(c,('-',-1))[0])
json.dump(out,open('/home/claude/w/pua/repair/also.json','w'))
for n,d in out.items(): print(n,len(d),dict(list(d.items())[:12]))
