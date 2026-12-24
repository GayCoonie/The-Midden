"""fam.py - the finished characters of Wodewose and Ringmend themselves (our own fonts), as outlines"""
import os; from fontTools.ttLib import TTFont
FD='/home/claude/the-midden/fonts/'; WS=os.environ.get('WS'); NAMES={'W':os.environ.get('FAM','Wodewose'),'R':'Ringmend'}; T={}; CM={}      # WS: a workspace with a newer main and Old file of one family
for st,n in NAMES.items():
    CM[st]={}
    for v in ('','Old','Signs','HanA','HanB','HanC','Duployan'):
        p=f'{WS}/fonts/{n}{v}-Regular.ttf' if WS and st=='W' and v in('','Old') else f"{FD}{'Wodewose' if st=='W' else n}{v}-Regular.ttf"; f=TTFont(p,lazy=True); T[st,v]=f
        for c,g in f.getBestCmap().items(): CM[st].setdefault(c,(v,g))
if __name__=='__main__':
    import sys; sys.path.insert(0,'/home/claude/w/pua/trace'); from cstore import *; import re,collections,unicodedata
    for st in 'WR': print(st,len(CM[st]))
    mv=[c for c in BY if 'moved out' in ROW[c]['name']]; miss=[]; print('moved',len(mv))
    for c in mv:
        m=re.search(r'U\+([0-9A-F]{4,6})',ROW[c]['note']); t=int(m[1],16) if m else None
        if t not in CM['W'] or t not in CM['R']: miss.append(('%04X'%c,ROW[c]['note'][:60]))
    print('not in the fonts',len(miss),miss)
