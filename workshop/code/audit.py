"""audit.py - does every graphic character of Unicode 18 have ink, in every family, and is any drawing standing in for many characters?"""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys,json,hashlib,struct,pickle
from collections import defaultdict,Counter
from fontTools.ttLib import TTFont
from ucd import *; from store import *; from where import table
D='/home/claude/w/fonts/'; VN=['','Old','HanA','HanB','HanC','Signs','Duployan']; res={}
OKBLANK={c for c in GRAPHIC if CAT[c]=="Zs" and c!=0x1680}|{0x2800,0x13441,0x13442,0x115f,0x1160,0x3164,0xffa0}
print('Unicode 18 graphic characters',len(GRAPHIC),'| blank by definition',len(OKBLANK))
for fam in ('Wodewose','Wuduwasa','Ringmend'):
    seen={}; best=Counter(); dup=0; tot=0; notdef=0
    for v in VN:
        f=TTFont(D+f'{fam}{v}-Regular.ttf',lazy=True); cm=f.getBestCmap(); loca=f['loca']; gid={g:i for i,g in enumerate(f.getGlyphOrder())}; n=0; tot+=len(gid)
        for c,g in cm.items():
            if c not in GSET: continue
            n+=1
            if c in seen and c not in(0x20,): dup+=1
            i=gid[g]
            if i==0: notdef+=1
            ln=loca[i+1]-loca[i]
            if c not in seen: seen[c]=(v or 'Main',ln)
            best[c]=max(best[c],ln)      # a selector may be blank in one file as long as another draws it
        print(' ',fam,v or 'Main','graphic chars',n)
    blank=[c for c in seen if not best[c] and c not in OKBLANK]; miss=[c for c in GRAPHIC if c not in seen]; print(fam,'covered',len(seen),'missing',len(miss),['%X'%c for c in miss[:10]],'| without ink',len(blank),['%X'%c for c in blank[:10]],'| mapped to .notdef',notdef,'| glyphs in all volumes',tot,'| in two volumes',dup); res[fam]={'covered':len(seen),'missing':len(miss),'without_ink_unexpected':len(blank),'glyphs':tot}
W,_=table(); H=defaultdict(list)
core=pickle.load(open(O+'lgc_W.pkl','rb'))
for c,(s,k) in W.items():
    if s in('proc','core'): continue
    d=skb(s)[k]; H[hashlib.md5(d[18:]).digest()].append(c)
big=sorted((v for v in H.values() if len(v)>1),key=len,reverse=True); print('drawings shared by several characters',len(big),'largest groups',[(len(v),'%X %s'%(v[0],NAME[v[0]][:28]),'%X %s'%(v[1],NAME[v[1]][:28])) for v in big[:12]])
res['shared']=len(big); json.dump(res,open(O+'audit.json','w'))
def canon(a,b):
    import unicodedata as u
    return u.normalize('NFKD',chr(a))==u.normalize('NFKD',chr(b))
odd=[v for v in big if not any(canon(v[0],x) for x in v[1:])]; print('not explained by Unicode equivalence',len(odd),sum(len(v) for v in odd),Counter(block(v[0]) for v in odd).most_common(14)); print([('%X'%v[0],'%X'%v[1],NAME[v[0]][:26],NAME[v[1]][:26]) for v in odd[:400:16]])
