"""color.py STYLE [flat] - the colour edition (COLR v1 gradients over COLR v0 flats, CPAL palettes): Latin, Greek, Cyrillic, alternates, ornaments and pictographs.
Apple's text engine draws no COLR v1, so "flat" builds a second file for Safari, iPhones and Macs with a version 0 table alone. It has no gradients, so each piece of ink takes the top or the foot colour, whichever is nearer to where it sits."""
import sys,pickle,os
import numpy as np
from collections import defaultdict
from fontTools.ttLib import newTable
from fontTools.colorLib.builder import buildCOLR,buildCPAL
from fontTools.ttLib.tables import otTables as ot
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from ttf import *; from ucd import *; from skb import *; from lgcfont import gn; from vf import core; import ttf; ttf.OVERLAP=False
from assemble import FAM,names,O,OUT,MARKREC,SETNAME
from store import cmap
from graft import graft,multiple,markbase
from spacing import widths
def hx(s,a=1.0): s=s.lstrip('#'); return tuple(int(s[i:i+2],16)/255 for i in(0,2,4))+(a,)
RP=[('Trash panda',['F4E9D8','2A2230','5A4A66','4A3D55','7E6A8C','17121D','3A2F45','FFFFFF','120D17']),('Candy undeath',['FFE3F6','FF4FA3','C9184A','9B5DE5','5A189A','00C2A8','00696B','FFFFFF','2B0A3D']),('Dumpster slime',['E9FFB0','5BBA2F','1E6B2E','A3E635','4D7C0F','0F7A4A','06281A','FFFFFF','06281A']),('Moon party',['B8F2FF','3A0CA3','10002B','4361EE','240046','F72585','7209B7','FFFFFF','10002B']),('Pride',['FFFFFF','E40303','FF8C00','E0B400','008026','24408E','732982','FFFFFF','1A1A1A']),('Campfire',['FFE8C2','D00000','6A040F','F48C06','9D0208','FFBA08','DC2F02','FFFFFF','370617'])]
WP=[('Oak gall',['E3CFA0','3A2313','7A4E2A','B5441E','FFFFFF','1B100A']),('Red lead',['F6D3B0','A82F12','E4702F','2B1A10','FFFFFF','3A0907']),('Verdigris',['CDE8DA','0F4A3C','2F8F73','C2571A','F4FFE0','06241D']),('Orpiment',['4A2E00','FFE27A','D98E04','2F8F73','FFF6D6','3B2300']),('Woad',['CFDDF2','16305E','4F7FBF','B3261E','FFFFFF','0B1626']),('Purple codex',['4A1747','F6EFDC','C9B27C','E4702F','FFF6D6','1F0A1E'])]
class Q: pass
def within(px,py,X,Y):
    """which of these points lie inside the closed line X,Y"""
    x2,y2=np.roll(X,-1),np.roll(Y,-1); c=(Y[None]>py[:,None])!=(y2[None]>py[:,None]); d=np.where(y2==Y,1,y2-Y); return ((c&(px[:,None]<(x2-X)[None]*(py[:,None]-Y[None])/d[None]+X[None])).sum(1)&1).astype(bool)
def split(o):
    """The pieces of ink: every outer contour with its holes, as lists of contour numbers, plus area and centre.
    A hole goes to the smallest outer that holds most of its points. It need not lie wholly inside, because rough ink lets a hole poke out past its own rim; by the nonzero rule the part that pokes out is ink. A contour that belongs to nothing stays as a piece of its own, so no contour is ever lost."""
    e=[int(v) for v in o.ends]; a=0; C=[]
    for i,z in enumerate(e):
        x=o.x[a:z+1].astype(float); y=o.y[a:z+1].astype(float); A=.5*float(np.dot(x,np.roll(y,-1))-np.dot(y,np.roll(x,-1))); C.append((i,a,z+1,A,x.mean(),y.mean(),x.min(),y.min(),x.max(),y.max())); a=z+1
    if not C: return []
    sg=np.sign(max(C,key=lambda c:abs(c[3]))[3]) or 1; outs=[c for c in C if c[3]*sg>0]; G=[[c,[c[0]]] for c in outs]; alone=[]
    for c in C:
        if c[3]*sg>0: continue
        near=[g for g in G if g[0][6]<c[8] and g[0][8]>c[6] and g[0][7]<c[9] and g[0][9]>c[7]]; best=None
        if near:
            k=np.linspace(c[1],c[2]-1,min(40,c[2]-c[1])).astype(int); px,py=o.x[k]+.37,o.y[k]+.41; F=[(within(px,py,o.x[g[0][1]:g[0][2]].astype(float),o.y[g[0][1]:g[0][2]].astype(float)).mean(),g) for g in near]
            full=[g for f,g in F if f>.5]; best=min(full,key=lambda g:abs(g[0][3])) if full else max(F,key=lambda f:f[0])[1] if max(f for f,_ in F)>0 else None
        if best: best[1].append(c[0])
        else: alone.append([c,[c[0]]])
    return G+alone
def take(o,idx,moved=False):
    r=Q(); X=[];Y=[];N=[];E=[];st=[0]+[int(v)+1 for v in o.ends]; n=0
    for i in sorted(idx):
        a,b=st[i],st[i+1]; X.append(o.x[a:b]+(o.dx[a:b] if moved and o.dx is not None else 0)); Y.append(o.y[a:b]+(o.dy[a:b] if moved and o.dy is not None else 0)); N.append(o.on[a:b]); n+=b-a; E.append(n-1)
    r.adv=o.adv; r.x=np.concatenate(X).astype(np.int16) if X else np.zeros(0,np.int16); r.y=np.concatenate(Y).astype(np.int16) if Y else np.zeros(0,np.int16); r.on=np.concatenate(N) if N else np.zeros(0,np.uint8); r.ends=np.array(E,np.uint16); r.dx=r.dy=None; return r
def half(P,c,s):
    """one closed contour [(x,y,on)] cut at the height c: s=1 keeps what is above, s=-1 what is below"""
    n=len(P); i=next((k for k in range(n) if P[k][2]),None)
    if i is None: P=[((P[0][0]+P[-1][0])/2,(P[0][1]+P[-1][1])/2,1)]+P; i=0; n+=1
    P=P[i:]+P[:i]; S=[]; a=P[0][:2]; k=1      # as straight and curved steps
    while k<=n:
        q=P[k%n]
        if q[2]: S.append((a,None,q[:2])); a=q[:2]; k+=1; continue
        r=P[(k+1)%n]
        if r[2]: S.append((a,q[:2],r[:2])); a=r[:2]; k+=2
        else: m=((q[0]+r[0])/2,(q[1]+r[1])/2); S.append((a,q[:2],m)); a=m; k+=1
    o=[]
    def put(x,y,on):
        if on and o and o[-1][2] and abs(o[-1][0]-x)<.5 and abs(o[-1][1]-y)<.5: return
        o.append((x,y,on))
    for a,q,b in S:
        ya,yb=(a[1]-c)*s,(b[1]-c)*s
        if q is None:
            if ya>=0: put(*a,1)
            if ya*yb<0: t=ya/(ya-yb); put(a[0]+(b[0]-a[0])*t,c,1)
            if yb>=0: put(*b,1)
            continue
        yq=(q[1]-c)*s
        if ya>=0 and yb>=0 and yq>=0: put(*a,1); o.append((*q,0)); put(*b,1); continue
        if ya<=0 and yb<=0 and yq<=0: continue
        A=ya-2*yq+yb; T=[]; H=ya-yq
        if abs(A)<1e-9: T=[ya/(2*H)] if H else []
        else:
            D=H*H-A*ya
            if D>0: D=D**.5; T=sorted(((H-D)/A,(H+D)/A))
        T=[0]+[t for t in T if 1e-6<t<1-1e-6]+[1]; at=lambda t:((1-t)**2*a[0]+2*t*(1-t)*q[0]+t*t*b[0],(1-t)**2*a[1]+2*t*(1-t)*q[1]+t*t*b[1])
        for t,u in zip(T,T[1:]):
            m=(at((t+u)/2)[1]-c)*s
            if m<0: continue
            p0,p1=at(t),at(u); L=lambda v,w:((1-v)*(1-w)*a[0]+((1-v)*w+v*(1-w))*q[0]+v*w*b[0],(1-v)*(1-w)*a[1]+((1-v)*w+v*(1-w))*q[1]+v*w*b[1])
            put(*p0,1); o.append((*L(t,u),0)); put(*p1,1)
    while len(o)>1 and o[0][2] and o[-1][2] and abs(o[0][0]-o[-1][0])<.5 and abs(o[0][1]-o[-1][1])<.5: o.pop()
    return o if len(o)>2 else []
def slab(o,lo,hi):
    """the ink between two heights"""
    r=Q(); X=[];Y=[];N=[];E=[]; a=0
    for z in o.ends:
        z=int(z); P=[(float(x),float(y),int(k)) for x,y,k in zip(o.x[a:z+1],o.y[a:z+1],o.on[a:z+1])]; a=z+1
        if not P: continue
        ys=[p[1] for p in P]
        for c,s in ((lo,1),(hi,-1)):
            if c is None or not P: continue
            if (min(ys)-c)*s>=0 and (max(ys)-c)*s>=0: continue
            if (min(ys)-c)*s<=0 and (max(ys)-c)*s<=0: P=[]; continue
            P=half(P,c,s)
        P=[(round(x),round(y),k) for x,y,k in P]
        if len(P)<3 or abs(sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(P,P[1:]+P[:1])))<8: continue
        X+=[p[0] for p in P]; Y+=[p[1] for p in P]; N+=[p[2] for p in P]; E.append(len(X)-1)
    r.adv=o.adv; r.x=np.array(X,np.int16); r.y=np.array(Y,np.int16); r.on=np.array(N,np.uint8); r.ends=np.array(E,np.uint16); r.dx=r.dy=None; return r
if __name__=='__main__':
    st=sys.argv[1]; FLAT='flat' in sys.argv[2:]; D=pickle.load(open(O+f'{st}_lgc.pkl','rb')); M=pickle.load(open(O+f'lgc_{st}.pkl','rb')); B=Builder(); B.add('.notdef',None,600); core(st,B,D,M)
    art={}
    for n,o in D.items():
        q=Q(); q.adv,q.ends,q.on,q.x,q.y,q.dx,q.dy=o
        if len(q.x): art[n]=q
    cm=cmap('NotoEmoji'); inv={g:c for c,g in cm.items()}
    import where as _wh; WT,_=_wh.table()
    pics={}      # code point -> (store, outline); they go in once all of them are known, because a set of tiles shares one width
    for store,key in (('emojiax',lambda k:inv.get(k)),('xcompax',lambda k:k),('xgwax',lambda k:k)):
        for k,g in read_oub(O+f'{st}_{store}.oub'):
            c=key(k)
            if c is None or c in pics or c in B.cm or WT.get(c,('',))[0]=='xgeo' or not len(g.x) or CAT[c] in('Mn','Me','Cn') or gn(c) in B.raw: continue
            pics[c]=({'emojiax':'NotoEmoji','xcompax':'xcomp','xgwax':'xgw'}[store],g)
    # every other character with the Emoji property, re-inked with its ring-closing deltas
    import struct
    from store import skb
    em=set()
    for l in open('/home/claude/w/data/emoji-data.txt',encoding='utf8'):
        l=l.split('#')[0].strip()
        if l and l.split(';')[1].strip() in('Emoji','Extended_Pictographic'): r=l.split(';')[0].strip().split('..'); em|=set(range(int(r[0],16),int(r[-1],16)+1))
    em|=set(range(0x2600,0x27c0))|set(range(0x1f000,0x1f100))|set(range(0x1f300,0x1fb00)); rec=[]
    for c in sorted(em):
        if c in WT and c not in pics and c not in B.cm and gn(c) not in B.raw and WT[c][0] not in('core','proc'): d=skb(WT[c][0])[WT[c][1]]; rec.append(struct.pack('<I',c)+d[4:])
    PRM=dict(l.strip().split('=',1) for l in open('params.sh') if '=' in l and l[0]!='#'); write_skb('/tmp/em%s.skb'%st,rec); import subprocess; subprocess.run(['./brush',st,'/tmp/em%s.skb'%st,'/tmp/em%s.oub'%st]+PRM['SYM'+st].strip('"').split(),check=True)
    for c,g in read_oub('/tmp/em%s.oub'%st):
        if len(g.x): pics[c]=(WT[c][0],g)
    own=widths(st,[(c,s,g) for c,(s,g) in pics.items()])
    for c,(s,g) in pics.items():
        if c in own: g.adv,dx=own[c]; g.x=(g.x+dx).astype(np.int16)
        B.add(gn(c),g,g.adv,(c,)); art[gn(c)]=g
    print(st,'more pictographs',len(rec))
    B.add('uni200D',None,0,(0x200d,)); B.add('uniFE0F',None,0,(0xfe0f,))
    for n,r in MARKREC[st].items():
        g=run(st,[pack(1,parse(r),0,fine=1)],'H=40 ROUGH=0.6 SLIT=0' if st=='W' else 'H=60 HMIN=6 GAPMIN=9 NMAX=1 ROUGH=0.6','/tmp/ck'+st)[1]; B.add(n,g,0); art[n]=g
    base=list(B.order); V1={};V0={}
    def grad(a,b): return {'Format':4,'ColorLine':{'ColorStop':[(0.0,a),(1.0,b)],'Extend':'pad'},'x0':0,'y0':760,'x1':0,'y1':-160,'x2':300,'y2':760}
    def solid(a,al=1.0): return {'Format':2,'PaletteIndex':a,'Alpha':al}
    def lay(p,g): return {'Format':10,'Paint':p,'Glyph':g}
    full=0
    for n,o in list(art.items()):
        G=split(o)
        if not G: continue
        L=[];F=[]
        if n in MARKREC[st]:
            # whites first: everything inside the outer rims, then the ink
            w=take(o,[g[0][0] for g in G]); B.add(n+'.w',w,0); wi,pu=(7,8) if st=='R' else (4,5)
            V1[n]={'Format':1,'Layers':[lay(solid(wi),n+'.w'),lay(solid(pu),n)]}; V0[n]=[(n+'.w',wi),(n,pu)]; continue
        s=take(o,range(len(o.ends)),True); B.add(n+'.s',s,o.adv); L.append(lay(solid(0,1.0 if st=='R' else .55),n+'.s')); F.append((n+'.s',0))
        if st=='R':
            G.sort(key=lambda g:-(g[0][5]+.35*g[0][4])); big=[g for g in G if abs(g[0][3])>500]; sm=[g for g in G if abs(g[0][3])<=500]
            for k in range(3):
                I=[i for g in big[k::3] for i in g[1]]+([i for g in sm for i in g[1]] if k==0 else [])
                if FLAT:
                    up={i for g in G if g[0][5]>300 for i in g[1]}
                    for tag,J,p in (('',[i for i in I if i in up],1+2*k),('f',[i for i in I if i not in up],2+2*k)):
                        if J: B.add(n+'.%d'%k+tag,take(o,J),o.adv); F.append((n+'.%d'%k+tag,p))
                elif I: B.add(n+'.%d'%k,take(o,I),o.adv); L.append(lay(grad(1+2*k,2+2*k),n+'.%d'%k)); F.append((n+'.%d'%k,1+2*k))
        else:
            big=[i for g in G if abs(g[0][3])>2600 for i in g[1]]; sm=[i for g in G if abs(g[0][3])<=2600 for i in g[1]]
            if not big: big,sm=sm,[]
            if FLAT:      # a letter here is one piece of ink, so it is sliced into four shades, each reaching 30 units under the next so that no seam shows
                w=take(o,big)
                for tag,lo,hi,p in (('a',500,None,1),('b',270,530,6),('c',40,300,7),('d',None,70,2)):
                    q=slab(w,lo,hi)
                    if len(q.x): B.add(n+'.0'+tag,q,o.adv); F.append((n+'.0'+tag,p))
            else: B.add(n+'.0',take(o,big),o.adv); L.append(lay(grad(1,2),n+'.0')); F.append((n+'.0',1))
            if sm: B.add(n+'.1',take(o,sm),o.adv); L.append(lay(solid(3),n+'.1')); F.append((n+'.1',3))
        V1[n]={'Format':1,'Layers':L}; V0[n]=F; full+=1
    fam=FAM[st]+(' Color Flat' if FLAT else ' Color'); f=B.font(fam,names=names(st,1,whole=True),xh=500 if st=='W' else 520); addOpenTypeFeaturesFromString(f,open(O+f'{st}.fea').read()); nt=f['name']
    gid={g:i for i,g in enumerate(B.order)}; gd=f['GDEF'].table.GlyphClassDef.classDefs; tgt=[n for n in base if B.box.get(n) and gd.get(n)!=3 and n!='.notdef' and not n.endswith('.mk')]; tgt.sort(key=gid.get); nid=max(x.nameID for x in nt.names); gs=[];gp=[]
    sp=[(int(round((B.box[n][0]+B.box[n][2])/2/12)*12),int(round(B.box[n][3]/12)*12)+14) for n in tgt]; tg=[gid[n] for n in tgt]
    for mk,(tag,label) in SETNAME[st].items():
        nid+=1; nt.setName(label,nid,3,1,0x409); p=ot.FeatureParamsStylisticSet(); p.Version=0; p.UINameID=nid; gs.append((tag,p,2,[multiple(tg,gid[mk])],True)); gp.append(('mark',None,4,[markbase(tg,sp,gid[mk])],True))
    for mk in MARKREC[st]: gd[mk]=3
    graft(f,'GSUB',gs); graft(f,'GPOS',gp)
    pal=RP if st=='R' else WP; lab=[]
    if FLAT and st=='W':
        mix=lambda a,b,t: ''.join('%02X'%round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t) for i in (0,2,4))
        pal=[(n,p+[mix(p[1],p[2],1/3),mix(p[1],p[2],2/3)]) for n,p in pal]
    for n,_ in pal: nid+=1; nt.setName(n,nid,3,1,0x409); lab.append(nid)
    ent=['Stripe','Band one, top','Band one, foot','Band two, top','Band two, foot','Band three, top','Band three, foot','Eye white','Pupil'] if st=='R' else ['Halo','Ink, top','Ink, foot','Splatter','Eye white','Pupil']+['Ink, upper middle','Ink, lower middle']*FLAT; el=[]
    for n in ent: nid+=1; nt.setName(n,nid,3,1,0x409); el.append(nid)
    if FLAT: f['COLR']=buildCOLR(V0,version=0,glyphMap=gid)
    else:      # both generations in one table: old renderers read the flat layers, new ones the gradients
        from fontTools.colorLib.builder import populateCOLRv0
        c1=buildCOLR(V1,version=1,glyphMap=gid); populateCOLRv0(c1.table,V0,gid); f['COLR']=c1
    cp=buildCPAL([[hx(h,.55 if FLAT and st=='W' and i==0 else 1.0) for i,h in enumerate(p)] for _,p in pal],paletteTypes=None,paletteLabels=None,paletteEntryLabels=None); cp.version=1; cp.paletteTypes=[1 if n not in('Orpiment','Purple codex') else 2 for n,_ in pal] if st=='W' else [1,3,3,1,3,3]; cp.paletteLabels=lab; cp.paletteEntryLabels=el; f['CPAL']=cp
    fn=OUT+FAM[st]+('-ColorFlat.ttf' if FLAT else '-Color.ttf'); f.save(fn); print(fn,os.path.getsize(fn),'glyphs',len(B.order),'coloured',full,'chars',len(f.getBestCmap()))
