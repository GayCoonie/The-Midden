"""rules2.py W|R IN OUT - writing rules of two invented scripts, for a finished main file (after private.py):
- Derani (Toaq): the line over a name runs from the opening sign of the cartouche to the closing one, over every letter and space between them
- Ophidian: two joining snakes stand together as one sign, side by side or one over the other
The rules come from Fieldhand (letters-and-rules/letters/direct.py). The line is inked with the brush of the hand. WS, HAND as everywhere."""
import sys,os,random; st,IN,OUT=sys.argv[1:4]; IN,OUT=map(os.path.abspath,(IN,OUT)); sys.argv=['x']; HERE='/home/claude/w/pua'; sys.path.insert(0,HERE); os.chdir(HERE)
import numpy as np, ink as I; from skb import S,STROKE,NOLIM,pack,run; from otpatch import Rules
from fontTools.ttLib import TTFont; from fontTools.ttLib.tables import otTables as OT; from fontTools.ttLib.tables.otBase import ValueRecord; from fontTools.pens.ttGlyphPen import TTGlyphPen; from fontTools.ttLib.tables._g_l_y_f import Glyph,GlyphCoordinates; from fontTools.ttLib.tables.ttProgram import Program
DERANI=[*range(0xF16B0,0xF16C7),0xF16CD,0xF16D2]; START,END=0xF16D8,0xF16D9; M=104
SIDE=[((0xE5E1,0xE5E3),-M-9),((0xE5E9,0xE5EB),-M-55),((0xE5F3,0xE5F5),-M-271)]; STACK=[((0xE5E5,0xE5E7),161),((0xE5ED,0xE5EF),195),((0xE5F7,0xE5F9),150)]
def value(**k):
    v=ValueRecord()
    for a,b in k.items(): setattr(v,a,int(b))
    return v
def cov(L,ids): c=OT.Coverage(); c.glyphs=sorted(L,key=ids); return c
def lookup(ty,subs,flag=0,mset=None):
    L=OT.Lookup(); L.LookupType=ty; L.LookupFlag=flag; L.SubTable=subs; L.SubTableCount=len(subs)
    if mset is not None: L.MarkFilteringSet=mset
    return L
def glyph(x,y,on,ends):
    g=Glyph(); g.numberOfContours=len(ends); g.coordinates=GlyphCoordinates([(int(a),int(b)) for a,b in zip(x,y)]); g.flags=np.array(on,np.uint8)&1; g.flags=bytearray(int(v) for v in g.flags); g.endPtsOfContours=[int(e) for e in ends]; g.program=Program(); g.program.fromBytecode(b''); return g
f=TTFont(IN,recalcTimestamp=False,recalcBBoxes=False); cm=f.getBestCmap(); gs=f['glyf']; hm=f['hmtx'].metrics; R=random.Random(5); over={}; recs=[]
q=gs[cm[START]]; half={'W':40,'R':52}[st]; Y=q.yMax-half
for c in DERANI+[0x20]:
    a=hm[cm[c]][0]
    if a<=0: continue
    n=max(3,round((a+90)/130)); p=[(-44+(a+88)*i/n,Y+R.uniform(-4,4),1.) for i in range(n+1)]; over[c]=a; recs.append(pack(c,[S(p,STROKE,1,1,NOLIM|(8 if st=='R' else 0))],1000))
G=run(st,recs,I.PR['SCR'+st]+' AXIS=0',f'/tmp/der{st}{I.HAND}')
sys.path.append('/home/claude/w/code'); from tame import tame
g=f['GDEF'].table; cl=g.GlyphClassDef.classDefs; order=list(f.getGlyphOrder()); names={}
for c,a in over.items():
    o=G[c]; x,y,on=np.array(o.x,float),np.array(o.y,float),(np.array(o.on)&1).astype(bool)
    for _ in range(3):
        if not tame(x,y,on,np.array(o.ends,int)): break
    k='derani.over%X'%c; gs[k]=glyph(np.rint(x-a),np.rint(y),on,o.ends); gs[k].recalcBounds(gs); hm[k]=(0,gs[k].xMin); cl[k]=3; names[c]=k
    if 'vmtx' in f: f['vmtx'].metrics[k]=(1000,0)
f.setGlyphOrder(order+list(names.values())); f['maxp'].numGlyphs=len(f.getGlyphOrder()); f._reverseGlyphOrderDict={n:i for i,n in enumerate(f.getGlyphOrder())}; ids=f.getGlyphID
q=g.MarkGlyphSetsDef; q.Coverage.append(cov(names.values(),ids)); q.MarkSetCount=len(q.Coverage); ms=len(q.Coverage)-1
sub=Rules(f,'GSUB'); m=OT.MultipleSubst(); m.mapping={cm[c]:[cm[c],names[c]] for c in names}; m.Format=1
ch=OT.ChainContextSubst(); ch.Format=3; ch.BacktrackCoverage=[cov([cm[START],*names.values()],ids)]; ch.BacktrackGlyphCount=1; ch.InputCoverage=[cov([cm[c] for c in names],ids)]; ch.InputGlyphCount=1; ch.LookAheadCoverage=[]; ch.LookAheadGlyphCount=0
r=OT.SubstLookupRecord(); r.SequenceIndex=0; r.LookupListIndex=1; ch.SubstLookupRecord=[r]; ch.SubstCount=1
ix=sub.add([lookup(6,[ch],0x10,ms),lookup(2,[m])]); print('   over the names: hung in',sub.hang(['DFLT','latn'],ix[:1],['calt','ccmp']),'places',sub.store(),'bytes')
pos=Rules(f,'GPOS'); P=[]
def pairs(L,v):
    p=OT.PairPos(); p.Format=1; p.Coverage=cov([cm[c] for c in L],ids); p.ValueFormat1=7; p.ValueFormat2=7; p.PairSet=[]
    for a in p.Coverage.glyphs:
        s=OT.PairSet(); s.PairValueRecord=[]
        for b in sorted((cm[c] for c in L),key=ids):
            w=OT.PairValueRecord(); w.SecondGlyph=b; w.Value1,w.Value2=v(a,b); s.PairValueRecord.append(w)
        s.PairValueCount=len(s.PairValueRecord); p.PairSet.append(s)
    p.PairSetCount=len(p.PairSet); return p
for L,k in SIDE: P.append(pairs(L,lambda a,b,k=k:(value(XPlacement=0,YPlacement=0,XAdvance=k),value(XPlacement=0,YPlacement=0,XAdvance=0))))
for L,k in STACK: P.append(pairs(L,lambda a,b,k=k:(value(XPlacement=0,YPlacement=k,XAdvance=-hm[a][0]),value(XPlacement=0,YPlacement=-k,XAdvance=0))))
ix=pos.add([lookup(2,P)]); print('   snakes: hung in',pos.hang(['DFLT','latn'],ix,['kern']),'places',pos.store(),'bytes')
f.save(OUT+'.new'); os.replace(OUT+'.new',OUT); print(OUT,f['maxp'].numGlyphs,'glyphs')
