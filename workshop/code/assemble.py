"""assemble.py STYLE VOLUME - builds one installable font: outlines from the engine, shaping rules from the core program plus the open script fonts."""
import sys,json,pickle,time,os,re,gc
from collections import defaultdict,Counter
import numpy as np
from fontTools.ttLib import TTFont,newTable
from fontTools.ttLib.tables import _g_l_y_f, otTables as ot
from fontTools.merge import Merger,Options
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.otlLib import builder as OB
from ttf import *; from ucd import *; from skb import *; from store import cmap as subcmap
from where import table
from lgcfont import gn
import extras
O='/home/claude/w/out/'; OUT='/home/claude/w/fonts/'; T0=time.time()
def log(*a): print('%6.1f'%(time.time()-T0),*a,flush=True)
GIDS=['liv','his','NotoSerifTibetan','NotoSerifAhom','NotoSerifDogra','NotoSerifDivesAkuru','NotoSerifYezidi','NotoSerifToto','NotoSerifOldUyghur','NotoSerifMakasar','NotoSerifNPHmong','NotoSerifTodhri','NotoSerifOttomanSiyaq','NotoSansTamilSupplement','NotoSansDuployan','NotoSerifKhojki','NotoSansTifinagh','NotoSansSyriacWestern','NotoNaskhArabic','NotoSansSignWriting','xKirat','xGurung','xOlOnal','xBeria']
PLAINGID=['NotoMusic','NotoZnamennyMusicalNotation','NotoSansSymbols2','NotoSansSymbols','NotoEmoji','NotoSansMono']   # looked up by code point, no shaping
HISTORIC={'his','NotoSerifAhom','NotoSerifDogra','NotoSerifOldUyghur','NotoSerifMakasar','NotoSerifTodhri','NotoSerifOttomanSiyaq','NotoSansDuployan','NotoSerifYezidi'}
HB=lambda c: block(c)
def volume(c,src):
    s=src[0]
    if (s in HISTORIC) and block(c) in('Vedic Extensions','Miscellaneous Symbols','Dingbats'): return 1
    if s in('han','sini','xkhi','kana','hangul','jamo','sealx','xjur'):
        b=block(c)
        if s in('sini','xkhi','sealx','xjur'): return 5
        if s in('kana','hangul','jamo'): return 3
        if b in('CJK Unified Ideographs','CJK Unified Ideographs Extension A','CJK Compatibility Ideographs','CJK Radicals Supplement','Kangxi Radicals','CJK Symbols and Punctuation','CJK Strokes','Bopomofo','Bopomofo Extended','Enclosed CJK Letters and Months','CJK Compatibility','CJK Compatibility Forms','Small Form Variants','Vertical Forms','Halfwidth and Fullwidth Forms','Ideographic Description Characters','Kanbun','Yijing Hexagram Symbols','Tai Xuan Jing Symbols','Counting Rod Numerals','Enclosed Ideographic Supplement','Ideographic Symbols and Punctuation'): return 3
        if b in('CJK Unified Ideographs Extension %s'%x for x in 'BCDEF'): return 4
        if b.startswith('CJK Unified Ideographs Extension') or b=='CJK Compatibility Ideographs Supplement': return 5
        return 3
    if (s in HISTORIC and s!='NotoSansDuployan') or s=='xegy': return 2
    if s in('NotoSansSignWriting','NotoSansDuployan'): return 6
    b=block(c)
    if b in('Archaic Cuneiform Numerals','Egyptian Hieroglyph Format Controls','Cuneiform Numbers and Punctuation','Sidetic','Tulu-Tigalari','Ancient Greek Musical Notation','Glagolitic','Kawi') and s!='core' and s!='liv': return 2
    return 1
FAM={'W':'Wodewose','R':'Ringmend'}; VN={1:'',2:' Old',3:' Han A',4:' Han B',5:' Han C',6:' Signs'}
VER='1.100'
COPY={'W':'Copyright 2026 The Wodewose Project Authors (Coonie). Made from Noto fonts (Copyright 2022 The Noto Project Authors), GlyphWiki drawings and other open sources named in PROVENANCE.md.','R':'Copyright 2026 The Ringmend Project Authors (Coonie). Made from Noto fonts (Copyright 2022 The Noto Project Authors), GlyphWiki drawings and other open sources named in PROVENANCE.md.'}
DESC={'W':'A brush blackletter for all of Unicode 18: wide nib, torn edges, scribal habits. Middle English wodewose, wild man of the woods.','R':'A plush brush for all of Unicode 18: every stroke is a ringed raccoon tail, and the eye closes the gaps.'}
NOTE="Some glyph shapes were derived from rendered images of OFL fonts, not from their font code. We offer the non-OFL licenses on the understanding that US law does not protect letter shapes. Elsewhere, the original designers may hold rights that we can't license, so OFL is the safe choice there."      # Coonie's wording
WHOLE=(3,4,5)      # the volumes that hold nothing of an OFL font but shapes seen in pictures: they, the variable and the colour fonts carry the whole choice of licences
def names(st,v,whole=None):
    n={0:COPY[st],8:'Coonie',9:'Coonie, drawn by program with Claude',10:DESC[st],13:'This Font Software is licensed under the SIL Open Font License, Version 1.1. The licence is available with a FAQ at https://openfontlicense.org',14:'https://openfontlicense.org'}
    if v in WHOLE if whole is None else whole:
        n[0]=f'Copyright 2026 The {FAM[st]} Project Authors (Coonie). PROVENANCE.md names the sources of the shapes.'
        n[13]='Licensed under OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0, at your choice. '+('' if v==4 and not whole else NOTE); n[13]=n[13].strip(); n[14]='https://github.com/GayCoonie/The-Midden/blob/main/LICENSING.md'
    return n
def oub(st,name): return read_oub(O+f'{st}_{name}.oub')
MARKREC={'R':{'eyes.mk':"[p]o -86,92,84 86,92,84; [x]o -86,92,59 86,92,59; [p]o -70,82,35 102,82,35; [x]o -60,96,11 112,96,11",'ears.mk':"[f p]~-250,-34! -286,110 -230,212 -128,140 -84,6!; [f p]~250,-34! 286,110 230,212 128,140 84,6!; [x]~-214,50,20 -222,120,24 -166,92,17; [x]~214,50,20 222,120,24 166,92,17",'dead.mk':"[p w.42]-146,34 -38,142; [p w.42]-146,142 -38,34; [p w.42]38,34 146,142; [p w.42]38,142 146,34"},
 'W':{'eyes.mk':"[f p]-196,116! -112,30! -24,74! -66,140!; [f p]196,116! 112,30! 24,74! 66,140!; [x]o -106,88,27 106,88,27; [p]o -102,84,11 110,84,11"}}
SETNAME={'R':{'eyes.mk':('ss03','Eyes: every glyph looks at you'),'ears.mk':('ss04','Ears on everything'),'dead.mk':('ss05','Undead eyes')},'W':{'eyes.mk':('ss08','Watched: eyes in the wood')}}
UVS={}      # variation sequences that a source font knows: {(base, selector): glyph}
def loadpart(name,cps,prefix):
    p=O+f'sub/{name}.ttf'; old=TTFont(p,lazy=True).getGlyphOrder(); new=['.notdef']+[prefix+re.sub(r'[^A-Za-z0-9._]','_',n) for n in old[1:]]
    seen=Counter(); 
    for i,n in enumerate(new):
        seen[n]+=1
        if seen[n]>1: new[i]=n+'.d%d'%seen[n]
    f=TTFont(p); f.setGlyphOrder(new)
    for t in ('GSUB','GPOS','GDEF','cmap','hmtx'): 
        if t in f: f[t].tables if t=='cmap' else getattr(f[t],'table',None)
    for t in list(f.keys()):
        if t not in('GlyphOrder','head','hhea','maxp','OS/2','hmtx','cmap','loca','glyf','name','post','GDEF','GPOS','GSUB'): del f[t]
    for t in ('GSUB','GPOS'):
        if t not in f: continue
        tb=f[t].table
        if not tb or not tb.ScriptList: del f[t]; continue
        tb.ScriptList.ScriptRecord=[r for r in tb.ScriptList.ScriptRecord if r.ScriptTag not in('latn','grek','cyrl')]; tb.ScriptList.ScriptCount=len(tb.ScriptList.ScriptRecord)
        if getattr(tb,'FeatureVariations',None): tb.FeatureVariations=None; tb.Version=0x00010000
    po=f['post']; po.formatType=2.0; po.extraNames=[]; po.mapping={}
    gl=newTable('glyf'); gl.glyphs={n:_g_l_y_f.Glyph(b'') for n in new}; gl.glyphOrder=new; gl.axisTags=[]; f['glyf']=gl; f['loca']=newTable('loca'); f.recalcBBoxes=False
    if f['head'].unitsPerEm!=1000:
        from fontTools.ttLib.scaleUpem import scale_upem
        scale_upem(f,1000)
    cm=f.getBestCmap(); keep={c:g for c,g in cm.items() if c in cps or c in(0x200c,0x200d,0x25cc,0x34f,0x200b,0x2060,0x20,0xa0,0x2d) or c in extras.CONTROL}
    for t in f['cmap'].tables:
        if t.format==14: UVS.update({(b,vs):g or cm[b] for vs,l in t.uvsDict.items() for b,g in l if b in cps})
    return f,new,{c:g for c,g in cm.items() if c in cps},keep
def sortfeatures(tb):
    fr=tb.FeatureList.FeatureRecord; o=sorted(range(len(fr)),key=lambda i:(fr[i].FeatureTag,i)); m={old:new for new,old in enumerate(o)}; tb.FeatureList.FeatureRecord=[fr[i] for i in o]
    for s in tb.ScriptList.ScriptRecord:
        for l in [s.Script.DefaultLangSys]+[x.LangSys for x in s.Script.LangSysRecord]:
            if l: l.FeatureIndex=sorted(m[i] for i in l.FeatureIndex); l.ReqFeatureIndex=m.get(l.ReqFeatureIndex,0xffff) if l.ReqFeatureIndex!=0xffff else 0xffff
def addfeature(f,tag,lookup,where,params=None):
    if where not in f:
        t=newTable(where); t.table=getattr(ot,where)(); t.table.Version=0x00010000; t.table.ScriptList=ot.ScriptList(); r=ot.ScriptRecord(); r.ScriptTag='DFLT'; r.Script=ot.Script(); r.Script.DefaultLangSys=ot.DefaultLangSys(); r.Script.DefaultLangSys.ReqFeatureIndex=0xffff; r.Script.DefaultLangSys.FeatureIndex=[]; r.Script.DefaultLangSys.LookupOrder=None; r.Script.LangSysRecord=[]; t.table.ScriptList.ScriptRecord=[r]; t.table.FeatureList=ot.FeatureList(); t.table.FeatureList.FeatureRecord=[]; t.table.LookupList=ot.LookupList(); t.table.LookupList.Lookup=[]; f[where]=t
    tb=f[where].table; tb.LookupList.Lookup.append(lookup); li=len(tb.LookupList.Lookup)-1; r=ot.FeatureRecord(); r.FeatureTag=tag; r.Feature=ot.Feature(); r.Feature.FeatureParams=params; r.Feature.LookupListIndex=[li]; r.Feature.LookupCount=1; tb.FeatureList.FeatureRecord.append(r); fi=len(tb.FeatureList.FeatureRecord)-1
    for s in tb.ScriptList.ScriptRecord:
        if s.Script.DefaultLangSys is None: s.Script.DefaultLangSys=ot.DefaultLangSys(); s.Script.DefaultLangSys.ReqFeatureIndex=0xffff; s.Script.DefaultLangSys.FeatureIndex=[]; s.Script.DefaultLangSys.LookupOrder=None
        for l in [s.Script.DefaultLangSys]+[x.LangSys for x in s.Script.LangSysRecord]: l.FeatureIndex.append(fi)
    return li
def joinfeature(f,tag,lookup,where,params=None):
    """add a lookup to the feature a shaper will really pick: the first record with this tag in each language system"""
    if where not in f: return addfeature(f,tag,lookup,where,params)
    tb=f[where].table; tb.LookupList.Lookup.append(lookup); li=len(tb.LookupList.Lookup)-1; fr=tb.FeatureList.FeatureRecord; new=None; done=set()
    for s in tb.ScriptList.ScriptRecord:
        for l in [s.Script.DefaultLangSys]+[x.LangSys for x in s.Script.LangSysRecord]:
            if not l: continue
            k=next((i for i in l.FeatureIndex if fr[i].FeatureTag==tag),None)
            if k is None:
                if new is None:
                    r=ot.FeatureRecord(); r.FeatureTag=tag; r.Feature=ot.Feature(); r.Feature.FeatureParams=params; r.Feature.LookupListIndex=[li]; r.Feature.LookupCount=1; fr.append(r); new=len(fr)-1; done.add(new)
                l.FeatureIndex.append(new)
            elif k not in done: fr[k].Feature.LookupListIndex.append(li); fr[k].Feature.LookupCount=len(fr[k].Feature.LookupListIndex); done.add(k)
    return li
def toext(f,tag,only=None):
    """store every lookup through an extension record, so a table of any size packs without 16-bit offsets running out"""
    if tag not in f or not f[tag].table.LookupList: return
    et={'GSUB':7,'GPOS':9}[tag]; C=ot.lookupTypes[tag][et]
    for i,l in enumerate(f[tag].table.LookupList.Lookup):
        if only is not None and i<only: continue
        if not l.SubTable or l.SubTable[0].__class__.LookupType==et: continue
        l.LookupType=et; new=[]
        for x in l.SubTable: e=C(); e.Format=1; e.ExtSubTable=x; new.append(e)
        l.SubTable=new
def mklookup(sub,flag=0,typ=None):
    l=ot.Lookup(); l.LookupFlag=flag; l.SubTable=sub; l.SubTableCount=len(sub); l.LookupType=typ; return l
VERT={0x3001:0xfe11,0x3002:0xfe12,0xff0c:0xfe10,0xff1a:0xfe13,0xff1b:0xfe14,0xff01:0xfe15,0xff1f:0xfe16,0x3016:0xfe17,0x3017:0xfe18,0x2026:0xfe19,0x2025:0xfe30,0x2014:0xfe31,0x2013:0xfe32,0xff3f:0xfe33,0xff08:0xfe35,0xff09:0xfe36,0xff5b:0xfe37,0xff5d:0xfe38,0x3014:0xfe39,0x3015:0xfe3a,0x3010:0xfe3b,0x3011:0xfe3c,0x300a:0xfe3d,0x300b:0xfe3e,0x3008:0xfe3f,0x3009:0xfe40,0x300c:0xfe41,0x300d:0xfe42,0x300e:0xfe43,0x300f:0xfe44,0xff3b:0xfe47,0xff3d:0xfe48}
def build(st,v):
    W,_=table(); vols=defaultdict(dict)
    for c,s in W.items():
        if volume(c,s)==v: vols[s[0]][c]=s[1]
    log(st,'volume',v,{k:len(x) for k,x in vols.items()},sum(len(x) for x in vols.values()))
    B=Builder(); ex={}  # names whose outline comes later
    core=v==1; fam=FAM[st]+VN[v]
    # .notdef: an open box with the face's own hand
    nd=run(st,[pack(1,parse("[c]90,20! 510,20! 510,680! 90,680!; 170,120 430,580; 170,580 430,120"),600)],'H=40','/tmp/nd'+st+str(v))[1]; B.add('.notdef',nd,600)
    blanks=[c for c in GRAPHIC if CAT[c]=='Zs']+[0x2800,0x13441,0x13442]
    fea=None
    if core:
        M=pickle.load(open(O+f'lgc_{st}.pkl','rb')); D=pickle.load(open(O+f'{st}_lgc.pkl','rb')); inv=defaultdict(list)
        for c,n in M['UNI'].items(): inv[n].append(c)
        class Q: pass
        for n,o in D.items():
            q=Q(); q.adv,q.ends,q.on,q.x,q.y,q.dx,q.dy=o; B.add(n,q if len(q.x) else None,o[0],inv.get(n,()))
        fea=open(O+f'{st}.fea').read()
        sp={0x20:250,0xa0:250,0x2000:500,0x2001:1000,0x2002:500,0x2003:1000,0x2004:333,0x2005:250,0x2006:167,0x2007:B.met['uni0030.tf'][0],0x2008:200,0x2009:200,0x200a:100,0x202f:160,0x205f:222,0x3000:1000}
        for c,a in sp.items():
            n=gn(c)
            if n in B.raw: B.met[n]=(a,0); B.raw[n]=b''; B.cm[c]=n
            else: B.add(n,None,a,(c,))
        for c in (0x200b,0x200c,0x200d,0x2060,0xfeff,0x200e,0x200f,0x202a,0x202b,0x202c,0x202d,0x202e,0x2066,0x2067,0x2068,0x2069,0x061c,0x2061,0x2062,0x2063,0x2064,0xad):
            if gn(c) not in B.raw: B.add(gn(c),None,0,(c,)) if c!=0xad else B.cm.__setitem__(0xad,'uni002D')
    else: B.add('space',None,250,(0x20,))
    if 0x2800 in [c for c in blanks] and v==1: B.add('uni2800',None,600,(0x2800,))
    if v==2: B.add('u13441',None,1000,(0x13441,)); B.add('u13442',None,500,(0x13442,))
    if v==2: extras.copies(st,W,B,oub)
    if v in(3,5): extras.circle(st,B,oub)
    # stores addressed by code point
    cpstores=[s for s in vols if (s not in GIDS or (v==1 and s in HISTORIC)) and s!='core']
    for s in cpstores:
        want=vols[s]; byk=defaultdict(list)
        for c,k in want.items(): byk[k].append(c)
        n0=0
        for k,g in oub(st,s):
            for c in byk.get(k,()):
                a=g.adv; dx=0
                if CAT[c] in('Mn','Me') and a>0 and s in PLAINGID: a=0
                if st=='R' and s in('xpx',) and a>0: a+=26; dx=13
                B.add(gn(c),g if len(g.x) else None,a,(c,),dx); n0+=1
            if s=='jamo' and k>=0x1000000: B.add('jm%04X'%(k-0x1000000),g,0,())
        log(' ',s,n0,'of',len(want))
    for n,r in MARKREC[st].items():
        g=run(st,[pack(1,parse(r),0,fine=1)],'H=40 ROUGH=0.6 SLIT=0' if st=='W' else 'H=60 HMIN=6 GAPMIN=9 NMAX=1 ROUGH=0.6','/tmp/mk'+st+str(v))[1]; B.add(n,g,0)
    # shaped parts
    parts0=any(s in vols and s not in cpstores for s in GIDS)
    tmp='/tmp/asm_%s%d_'%(st,v); parts=[]; later={}
    for i,s in enumerate([s for s in GIDS if s in vols and s not in cpstores]):
        f,order,cm,keep=loadpart(s,set(vols[s]),'n%d.'%i); have=set(B.cm)
        if s=='liv': cm,keep=extras.early(f,cm,keep)
        new={c:g for c,g in cm.items() if c not in have}; extra={c:g for c,g in keep.items() if c not in have and c not in new}; allc={**new,**extra}
        setcmap(f,allc); B.cm.update({c:None for c in allc}); f.save(tmp+f'{i}.ttf'); parts.append(tmp+f'{i}.ttf')
        later[s]=order; log('  part',s,len(order),'chars',len(new),'+',len(extra)); f.close()
    B.cm={c:n for c,n in B.cm.items() if n}
    base=B.font(fam,names=names(st,v),xh=500 if st=='W' else 520,post3=v in(3,4,5) and not parts0)
    ends={n:B.box[n] for n in B.box}
    if fea: log(' compiling features'); addOpenTypeFeaturesFromString(base,fea); log(' features done')
    if v==3:
        L=['languagesystem DFLT dflt; languagesystem hang dflt; languagesystem hani dflt; languagesystem kana dflt;']; vs=[(gn(a),gn(b)) for a,b in VERT.items() if a in B.cm and b in B.cm]
        if vs: L.append('feature vert { sub [%s] by [%s]; } vert;'%(' '.join(a for a,_ in vs),' '.join(b for _,b in vs)))
        j=[n for n in B.order if n.startswith('jm')]; V=[n for n in j if 0x1160<=int(n[2:],16)<=0x11a7 or 0xd7b0<=int(n[2:],16)<=0xd7c6]; T=[n for n in j if n not in V]
        for t,x in (('vjmo',V),('tjmo',T)):
            x=[n for n in x if gn(int(n[2:],16)) in B.raw]
            if x: L.append('feature %s { sub [%s] by [%s]; } %s;'%(t,' '.join(gn(int(n[2:],16)) for n in x),' '.join(x),t))
        addOpenTypeFeaturesFromString(base,'\n'.join(L)); log(' vert',len(vs),'jamo',len(V),len(T))
    if parts:
        em=base['glyf']; e2=newTable('glyf'); e2.glyphs={n:_g_l_y_f.Glyph(b'') for n in B.order}; e2.glyphOrder=B.order; e2.axisTags=[]; base['glyf']=e2; keepn=[x for x in base['name'].names if x.nameID>=256]; base.save(tmp+'base.ttf'); 
        o=Options(); o.drop_tables=['gasp']; m=Merger(o); f=m.merge([tmp+'base.ttf']+parts); log(' merged',len(f.getGlyphOrder()))
        go=f.getGlyphOrder(); assert len(set(go))==len(go)
        B2=Builder(); B2.order=list(go); B2.raw=dict(B.raw); B2.met=dict(B.met); B2.box=dict(B.box); B2.mp,B2.mc,B2.bb=B.mp,B.mc,list(B.bb)
        hm=f['hmtx'].metrics
        for s,order in later.items():
            got=0; done=set()
            for k,g in oub(st,s):
                if k>=len(order): continue
                n=order[k]
                if n=='.notdef' or n in done: continue
                done.add(n); d=enc(g); B2.raw[n]=d; a=hm[n][0]; got+=1
                if len(g.x):
                    B2.met[n]=(a,int(g.x.min())); B2.box[n]=(int(g.x.min()),int(g.y.min()),int(g.x.max()),int(g.y.max())); B2.mp=max(B2.mp,len(g.x)); B2.mc=max(B2.mc,len(g.ends)); b=B2.box[n]; B2.bb=[min(B2.bb[0],b[0]),min(B2.bb[1],b[1]),max(B2.bb[2],b[2]),max(B2.bb[3],b[3])]
            for n in order[1:]:
                if n not in done: B2.met[n]=(hm[n][0],0)
            log('  inked',s,got,'of',len(order))
        B2.cm=dict(f.getBestCmap()); extras.controls(st,v,B2); fin=B2.font(fam,names=names(st,v),xh=500 if st=='W' else 520,post3=v in(3,4,5)); 
        fin['name'].names+=keepn
        for t in ('GSUB','GPOS','GDEF'):
            if t in f: fin[t]=f[t]
        B=B2; base=fin
    quad=None
    if v==2:      # hieroglyphs that stack and sit side by side
        import quadrat
        sign={B.cm[c]:c>=0x13460 for c in B.cm if 0x13000<=c<=0x1342F or 0x13460<=c<=0x143FF}; quad=quadrat.prepare(base,B,sign); setcmap(base,B.cm)
    # accents for every letter, stacks for Tulu-Tigalari, and script names for the shapers
    subs=None; M={}; gd=base['GDEF'].table.GlyphClassDef.classDefs if 'GDEF' in base and base['GDEF'].table.GlyphClassDef else {}
    if v in(1,2):
        extras.scripts(base,v); subs=extras.stacks(base,B) if v==2 else None
        if 'GPOS' in base: M=extras.marks(st,v,base,B,W)
        if v==1: extras.znamenny(base,B,joinfeature); extras.hebrew(base,B)
        for c,n in B.cm.items():
            if CAT.get(c) in('Mn','Me') and not re.match(r'n\d+\.',n): gd[n]=3
        for n in M: gd[n]=3
    # eyes, ears: on every inked glyph that is not a mark
    tgt=[n for n in B.order if B.box.get(n) and gd.get(n)!=3 and n!='.notdef' and not n.endswith('.mk') and not n.startswith('jm') and not re.fullmatch(r'q\d+',n)]; gid={n:i for i,n in enumerate(B.order)}; tgt.sort(key=gid.get)
    nt=base['name']; nid=max([x.nameID for x in nt.names if x.nameID>=256] or [255]); spots=[(int(round((B.box[n][0]+B.box[n][2])/2/12)*12),int(round(B.box[n][3]/12)*12)+14) for n in tgt]; tg=[gid[n] for n in tgt]
    from graft import graft,multiple,markbase
    gs=[];gp=[]
    if quad: gs,gp=([x] for x in quadrat.rules(quad))
    if M: a,b=extras.rules(st,v,B,tgt,M,subs); gs+=a; gp+=b
    for mk,(tag,label) in SETNAME[st].items():
        nid+=1; nt.setName(label,nid,3,1,0x409); p=ot.FeatureParamsStylisticSet(); p.Version=0; p.UINameID=nid
        gs.append((tag,p,2,[multiple(tg[i:i+6000],gid[mk]) for i in range(0,len(tg),6000)],True)); gp.append(('mark',None,4,[markbase(tg[i:i+6000],spots[i:i+6000],gid[mk]) for i in range(0,len(tg),6000)],True))
    for t in ('GSUB','GPOS'):
        if t not in base:   # an empty table to graft onto
            q=newTable(t); q.table=getattr(ot,t)(); q.table.Version=0x00010000; q.table.ScriptList=ot.ScriptList(); r=ot.ScriptRecord(); r.ScriptTag='DFLT'; r.Script=ot.Script(); r.Script.DefaultLangSys=ot.DefaultLangSys(); r.Script.DefaultLangSys.ReqFeatureIndex=0xffff; r.Script.DefaultLangSys.FeatureIndex=[]; r.Script.DefaultLangSys.LookupOrder=None; r.Script.LangSysRecord=[]; q.table.ScriptList.ScriptRecord=[r]; q.table.FeatureList=ot.FeatureList(); q.table.FeatureList.FeatureRecord=[]; q.table.LookupList=ot.LookupList(); q.table.LookupList.Lookup=[]; base[t]=q
    log(' grafting eyes',graft(base,'GSUB',gs),graft(base,'GPOS',gp))
    if 'GDEF' not in base:
        t=newTable('GDEF'); t.table=ot.GDEF(); t.table.Version=0x00010000; t.table.GlyphClassDef=ot.GlyphClassDef(); t.table.GlyphClassDef.classDefs={}; t.table.AttachList=t.table.LigCaretList=t.table.MarkAttachClassDef=None; base['GDEF']=t
    cd=base['GDEF'].table.GlyphClassDef.classDefs
    for mk in MARKREC[st]: cd[mk]=3
    for n in gd: cd[n]=gd[n]
    if quad:
        for n in quad['ctl']: cd[n]=3
        for L in quad['roles'].values():
            for n in L: cd[n]=1
    for n in tgt: cd.setdefault(n,1)
    if v in(3,4,5):
        vh=newTable('vhea'); vh.tableVersion=0x00010000; vh.ascent=500; vh.descent=-500; vh.lineGap=0; vh.advanceHeightMax=1000; vh.minTopSideBearing=-200; vh.minBottomSideBearing=-200; vh.yMaxExtent=1100; vh.caretSlopeRise=0; vh.caretSlopeRun=1; vh.caretOffset=0; vh.reserved0=vh.reserved1=vh.reserved2=vh.reserved3=vh.reserved4=0; vh.metricDataFormat=0; vh.numberOfVMetrics=len(B.order); base['vhea']=vh
        vm=newTable('vmtx'); vm.metrics={n:(1000,880-(B.box[n][3] if B.box.get(n) else 880)) for n in B.order}; base['vmtx']=vm
    extras.sequences(base,B,v,UVS)
    base['OS/2'].usMaxContext=12; base['OS/2'].achVendID='COON'
    os.makedirs(OUT,exist_ok=True); fn=OUT+(FAM[st]+VN[v]).replace(' ','')+'-Regular.ttf'; base.save(fn); log('saved',fn,os.path.getsize(fn),'glyphs',len(B.order),'chars',len(base.getBestCmap()))
    for p in parts+[tmp+'base.ttf']:
        if os.path.exists(p): os.remove(p)
    pickle.dump({'box':B.box,'met':B.met},open(O+f'asm_{st}{v}.pkl','wb'))
if __name__=='__main__': build(sys.argv[1],int(sys.argv[2]))
