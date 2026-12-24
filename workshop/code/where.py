"""where.py - for every graphic character: which store holds its pen paths, and under which key"""
import json,os,pickle,struct,re
from collections import Counter,defaultdict
from store import *; from ucd import *; import proc
O='/home/claude/w/out/'
CP=['xgeo','xkhi','han','sini','kana','hangul','jamo','sealx','xegy','xjur','xcomp','xMusic','xScheh','xfLeg','xfSym','xfChess','xgw','xpx']
GID=['liv','his','NotoSerifTibetan','NotoSerifAhom','NotoSerifDogra','NotoSerifDivesAkuru','NotoSerifYezidi','NotoSerifToto','NotoSerifOldUyghur','NotoSerifMakasar','NotoSerifNPHmong','NotoSerifTodhri','NotoSerifOttomanSiyaq','NotoSansTamilSupplement','NotoSansDuployan','NotoSerifKhojki','NotoSansTifinagh','NotoSansSinhala','NotoSansSyriacWestern','NotoNaskhArabic','NotoSansSignWriting','NotoMusic','NotoZnamennyMusicalNotation','NotoSansSymbols2','NotoSansSymbols','NotoEmoji','NotoSansMono','xKirat','xGurung','xOlOnal','xBeria']
def ns(d): return struct.unpack_from('<H',d,18)[0]
def isproc(c):
    if c in proc.SELECT or block(c) in('Box Drawing','Block Elements','Braille Patterns','Archaic Cuneiform Numerals'): return True
    return bool(re.match(r'(SEPARATED )?BLOCK (QUADRANT|SEXTANT|OCTANT)-',NAME[c]))
def table():
    core=pickle.load(open(O+'lgc_W.pkl','rb'))['UNI']; plan=json.load(open(O+'plan.json')); inplan={c:n for n in plan for c in plan[n]}; W={}; bad=[]; there=[n for n in CP if os.path.exists(O+f'sk_{n}.skb')]; xgeo=skb('xgeo') if 'xgeo' in there else {}      # in a fresh workspace geo.py and seal_fix.py have not made theirs yet, and the scripts before them already ask
    SH=cmap('Shorthand') if os.path.exists(O+'sub/Shorthand.ttf') else {}      # duployan/run.sh makes these paths, after the main files
    for c in GRAPHIC:
        if 0x1BC00<=c<0x1BCB0: W[c]=('Shorthand',SH.get(c,c)); continue
        if c in(0x115f,0x1160,0x3164,0xffa0): bad.append(c); continue      # Korean fillers stand for a letter that is not there: assemble.py gives them a width and no ink
        if isproc(c): W[c]=('proc',c); continue
        if c in core: W[c]=('core',core[c]); continue
        if c in(0x2620,): W[c]=('xcomp',c); continue
        if c in xgeo: W[c]=('xgeo',c); continue      # drawn by hand or painted whole: comes before every traced store
        n=inplan.get(c)
        if n and n!='lgcx' and c in cmap(n) and cmap(n)[c] in skb(n) and ns(skb(n)[cmap(n)[c]]): W[c]=(n,cmap(n)[c]); continue
        for n in there:
            if c in skb(n) and ns(skb(n)[c]): W[c]=(n,c); break
        else:
            for n in GID:
                if c in cmap(n) and cmap(n)[c] in skb(n) and ns(skb(n)[cmap(n)[c]]): W[c]=(n,cmap(n)[c]); break
            else: bad.append(c)
    return W,bad
if __name__=='__main__':
    W,bad=table(); print(len(GRAPHIC),'found',len(W),Counter(v[0] for v in W.values()).most_common()); print('without ink',len(bad),['%X %s %s'%(c,CAT[c],NAME[c][:30]) for c in bad][:60]); pickle.dump(W,open(O+'where.pkl','wb'))
