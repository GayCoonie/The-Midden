"""build_extra.py - the characters outside the Noto collection: newest scripts and symbols, from other OFL fonts, GlyphWiki, Unifont pixels and hand composition."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import json,sys,struct,subprocess,random,time
import numpy as np
from fontTools import subset
from fontTools.ttLib import TTFont
from outl import *; from skb import *; from ucd import *; from store import bbox,unpack
O='/home/claude/w/out/'; X='/home/claude/w/src/extra/'
L=json.load(open(O+'left.json')); LS=set(L); src={}
def rref(recs,n=90):
    smp=random.Random(5).sample(recs,min(n,len(recs))); write_skb('/tmp/e0.skb',[packpoly(i,p,a,0,4) for i,(_,p,a) in enumerate(smp)]); subprocess.run(['./skel','/tmp/e0.skb','/tmp/e1.skb','BLOB=9999'],check=True); W=[]
    for d in read_skb('/tmp/e1.skb').values():
        for q in unpack(d)[1]:
            if q.kind==0: W+=[w for _,_,w in q.p]
    return float(np.median(W))*45 if W else 45
def go(name,recs,sym,rr=None):
    rr=rr or rref(recs); write_skb(O+f'raw_{name}.skb',[packpoly(i,p,a,rr,2 if sym else 0) for i,p,a in recs]); subprocess.run(['./skel',O+f'raw_{name}.skb',O+f'sk_{name}.skb'],check=True); print(name,len(recs),'rref',round(rr,1),flush=True)
# ---- fonts whose shaping rules we keep
def shaped(name,path,cs,remap=None):
    f=TTFont(path)
    if remap:
        for t in f['cmap'].tables:
            t.cmap={}
        from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
        t=CmapSubtable.newSubtable(12); t.platformID,t.platEncID,t.language,t.format,t.reserved,t.length,t.nGroups=3,10,0,12,0,0,0; t.cmap=remap; f['cmap'].tables=[t]
        for k in ('GSUB','GPOS','GDEF'):
            if k in f: del f[k]
        cs=set(remap)
    o=subset.Options(); o.layout_features=['*']; o.glyph_names=True; o.notdef_outline=True; o.hinting=False; o.ignore_missing_unicodes=True; o.drop_tables+=['vhea','vmtx','BASE','meta','STAT','DSIG','Silf','Feat','Glat','Gloc','Sill']; s=subset.Subsetter(o); s.populate(unicodes=sorted(cs)); s.subset(f)
    f.save(O+f'sub/{name}.ttf'); f=TTFont(O+f'sub/{name}.ttf'); gs=f.getGlyphSet(); k=1000/f['head'].unitsPerEm; recs=[]
    for i,g in enumerate(f.getGlyphOrder()):
        p=polys(gs,g,k)
        if p: recs.append((i,p,gs[g].width*k))
    go(name,recs,0); cm=f.getBestCmap()
    for c in cm:
        if c in LS and c not in src: src[c]=name
shaped('xKirat',X+'font-kanchenjunga/references/Kanchenjunga-Regular.ttf',{c for c in L if block(c)=='Kirat Rai'})
shaped('xGurung',X+'built/NotoSansGurungKhema-Regular.ttf',{c for c in L if block(c)=='Gurung Khema'})
shaped('xOlOnal',X+'built/NotoSerifOlOnal-Regular.ttf',{c for c in L if block(c)=='Ol Onal'})
B25='A B D E F G H I J K L M N X Z O P R Q S C T U W Y'.split(); shaped('xBeria',X+'font-zaghawa-beria/references/ZaghawaBeria-Regular.ttf',None,{**{0x16EA0+i:c for i,c in enumerate(B25)},**{0x16EBB+i:c.lower() for i,c in enumerate(B25)}})
# ---- Scheherazade letters
def bycp(name,path,mp,sym,k=None,tf=None,rr=None):
    f=TTFont(path); gs=f.getGlyphSet(); k=k or 1000/f['head'].unitsPerEm; recs=[]
    for c,g in mp.items():
        p=polys(gs,g,k)
        if not p: print('blank',name,'%X'%c); continue
        a=gs[g].width*k
        if tf: p,a=tf(c,p,a)
        recs.append((c,p,a)); src[c]=name
    go(name,recs,sym,rr)
P=X+'font-scheherazade/references/ScheherazadeNew-Regular.ttf'; cm=TTFont(P).getBestCmap(); bycp('xScheh',P,{c:cm[c] for c in (0x88F,0x897,0x10EC2,0x10EC3,0x10EC4,0x10EC5,0x10EC6,0x10EC7,0x10EFA,0x10EFB,0x10EFC)},0)
# ---- music: Bravura (OFL)
import json as J
N=J.load(open(X+'bravura/glyphnames.json')); BR=X+'bravura/Bravura.otf'; bcm=TTFont(BR).getBestCmap()
MU={0x1D250:'flag256thUp',0x1D251:'flag512thUp',0x1D252:'flag1024thUp',0x1D253:'rest256th',0x1D254:'rest512th',0x1D255:'rest1024th',0x1D25B:'tremolo4',0x1D25C:'tremolo5',0x1D25D:'tremoloFingered4',0x1D25E:'tremoloFingered5',0x1D25F:'stemBuzzRoll',0x1D260:'accidentalTripleFlat',0x1D262:'barlineHeavyHeavy',0x1D263:'systemDivider',0x1D264:'dynamicNiente',0x1D267:'noteheadDiamondWhole',0x1D268:'noteheadDiamondHalf',0x1D269:'noteheadDiamondBlack',0x1D26A:'noteheadDiamondHalfFilled',0x1D26B:'fermataShortAbove',0x1D26C:'fermataVeryShortAbove',0x1D26D:'fermataLongAbove',0x1D26E:'fermataVeryLongAbove',0x1D26F:'fermataLongHenzeAbove',0x1D270:'fermataShortHenzeAbove',0x1D271:'curlewSign',0x1D272:'breathMarkSalzedo',0x1D273:'keyboardPedalHeel1',0x1D274:'keyboardPedalToe1',0x1D275:'gClef8vbParens',0x1D276:'gClef8vbOld',0x1D277:'gClef8vbCClef',0x1D278:'cClef8vb',0x1D279:'gClef15ma',0x1D27A:'gClef15mb',0x1D27B:'fClef15ma',0x1D27C:'fClef15mb',0x1D27E:'6stringTabClef',0x1D27F:'arpeggiatoUp',0x1D1FF:'restLonga',0x1D127:'articStressBelow',0x1D128:'articUnstressBelow'}
def mtf(c,p,a):
    x0=min(x for q in p for x,_,_ in q); x1=max(x for q in p for x,_,_ in q); y0=min(y for q in p for _,y,_ in q); y1=max(y for q in p for _,y,_ in q); n=MU[c]
    dy=980 if 'flag' in n else 250 if n.startswith('gClef') else 500 if n[0:4] in('cCle','rest','6str') else 750 if n.startswith('fClef') else 614-(y0+y1)/2 if n.startswith(('trem','stem')) else 649-y0 if n.startswith('ferm') else 700-y0 if n[:5] in('curle','breat','keybo') else 135 if n.startswith('note') else -150-y1 if n.startswith('artic') else -(y0) if n.startswith(('arpeg','barl')) else 0
    comb=CAT[c] in('Mn','Mc','Me'); dx=(14-x0 if 'flag' in n else -190-(x0+x1)/2) if comb else 50-x0
    if n.startswith('artic'): dx=-190-(x0+x1)/2
    return [[(x+dx,y+dy,w) for x,y,w in q] for q in p],(0 if comb else x1-x0+100)
bycp('xMusic',BR,{c:bcm[int(N[n]['codepoint'][2:],16)] for c,n in MU.items() if int(N[n]['codepoint'][2:],16) in bcm},1,None,mtf)
def cq(c,p,a): return p,a
f=TTFont(BR); gs=f.getGlyphSet(); q=lambda n,dx,dy:[[(x+dx,y+dy,w) for x,y,w in r] for r in polys(gs,bcm[int(N[n]['codepoint'][2:],16)],1.0)]
xm=read_skb(O+'raw_xMusic.skb'); p=q('cClef',50,500)+q('clef15',180,-250); recs=[(k,None,None) for k in xm]
write_skb('/tmp/q0.skb',[packpoly(0x1D27D,p,774,27.9,2)]); subprocess.run(['./skel','/tmp/q0.skb','/tmp/q1.skb'],check=True); m=read_skb(O+'sk_xMusic.skb'); m[0x1D27D]=read_skb('/tmp/q1.skb')[0x1D27D]; write_skb(O+'sk_xMusic.skb',list(m.values())); src[0x1D27D]='xMusic'
print('music missing',[n for c,n in MU.items() if int(N[n]['codepoint'][2:],16) not in bcm])
# ---- Fairfax HD (OFL) for Latin/Cyrillic odds, symbols, legacy computing
import proc
FX=X+'open-relay/FairfaxHD/FairfaxHD.ttf'; fcm=TTFont(FX).getBestCmap()
LET={'Latin Extended-D','Latin Extended-E','Latin Extended-F','Latin Extended-G','Cyrillic Extended-C','Cyrillic Extended-D','Combining Diacritical Marks Extended','Armenian','Hebrew','Superscripts and Subscripts','Currency Symbols'}
LEG={'Symbols for Legacy Computing Supplement','Symbols for Legacy Computing'}
f_let={c:fcm[c] for c in L if c in fcm and block(c) in LET}; bycp('xfLet',FX,f_let,0,1.0)
def isproc(c):
    if c in proc.SELECT: return True
    try: return bool(proc.build(c,'W'))
    except Exception: return False
f_leg={c:fcm[c] for c in L if c in fcm and block(c) in LEG and not isproc(c)}
def cell(c,p,a): return [[(x,(y+300)*1250/1200-300,w) for x,y,w in q] for q in p],a
bycp('xfLeg',FX,f_leg,1,1.0,cell,42)
NOTF={'Symbols and Pictographs Extended-A','Chess Symbols'}
f_sym={c:fcm[c] for c in L if c in fcm and c not in f_let and c not in f_leg and block(c) not in LEG|{'Box Drawing','Block Elements','Braille Patterns'} and block(c) not in NOTF and c not in src}; bycp('xfSym',FX,f_sym,1,1.0)
f_ch={c:fcm[c] for c in L if c in fcm and block(c)=='Chess Symbols'}; bycp('xfChess',FX,f_ch,1,1.0)
# ---- drawn or composed here
import compx
recs=[]
for c,(a,ss) in compx.C.items(): recs.append(pack(c,ss,a)); src[c]='xcomp'
write_skb(O+'sk_xcomp.skb',recs); print('xcomp',len(recs))
# ---- GlyphWiki
import kage
D=kage.Dic(); recs=[]; GWB={'Sidetic','Arabic Extended-C','Egyptian Hieroglyph Format Controls','Tulu-Tigalari','Symbols and Pictographs Extended-A','Transport and Map Symbols','Halfwidth and Fullwidth Forms','Arabic Extended-B'}
def tr(ss,k,dx,dy): return [S([(x*k+dx,y*k+dy,w*(k if q.kind in(1,3,4) else 1)) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in ss]
for c in L:
    if c in src or block(c) not in GWB or 'u%04x'%c not in D.d or c==0x10945: continue      # U+10945 came from Unifont's pixels while the reader still missed one of its strokes; both drawings are good, so the first stays
    ss=kage.to_strokes(D.get('u%04x'%c))
    if not ss: continue
    b=block(c); bb=bbox(ss); comb=CAT[c] in('Mn','Me')
    if b=='Sidetic': ss=tr(ss,.93,60-bb[0]*.93,30); a=(bb[2]-bb[0])*.93+120
    elif b=='Arabic Extended-C' and not comb: k=.9 if 0x10ED9<=c<=0x10EEE else .95; ss=tr(ss,k,40-bb[0]*k,60); a=(bb[2]-bb[0])*k+80
    elif b.startswith('Egyptian Hieroglyph Format'): ss=tr(ss,.86,-870,60); a=0
    elif comb: ss=tr(ss,.95,-240-(bb[0]+bb[2])/2*.95,60); a=0
    elif b in('Symbols and Pictographs Extended-A','Transport and Map Symbols'): k=min(1.12,1100/(bb[2]-bb[0]),975/(bb[3]-bb[1])); ss=tr(ss,k,635-(bb[0]+bb[2])/2*k,341-(bb[1]+bb[3])/2*k); a=1270
    else: ss=tr(ss,.95,50-bb[0]*.95,40); a=(bb[2]-bb[0])*.95+100
    recs.append(pack(c,ss,a)); src[c]='xgw'
write_skb(O+'sk_xgw.skb',recs); print('xgw',len(recs))
# ---- Unifont pixels turned into pen paths
import px2path
recs=[]; miss=[]
SK={'Seal','Egyptian Hieroglyphs Extended-A','Jurchen'}
for c in L:
    if c in src or block(c) in SK or isproc(c) or 0x1D1F7<=c<=0x1D1FE: continue
    g=px2path.glyph(c)
    if g is None or not g[1]: miss.append(c); continue
    a,ss=g; bb=bbox(ss)
    if CAT[c] in('Mn','Me'): ss=tr(ss,1,-270-(bb[0]+bb[2])/2,0); a=0
    else: ss=tr(ss,1,62-bb[0],0); a=bb[2]-bb[0]+124
    recs.append(pack(c,ss,a)); src[c]='xpx'
write_skb(O+'sk_xpx.skb',recs); print('xpx',len(recs)); from collections import Counter
print(Counter(block(c) for c in src if src[c]=='xpx')); print('missing',['%X %s'%(c,NAME[c]) for c in miss])
for c in range(0x1D1F7,0x1D1FF): src[c]='core'
left2=[c for c in L if c not in src and not isproc(c)]; print('still',len(left2),Counter(block(c) for c in left2)); json.dump({str(k):v for k,v in src.items()},open(O+'src_extra.json','w'))
