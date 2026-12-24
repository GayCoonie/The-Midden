import sys; sys.path[:0]=['/home/claude/w/pua/trace',__import__('os').environ.get('WS','/home/claude/w')+'/code']
import re,os; os.chdir(__import__('os').environ.get('WS','/home/claude/w')+'/code')
from cstore import *; from ucd import NAME; import fam
N={v:k for k,v in NAME.items()}
def subs(st):
    """feature -> {glyph: glyph} for the Arabic forms of our own font"""
    f=fam.T[st,'']; g=f['GSUB'].table; out={}
    for sr in g.ScriptList.ScriptRecord:
        if sr.ScriptTag!='arab': continue
        for i in sr.Script.DefaultLangSys.FeatureIndex:
            fr=g.FeatureList.FeatureRecord[i]
            if fr.FeatureTag not in('isol','init','medi','fina'): continue
            for l in fr.Feature.LookupListIndex:
                for t in g.LookupList.Lookup[l].SubTable:
                    t=getattr(t,'ExtSubTable',t)
                    if hasattr(t,'mapping'): out.setdefault(fr.FeatureTag,{}).update(t.mapping)
    return out
FORM={'Isolated':'isol','Final':'fina','Initial':'init','Medial':'medi'}
def table(st):
    S=subs(st); R={}; bad=[]
    for c in BY:
        if ROW[c]['block']!='Arabic Presentation Forms Appendix': continue
        n=ROW[c]['name']; r=ROW[c]['note']; m=re.match(r'(.*?) (Isolated|Final|Initial|Medial) ?(?:Form)?$',n) or re.match(r'(.*?) (Isolated|Final|Initial|Medial) Form',n+' '+r)
        if not m: bad.append(('%04X'%c,n,r)); continue
        u=N.get(m[1].upper())
        if u is None or u not in fam.CM[st]: bad.append(('%04X'%c,n,r)); continue
        v,g=fam.CM[st][u]; f=FORM[m[2]]
        if f=='isol': R[c]=(u,f); continue
        t=S.get(f,{}).get(g)
        if t is None: bad.append(('%04X'%c,n,'no form',g)); continue
        R[c]=(u,f)
    return R,bad
if __name__=='__main__':
    for st in 'WR':
        R,b=table(st); print(st,len(R),len(b))
    for x in b: print(x)
