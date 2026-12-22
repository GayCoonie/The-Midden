"""shapecheck.py [W|R] - shapes real words (from CLDR, through babel) and random strings with a finished font and with the open font its rules came from,
and compares the glyphs that come out, one by one. A difference means that a shaping rule got lost or bent on the way."""
import sys,re,os,random,json
from collections import defaultdict,Counter
import uharfbuzz as hb
from fontTools.ttLib import TTFont
sys.path.insert(0,'/home/claude/w/code')
from ucd import *
import unicodedata as ud
FAM={'W':'Wodewose','R':'Ringmend'}; DOT={'dottedCircle':'uni25CC','dottedcircle':'uni25CC'}; BLANK={'space','uni00A0','uni0020'}
def words():
    from babel import Locale,localedata
    W=set()
    for l in localedata.locale_identifiers():
        try: L=Locale.parse(l,sep='_')
        except Exception: continue
        def eat(o):
            if isinstance(o,str): W.update(x for x in re.split(r'[\s\x00-\x7f]+',o) if x)
            elif hasattr(o,'items'):
                for v in o.values(): eat(v)
        for k in ('languages','territories','scripts','months','days','eras','quarters','day_periods','currencies','variants','measurement_systems'):
            try: eat(getattr(L,k))
            except Exception: pass
        try: eat({k:v for k,v in L._data['unit_patterns'].items()})
        except Exception: pass
    return W
def shaper(p):
    fc=hb.Face(hb.Blob.from_file_path(p)); f=hb.Font(fc); o=TTFont(p,lazy=True).getGlyphOrder(); k=1000/fc.upem
    def go(t):
        b=hb.Buffer(); b.add_str(t); b.guess_segment_properties(); hb.shape(f,b,{})
        return [(o[i.codepoint],i.cluster,round(q.x_advance*k),round(q.x_offset*k),round(q.y_offset*k)) for i,q in zip(b.glyph_infos,b.glyph_positions)]
    return go,set(TTFont(p,lazy=True).getBestCmap()),o
def main(st,WD):
    rnd=random.Random(11); rep=[]; tot=Counter()
    fin={v:shaper(f'/home/claude/w/fonts/{FAM[st]}{v}-Regular.ttf') for v in ('','Old')}
    subs=[s[:-4] for s in sorted(os.listdir('/home/claude/w/out/sub')) if s.endswith('.ttf') and s not in('lgcx.ttf','NotoEmoji.ttf','NotoMusic.ttf','NotoSansMono.ttf','NotoSansSymbols.ttf','NotoSansSymbols2.ttf','NotoZnamennyMusicalNotation.ttf')]
    src=json.load(open('/home/claude/w/out/where_part.json')) if os.path.exists('/home/claude/w/out/where_part.json') else None
    from where import table
    WH,_=table()
    for s in subs:
        sh,cm,so=shaper(f'/home/claude/w/out/sub/{s}.ttf'); mine={c for c in cm if c in WH and WH[c][0]==s}
        for v,(fs,fc,fo) in fin.items():
            m=mine&fc
            # the prefix this part got in this volume
            pre=Counter()
            inv=TTFont(f'/home/claude/w/fonts/{FAM[st]}{v}-Regular.ttf',lazy=True).getBestCmap()
            for c in m:
                g=re.match(r'(n\d+)\.',inv[c]); pre[g[1] if g else '-']+=1
            if not pre or pre.most_common(1)[0][0]=='-': continue
            p=pre.most_common(1)[0][0]+'.'
            seen=Counter(); nn={}
            new=['.notdef']+[re.sub(r'[^A-Za-z0-9._]','_',n) for n in so[1:]]
            for i,n in enumerate(new):
                seen[n]+=1; nn[so[i]]=n+('.d%d'%seen[n] if seen[n]>1 else '')
            by=defaultdict(list)
            okc=m|{0x200c,0x200d}
            for w in WD:
                if all(ord(c) in okc for c in w) and any(ord(c) in m for c in w): by[SCR.get(max(map(ord,w)),'?') if 'SCR' in globals() else block(ord(next(c for c in w if ord(c) in m)))].append(('word',w))
            bl=defaultdict(list)
            for c in m:
                if CAT[c][0] in 'LMN': bl[block(c)].append(c)
            for b,cs in bl.items():
                k=min(1500,len(cs)*20)
                for _ in range(k): by[b].append(('random',''.join(chr(rnd.choice(cs)) for _ in range(rnd.randint(2,6)))))
            for b,L in sorted(by.items()):
                n=Counter(); bad=[]
                for kind,t in L:
                    # joiners leave a blank glyph of no width behind in a font that has a space, and nothing at all in one that has none
                    A=[(DOT.get(nn[g],nn[g]),*r) for g,*r in sh(t)]; Z=[(DOT.get(re.sub(r'^n\d+\.','',g),re.sub(r'^n\d+\.','',g)),*r) for g,*r in fs(t)]; A=[x for x in A if x[0] not in BLANK or x[2]]; Z=[x for x in Z if x[0] not in BLANK or x[2]]
                    a=[x[:2] for x in A]; z=[x[:2] for x in Z]; n[kind]+=1; n[kind+'_same']+=a==z; near=len(A)==len(Z) and all(abs(q-r)<=2 for x,y in zip(A,Z) for q,r in zip(x[2:],y[2:])); n[kind+'_placed']+=a==z and near
                    if a==z and not near: a,z=A,Z
                    if a!=z and len(bad)<6: bad.append((kind,t,a,z))
                rep.append((s,v or 'main',b,dict(n),bad)); tot.update(n)
    return rep,tot
if __name__=='__main__':
    WD=sorted(words()); print('words',len(WD)); out={}
    for st in sys.argv[1:] or 'WR':
        rep,tot=main(st,WD); print(FAM[st],dict(tot)); out[st]=[r[:4] for r in rep]
        for s,v,b,n,bad in rep:
            if bad: print(' ',s,v,b,n); [print('     ',k,t,' '.join('U+%04X'%ord(c) for c in t),'\n         noto',a,'\n         ours',z) for k,t,a,z in bad[:2]]
    json.dump(out,open('/home/claude/w/out/shapecheck.json','w'),ensure_ascii=False,indent=0)
