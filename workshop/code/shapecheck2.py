"""shapecheck2.py [W|R] - the same comparison against the separate Noto fonts, one script at a time: how many glyphs come out, for which letters, and where they land."""
import sys,glob,os,re,random,json
from collections import Counter,defaultdict
sys.path.insert(0,'/home/claude/w/code')
from shapecheck import shaper,words,FAM,BLANK,DOT
from ucd import *
from fontTools.ttLib import TTFont
def main(st,WD):
    rnd=random.Random(5); fin={v:shaper(f'/home/claude/w/fonts/{FAM[st]}{v}-Regular.ttf') for v in ('','Old')}; tot=Counter(); rep=[]
    SK={'NotoSans','NotoSansMath','NotoSansMono','NotoSansSymbols','NotoSansSymbols2','NotoSansTest','NotoSansSignWriting','NotoSansDuployan','NotoSansCuneiform','NotoSansNushu','NotoSansYi','NotoSansVai','NotoSansMayanNumerals'}
    for d in sorted(glob.glob('/home/claude/w/src/noto/fonts/NotoSans*')):
        s=os.path.basename(d); p=f'{d}/unhinted/ttf/{s}-Regular.ttf'
        if s in SK or not os.path.exists(p) or re.search('UI$|Looped|Unjoined|Western|Eastern|Supplement',s): continue
        sh,cm,_=shaper(p); bl=defaultdict(list)
        for c in cm:
            if c in CAT and CAT[c][0] in 'LMN' and c>0x36f: bl[block(c)].append(c)
        if not bl: continue
        b=max(bl,key=lambda k:len(bl[k])); cs=bl[b]; v=next((v for v in fin if sum(c in fin[v][1] for c in cs)>.7*len(cs)),None)
        if v is None: rep.append((s,b,'not in one volume',{},[])); continue
        fs,fc,_=fin[v]; ok={c for c in cs if c in fc}|{0x200c,0x200d}; L=[('word',w) for w in WD if all(ord(c) in ok for c in w)]+[('random',''.join(chr(rnd.choice(sorted(ok-{0x200c,0x200d}))) for _ in range(rnd.randint(2,6)))) for _ in range(min(1500,len(cs)*20))]
        n=Counter(); bad=[]
        for kind,t in L:
            A=[x[1:] for x in sh(t) if x[0] not in BLANK or x[2]]; Z=[x[1:] for x in fs(t) if x[0] not in BLANK or x[2]]
            if b in('Arabic',) : pass
            n[kind]+=1; same=[x[0] for x in A]==[x[0] for x in Z]; n[kind+'_same']+=same; near=same and all(abs(q-r)<=3 for x,y in zip(A,Z) for q,r in zip(x[1:],y[1:])); n[kind+'_placed']+=near
            if not near and len(bad)<3: bad.append((kind,t,A,Z))
        rep.append((s,b,v or 'main',dict(n),bad)); tot.update(n)
    return rep,tot
if __name__=='__main__':
    WD=sorted(words())
    for st in [a for a in sys.argv[1:] if a in "WR"] or "W":
        rep,tot=main(st,WD); print(FAM[st],dict(tot))
        for s,b,v,n,bad in rep:
            f=lambda k:'%s/%s/%s'%(n.get(k+'_placed',0),n.get(k+'_same',0),n.get(k,0)); print('%-32s %-24s %-5s words %-18s random %s'%(s,b,v,f('word'),f('random')))
            for k,t,a,z in bad[:2 if '-v' in sys.argv else 0]: print('     ',k,t,' '.join('%04X'%ord(c) for c in t),'\n         noto',a,'\n         ours',z)
