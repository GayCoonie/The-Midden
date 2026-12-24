"""vf.py STYLE - the variable edition: Latin, Greek, Cyrillic, ornaments and alternates with one axis (BLED for Wodewose and Wuduwasa, MEND for Ringmend)."""
import sys,pickle,os
from collections import defaultdict
from fontTools.ttLib import newTable,TTFont
from fontTools.ttLib.tables._f_v_a_r import Axis,NamedInstance
from fontTools.ttLib.tables.TupleVariation import TupleVariation
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.otlLib.builder import buildStatTable
import ttf; ttf.OVERLAP=True   # here the bands of a tail do run into each other as the axis moves
from ttf import *; from ucd import *; from lgcfont import gn; from assemble import FAM,names,O,OUT,MARKREC,SETNAME
from skb import *
from graft import graft,multiple,markbase
from fontTools.ttLib.tables import otTables as ot
AX={'W':('BLED','Bleed',[('Dry',0),('Damp',40),('Drowned',100)]),'R':('MEND','Mend',[('Ringed',0),('Healing',50),('Mended',100)])}
def core(st,B,D,M,keep=None):
    inv=defaultdict(list)
    for c,n in M['UNI'].items(): inv[n].append(c)
    class Q: pass
    for n,o in D.items():
        q=Q(); q.adv,q.ends,q.on,q.x,q.y,q.dx,q.dy=o; B.add(n,q if len(q.x) else None,o[0],inv.get(n,()))
    sp={0x20:250,0xa0:250,0x2002:500,0x2003:1000,0x2009:200,0x200a:100,0x202f:160,0x2007:B.met['uni0030.tf'][0]}
    for c,a in sp.items():
        n=gn(c)
        if n in B.raw: B.met[n]=(a,0); B.raw[n]=b''; B.cm[c]=n
        else: B.add(n,None,a,(c,))
if __name__=='__main__':
    st=sys.argv[1]; D=pickle.load(open(O+f'{st}_lgc.pkl','rb')); M=pickle.load(open(O+f'lgc_{st}.pkl','rb')); B=Builder(); B.add('.notdef',None,600); core(st,B,D,M)
    for n,r in MARKREC[st].items(): B.add(n,run(st,[pack(1,parse(r),0,fine=1)],'H=40 ROUGH=0.6 SLIT=0' if st=='W' else 'H=60 HMIN=6 GAPMIN=9 NMAX=1 ROUGH=0.6','/tmp/vk'+st)[1],0)
    fam=FAM[st]+' Variable'; f=B.font(fam,names=names(st,1,whole=True),xh=500 if st=='W' else 520); addOpenTypeFeaturesFromString(f,open(O+f'{st}.fea').read())
    tag,label,inst=AX[st]; nt=f['name']; nid=max([x.nameID for x in nt.names if x.nameID>=256] or [255])
    fv=newTable('fvar'); a=Axis(); a.axisTag=tag; a.minValue,a.defaultValue,a.maxValue=0,0,100; nid+=1; nt.setName(label,nid,3,1,0x409); a.axisNameID=nid; fv.axes=[a]; fv.instances=[]
    for n,v in inst:
        i=NamedInstance(); nid+=1; nt.setName(n,nid,3,1,0x409); i.subfamilyNameID=nid; i.coordinates={tag:v}; i.postscriptNameID=0xffff; fv.instances.append(i)
    f['fvar']=fv; gv=newTable('gvar'); gv.version=1; gv.reserved=0; gv.variations={}; k=0
    for n in B.order:
        o=D.get(n)
        if o is None or o[5] is None or not len(o[3]) or not B.raw[n]: gv.variations[n]=[]; continue
        co=list(zip(o[5].tolist(),o[6].tolist()))+[(0,0)]*4; gv.variations[n]=[TupleVariation({tag:(0,1.0,1.0)},co)]; k+=1
    gid={g:i for i,g in enumerate(B.order)}; gd=f['GDEF'].table.GlyphClassDef.classDefs; tgt=[n for n in B.order if B.box.get(n) and gd.get(n)!=3 and n!='.notdef' and not n.endswith('.mk')]; gs=[];gp=[]
    sp=[(int(round((B.box[n][0]+B.box[n][2])/2/12)*12),int(round(B.box[n][3]/12)*12)+14) for n in tgt]; tg=[gid[n] for n in tgt]
    for mk,(tg_,lab) in SETNAME[st].items():
        nid+=1; nt.setName(lab,nid,3,1,0x409); p=ot.FeatureParamsStylisticSet(); p.Version=0; p.UINameID=nid; gs.append((tg_,p,2,[multiple(tg,gid[mk])],True)); gp.append(('mark',None,4,[markbase(tg,sp,gid[mk])],True))
    for mk in MARKREC[st]: gd[mk]=3
    graft(f,'GSUB',gs); graft(f,'GPOS',gp)
    f['gvar']=gv; buildStatTable(f,[dict(tag=tag,name=label,ordering=0,values=[dict(value=v,name=n,flags=0x2 if v==0 else 0) for n,v in inst])],elidedFallbackName=2)
    fn=OUT+FAM[st]+'-Variable.ttf'; f.save(fn); print(fn,os.path.getsize(fn),'glyphs',len(B.order),'moving',k)
