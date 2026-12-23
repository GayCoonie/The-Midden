from bb import *; from ucd import *; from collections import Counter,defaultdict
S,t=source('liv'); o=t.getGlyphOrder(); cm=t.getBestCmap(); Z='\u200d'; zid=t.getGlyphID(cm[0x200d]); 
A=[c for c in cm if block(c).startswith('Arabic') and 'Presentation' not in block(c) and 'Mathematical' not in block(c)]; print(len(A),Counter(CAT[c] for c in A))
multi=Counter(); ex=defaultdict(list)
for c in A:
    if CAT[c]!='Lo': continue
    for nm,s in (('isol',chr(c)),('init',chr(c)+Z),('medi',Z+chr(c)+Z),('fina',Z+chr(c))):
        g=[o[i] for i in S.ids(s) if o[i]!=cm[0x200d] and i!=zid]; multi[len(g)]+=1
        if len(g)>1: ex[len(g)].append((nm,'%X'%c,g))
print(multi,{k:v[:6] for k,v in ex.items()}); print([[o[i] for i in S.ids(x)] for x in ('لا','لأ','الله','ﷲ','محمد','بِسْمِ','لِلَّهِ','۱۲۳','لآ','ٱلْحَمْدُ')])
g=t['GSUB'].table
for tag in('GSUB','GPOS'):
    tb=t[tag].table
    for r in tb.ScriptList.ScriptRecord:
        if r.ScriptTag in('arab','dev2'):
            for nm,l in [('dflt',r.Script.DefaultLangSys)]+[(x.LangSysTag,x.LangSys) for x in r.Script.LangSysRecord]:
                if l: print(tag,r.ScriptTag,nm,[(tb.FeatureList.FeatureRecord[i].FeatureTag,len(tb.FeatureList.FeatureRecord[i].Feature.LookupListIndex)) for i in l.FeatureIndex])
