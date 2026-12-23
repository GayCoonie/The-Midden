import sys,os,json,re,collections,struct
sys.path.insert(0,'/home/claude/w/code'); os.chdir('/home/claude/w/code')
import numpy as np
from fontTools.ttLib import TTFont
from where import table; from store import cmap,skb,unpack; from ucd import *
W,_=table(); PK=json.load(open('/home/claude/w/out/whole_pick.json'))
F='/home/claude/w/fonts/'
SUB={}
def sub(s):
    if s not in SUB: f=TTFont(f'/home/claude/w/out/sub/{s}.ttf'); SUB[s]=(f,f.getGlyphOrder(),1000/f['head'].unitsPerEm)
    return SUB[s]
for fam in ('Wodewose','Ringmend'):
    for v in ('-Color','-ColorFlat','-Variable','HanA-Regular','HanC-Regular'):
        f=TTFont(F+fam+v+'.ttf'); cm=f.getBestCmap(); hm=f['hmtx'].metrics; gl=f['glyf']; same=tot=zero=0; pw=0; P=[];base=[]
        for c,n in cm.items():
            if c not in W: continue
            s,k=W[c]
            if not os.path.exists(f'/home/claude/w/out/sub/{s}.ttf'): continue
            fo,od,u=sub(s); a=fo['hmtx'].metrics[od[k]][0]*u; tot+=1; same+=abs(a-hm[n][0])<=1
            if k in PK.get(s,()) :
                pw+=1; g=gl[n]
                if g.numberOfContours>0 and len(P)<400:
                    X=np.array([(x,y) for (x,y),o in zip(g.coordinates,g.flags) if o&1],float); S=[]
                    q=fo['glyf'][od[k]]
                    if q.numberOfContours>0:
                        S=np.array([(x*u,y*u) for (x,y),o in zip(q.coordinates,q.flags) if o&1],float)
                        d=np.sqrt(((S[:,None]-X[None])**2).sum(-1)).min(1); P.append((d<=1).mean()); d2=np.sqrt(((S[:,None]+[7,5]-X[None])**2).sum(-1)).min(1); base.append((d2<=1).mean())
        print(fam+v,'chars from a source font',tot,'same advance width',same,'painted whole',pw,'source points found within 1 unit: %.3f (shifted control %.3f)'%(np.mean(P) if P else 0,np.mean(base) if base else 0), 'names',[str(x)[:0] or x.nameID for x in f['name'].names if re.search('Noto|OFL|Open Font',str(x))][:8], 'glyph names',[g for g in f.getGlyphOrder() if re.match(r'n\d+\.',g)][:2])
        for t in ('GSUB','GPOS'): 
            tb=f[t].table; print('   ',t,[r.ScriptTag for r in tb.ScriptList.ScriptRecord],len(tb.LookupList.Lookup),sorted({r.FeatureTag for r in tb.FeatureList.FeatureRecord}))
        print('    tables',[t for t in f.keys()], 'uvs',sum(len(l) for t in f['cmap'].tables if t.format==14 for l in t.uvsDict.values()))
