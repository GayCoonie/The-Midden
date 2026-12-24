"""ttf.py - turns engine output into TrueType tables."""
import struct, numpy as np, time
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables import _g_l_y_f
from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
from fontTools.ttLib.tables.O_S_2f_2 import Panose
OVERLAP=False   # the "contours overlap" flag. Traced outlines never overlap, and with the flag FreeType works 16 times as hard and version 2.13.2 refuses wide glyphs at large sizes
def enc(g,dx=0,dy=0):
    """raw glyf record for one traced glyph (or b'' if blank)"""
    n=len(g.x)
    if n==0: return b''
    x=g.x.astype(np.int32)+dx; y=g.y.astype(np.int32)+dy
    X=np.empty(n,np.int32); X[0]=x[0]; X[1:]=x[1:]-x[:-1]; Y=np.empty(n,np.int32); Y[0]=y[0]; Y[1:]=y[1:]-y[:-1]
    ax=np.abs(X); ay=np.abs(Y); xs=(ax<256)&(X!=0); ys=(ay<256)&(Y!=0)
    f=g.on.astype(np.uint8)&1; f=f|(xs<<1).astype(np.uint8)|(ys<<2).astype(np.uint8)|(((X==0)|(xs&(X>0)))<<4).astype(np.uint8)|(((Y==0)|(ys&(Y>0)))<<5).astype(np.uint8)
    if OVERLAP: f[0]|=0x40
    # run-length flags
    ch=np.flatnonzero(np.r_[True,f[1:]!=f[:-1]]); ln=np.diff(np.r_[ch,n]); fb=bytearray()
    for v,l in zip(f[ch].tolist(),ln.tolist()):
        while l>0:
            r=min(l,256)
            if r>2: fb+=bytes((v|8,r-1))
            else: fb+=bytes((v,))*r
            l-=r
    def pack(D,s):
        # short values one byte, long values two bytes, zeros nothing
        L=~s&(D!=0); sz=np.where(s,1,np.where(L,2,0)); off=np.r_[0,np.cumsum(sz)]; out=np.zeros(off[-1],np.uint8); o=off[:-1]
        out[o[s]]=np.abs(D[s]).astype(np.uint8)
        if L.any(): v=D[L].astype(np.int16).astype(np.uint16); out[o[L]]=(v>>8).astype(np.uint8); out[o[L]+1]=(v&255).astype(np.uint8)
        return out.tobytes()
    d=struct.pack('>hhhhh',len(g.ends),int(x.min()),int(y.min()),int(x.max()),int(y.max()))+g.ends.astype('>u2').tobytes()+b'\0\0'+bytes(fb)+pack(X,xs)+pack(Y,ys)
    return d+b'\0'*(-len(d)%2)
class Builder:
    def __init__(s,upm=1000): s.order=['.notdef']; s.raw={}; s.met={}; s.cm={}; s.mp=s.mc=0; s.bb=[9999,9999,-9999,-9999]; s.box={}
    def add(s,name,g,adv=None,uni=(),dx=0,dy=0):
        if name in s.raw and name!='.notdef': raise ValueError('twice '+name)
        d=enc(g,dx,dy) if g is not None else b''; s.raw[name]=d
        if name!='.notdef': s.order.append(name)
        a=int(round(adv if adv is not None else g.adv)); xm=int(g.x.min())+dx if g is not None and len(g.x) else 0
        s.met[name]=(max(0,a),xm); s.box[name]=(xm,int(g.y.min())+dy,int(g.x.max())+dx,int(g.y.max())+dy) if g is not None and len(g.x) else None
        if g is not None and len(g.x):
            s.mp=max(s.mp,len(g.x)); s.mc=max(s.mc,len(g.ends)); s.bb=[min(s.bb[0],xm),min(s.bb[1],int(g.y.min())+dy),max(s.bb[2],int(g.x.max())+dx),max(s.bb[3],int(g.y.max())+dy)]
        for u in uni: s.cm[u]=name
    def font(s,fam,style='Regular',version='1.300',asc=950,desc=-300,win=None,names={},post3=False,xh=500,cap=700):
        f=TTFont(sfntVersion='\0\1\0\0'); f.setGlyphOrder(s.order); f.recalcBBoxes=False; f.recalcTimestamp=False
        gl=newTable('glyf'); gl.glyphs={}; gl.glyphOrder=s.order; gl.axisTags=[]
        for n in s.order: gl.glyphs[n]=_g_l_y_f.Glyph(s.raw.get(n,b''))
        f['glyf']=gl; f['loca']=newTable('loca')
        h=newTable('hmtx'); h.metrics={n:s.met.get(n,(500,0)) for n in s.order}; f['hmtx']=h
        hd=newTable('head'); hd.tableVersion=1.0; hd.fontRevision=float(version); hd.checkSumAdjustment=0; hd.magicNumber=0x5F0F3CF5; hd.flags=3; hd.unitsPerEm=1000; hd.created=hd.modified=3849400000; hd.xMin,hd.yMin,hd.xMax,hd.yMax=s.bb; hd.macStyle=0; hd.lowestRecPPEM=9; hd.fontDirectionHint=2; hd.indexToLocFormat=1; hd.glyphDataFormat=0; f['head']=hd
        hh=newTable('hhea'); hh.tableVersion=0x00010000; hh.ascent=asc; hh.descent=desc; hh.lineGap=0; hh.advanceWidthMax=max(m[0] for m in h.metrics.values()); hh.minLeftSideBearing=min(m[1] for m in h.metrics.values()); hh.minRightSideBearing=-200; hh.xMaxExtent=s.bb[2]; hh.caretSlopeRise=1; hh.caretSlopeRun=hh.caretOffset=hh.reserved0=hh.reserved1=hh.reserved2=hh.reserved3=hh.metricDataFormat=0; hh.numberOfHMetrics=len(s.order); f['hhea']=hh
        m=newTable('maxp'); m.tableVersion=0x00010000; m.numGlyphs=len(s.order); m.maxPoints=s.mp; m.maxContours=s.mc; m.maxCompositePoints=m.maxCompositeContours=0; m.maxZones=1; m.maxTwilightPoints=m.maxStorage=m.maxFunctionDefs=m.maxInstructionDefs=m.maxStackElements=m.maxSizeOfInstructions=m.maxComponentElements=m.maxComponentDepth=0; f['maxp']=m
        setcmap(f,s.cm); o=newTable('OS/2'); o.version=4; w=win or (max(asc,s.bb[3]),max(-desc,-s.bb[1])); ks=sorted(s.cm) or [32]
        o.xAvgCharWidth=int(np.mean([v[0] for v in h.metrics.values() if v[0]>0] or [500])); o.usWeightClass=700 if 'Ringmend' in fam else 500; o.usWidthClass=5; o.fsType=0; o.ySubscriptXSize=600; o.ySubscriptYSize=600; o.ySubscriptXOffset=0; o.ySubscriptYOffset=150; o.ySuperscriptXSize=600; o.ySuperscriptYSize=600; o.ySuperscriptXOffset=0; o.ySuperscriptYOffset=330; o.yStrikeoutSize=60; o.yStrikeoutPosition=int(xh*.55); o.sFamilyClass=0; o.panose=Panose(); 
        for k in ('bFamilyType','bSerifStyle','bWeight','bProportion','bContrast','bStrokeVariation','bArmStyle','bLetterForm','bMidline','bXHeight'): setattr(o.panose,k,0)
        o.panose.bFamilyType=4; o.ulUnicodeRange1=o.ulUnicodeRange2=o.ulUnicodeRange3=o.ulUnicodeRange4=0; o.achVendID='COON'; o.fsSelection=0x40|0x80; o.usFirstCharIndex=min(ks[0],0xffff); o.usLastCharIndex=min(ks[-1],0xffff); o.sTypoAscender=asc; o.sTypoDescender=desc; o.sTypoLineGap=0; o.usWinAscent=min(65535,w[0]); o.usWinDescent=min(65535,w[1]); o.ulCodePageRange1=1; o.ulCodePageRange2=0; o.sxHeight=xh; o.sCapHeight=cap; o.usDefaultChar=0; o.usBreakChar=32; o.usMaxContext=8; f['OS/2']=o
        try: o.recalcUnicodeRanges(f)
        except Exception: pass
        nt=newTable('name'); nt.names=[]; f['name']=nt; ps=(fam+'-'+style).replace(' ','')
        D={0:names.get(0,''),1:fam,2:style,3:version+';COON;'+ps,4:fam if style=='Regular' else fam+' '+style,5:'Version '+version,6:ps,**{k:v for k,v in names.items() if k}}
        for k,v in D.items():
            if v: nt.setName(v,k,3,1,0x409)
        p=newTable('post'); p.formatType=3.0 if post3 else 2.0; p.italicAngle=0; p.underlinePosition=-120; p.underlineThickness=60; p.isFixedPitch=0; p.minMemType42=p.maxMemType42=p.minMemType1=p.maxMemType1=0
        if not post3: p.extraNames=[]; p.mapping={}
        f['post']=p; g=newTable('gasp'); g.version=1; g.gaspRange={0xffff:15}; f['gasp']=g; return f
def setcmap(f,cm):
    t=newTable('cmap'); t.tableVersion=0; t.tables=[]
    for fmt,pid,eid,d in ((4,0,3,{k:v for k,v in cm.items() if k<0x10000 and k!=0xffff}),(12,0,4,cm),(4,3,1,{k:v for k,v in cm.items() if k<0x10000 and k!=0xffff}),(12,3,10,cm)):
        if fmt==4 and not d: continue
        s=CmapSubtable.newSubtable(fmt); s.platformID=pid; s.platEncID=eid; s.language=0; s.cmap=dict(d)
        if fmt==12: s.reserved=0; s.length=0; s.nGroups=0
        t.tables.append(s)
    f['cmap']=t
