"""which scripts are in the six files, from which source font, and how much shaping they have: only what comes out is looked at"""
import sys,os; os.chdir('/home/claude/w/code'); sys.path[:0]=['/home/claude/w/code','/home/claude/w/rules']; from assemble import *; import json
from fontTools import unicodedata as UD
W_,_=table(); per=defaultdict(lambda:defaultdict(list))
for c,s in W_.items():
    v=volume(c,s)
    if v in(1,2,6) and s[0] in GIDS: per[s[0],v][UD.script(chr(c))].append(c)
json.dump({f'{k[0]}|{k[1]}':{a:b for a,b in d.items()} for k,d in per.items()},open('/home/claude/w/rules/inv.json','w'))
for (s,v),d in per.items(): print(s,v,sum(map(len,d.values())),{k:len(x) for k,x in d.items()})
