"""mfont.py FAM MAIN.ttf VERSION OUTDIR - makes "FAM Music.otf" and "FAM Music.json" from the finished ink (/tmp/mus/ink_FAM.pkl).
SMuFL's rules: four staff spaces to the em (250 units to a space), signs begin at x=0, codepoints of SMuFL 1.4, and beside each its older Unicode address where it has one.
The measurements in the JSON file are taken from our own ink."""
import mstore; from mstore import *; from names import *; import boxes,json,time,math
from fontTools.ttLib import TTFont
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.qu2cuPen import Qu2CuPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
sys.path[:0]=[os.environ['WS']+'/code']
import drawn; drawn.BLANK=set(drawn.BLANK); from texts import TX; from mus import FLAT,rg_
FAM,MAIN,VER,OUT=sys.argv[1:5]; G=pickle.load(open(f'/tmp/mus/ink_{FAM}.pkl','rb')); U=250; SRC=400; t0=time.time(); CL=json.load(open('/tmp/apt/ms/x/smufl/classes.json')); GN=json.load(open('/tmp/apt/ms/x/smufl/glyphnames.json'))
cl=lambda n:{CODE[x] for x in CL[n] if x in CODE}
WAVE=set(rg_((0xEAA0,0xEACB),(0xEACD,0xEAF3),(0xE59D,0xE59E)))|{0xE59E}; WAVE-={0xE59E,0xEAAD,0xEAAE,0xEAC4,0xEACB}
SB={}
for a,b,v in((0xE080,0xE09D,.08),(0xEC80,0xEC8F,.08),(0xECE0,0xECFF,.08),(0xEA50,0xEA6F,.05),(0xEA70,0xEA9F,.08),(0xED00,0xED0F,.08),(0xE880,0xE88F,.04),(0xED10,0xED2F,.05),(0xE4D8,0xE4DF,0)):
    for c in range(a,b+1): SB[c]=v
DYN=range(0xE520,0xE54C)
def rast(q,k=40):
    """own ink as a picture: k pixels to a space; (picture, left, top)"""
    import drawgl; x0,x1,y0,y1=q.x.min(),q.x.max(),q.y.min(),q.y.max(); s=k/SRC; w,h=int((x1-x0)*s)+3,int((y1-y0)*s)+3; return drawgl.raster(q,h,w,s,-x0*s+1,y1*s+1)<128,(x0-1/s)/SRC,(y1+1/s)/SRC
def box(q):
    """the edges of the ink itself, not of the control points beside it"""
    X=[]; Y=[]; a=0
    for e in q.ends:
        e=int(e); x,y,on=q.x[a:e+1].astype(float),q.y[a:e+1].astype(float),(np.asarray(q.on[a:e+1])&1).astype(bool); a=e+1
        if len(x)<3: continue
        nx,ny,no=np.roll(x,-1),np.roll(y,-1),np.roll(on,-1); px,py,po=np.roll(x,1),np.roll(y,1),np.roll(on,1); X+=x[on].tolist(); Y+=y[on].tolist(); o=~on
        for v,p,n,out in((x,px,nx,X),(y,py,ny,Y)):
            p0=np.where(po,p,(p+v)/2)[o]; p2=np.where(no,n,(n+v)/2)[o]; p1=v[o]; out+=p0.tolist()+p2.tolist(); d=p0-2*p1+p2; ok=abs(d)>1e-6; t=np.where(ok,(p0-p1)/np.where(ok,d,1),0); t=np.clip(t,0,1); out+=((1-t)**2*p0+2*t*(1-t)*p1+t*t*p2).tolist()
    return min(X)/SRC,min(Y)/SRC,max(X)/SRC,max(Y)/SRC
SH={}; ADV={}; BB={}
def tight(q,gap):
    """advance at which two copies come as near as gap"""
    m,x0,_=rast(q); h,w=m.shape; L=np.full(h,w); R=np.full(h,-1)
    for j in range(h):
        a=np.nonzero(m[j])[0]
        if len(a): L[j]=a[0]; R[j]=a[-1]
    r=int(.12*40); d=-99
    for j in range(h):
        if R[j]<0: continue
        for i in range(max(0,j-r),min(h,j+r+1)):
            if R[i]>=0: d=max(d,R[j]-L[i])
    return d/40+gap
for c,q in G.items():
    b=box(q); r=boxes.bb(c) if c in D else None; dx=dy=0; z=lambda v,e=.03:abs(v)<e
    if c not in FLAT:
        if c in SB: dx=SB[c]-b[0]
        elif r is None or c in TX: dx=-b[0] if r is None or z(r[0]) else (r[0]+r[2]-b[0]-b[2])/2
        elif z(r[0]): dx=-b[0]
        elif z(r[0]+r[2],.04): dx=-(b[0]+b[2])/2
        if r is not None:
            v=0
            if z(r[1]+r[3],.05): v=-(b[1]+b[3])/2
            elif z(r[1],.02): v=-b[1]
            elif z(r[3],.02): v=-b[3]
            if abs(v)<.09: dy=v
    SH[c]=(dx,dy); b=(b[0]+dx,b[1]+dy,b[2]+dx,b[3]+dy); BB[c]=b
    if c in WAVE and r is not None: a=r[2]+min(0,r[0])
    elif r is not None and z(r[0]+r[2],.04) and c!=0xE210: a=0
    elif c in range(0xE520,0xE528): a=tight(q,.09)
    else: a=b[2]+SB.get(c,0)
    ADV[c]=max(0,a)
# ---------------------------------------------------------------- outlines
class Pen:
    """gathers a drawing, moves and scales it"""
def draw(q,dx,dy,cs,sc):
    pen=Qu2CuPen(cs,max_err=.6,all_cubic=True); a=0
    for e in q.ends:
        e=int(e); X=[((float(x)/SRC+dx)*U,(float(y)/SRC+dy)*U) for x,y in zip(q.x[a:e+1],q.y[a:e+1])]; on=[int(o)&1 for o in q.on[a:e+1]]; a=e+1
        if len(X)<3: continue
        i=next((i for i,o in enumerate(on) if o),None)
        if i is None: X=[((X[-1][0]+X[0][0])/2,(X[-1][1]+X[0][1])/2)]+X; on=[1]+on; i=0
        X=X[i:]+X[:i]; on=on[i:]+on[:i]; pen.moveTo(X[0]); k=1; n=len(X)
        while k<n:
            if on[k]: pen.lineTo(X[k]); k+=1; continue
            j=k
            while j<n and not on[j]: j+=1
            pen.qCurveTo(*X[k:j],X[j] if j<n else X[0]); k=j+1
        pen.closePath()
nm=lambda c:'uni%04X'%c
order=['.notdef','space']+[nm(c) for c in sorted(set(G)|drawn.BLANK)]; cs={}; met={}
p=T2CharStringPen(500,None)
for w in((40,0,460,700),(80,40,420,660)): x0,y0,x1,y1=w; P=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]; P=P if w[0]==40 else P[::-1]; p.moveTo(P[0]); [p.lineTo(z) for z in P[1:]]; p.closePath()
cs['.notdef']=p.getCharString(); met['.notdef']=(500,40); cs['space']=T2CharStringPen(250,None).getCharString(); met['space']=(250,0)
for c in sorted(drawn.BLANK): cs[nm(c)]=T2CharStringPen(0 if c!=0xE0A5 else 295,None).getCharString(); met[nm(c)]=(0 if c!=0xE0A5 else 295,0); ADV[c]=0 if c!=0xE0A5 else 1.18
for c,q in G.items(): a=round(ADV[c]*U); p=T2CharStringPen(a,None,roundTolerance=.5); draw(q,*SH[c],p,1); cs[nm(c)]=p.getCharString(); met[nm(c)]=(a,round(BB[c][0]*U))
main=TTFont(MAIN); nam={r.nameID:r.toUnicode() for r in main['name'].names if r.platformID==3 and r.langID==0x409}; full=FAM+' Music'; ps=FAM+'Music'
cmap={0x20:'space',0xA0:'space'}; cmap.update({c:nm(c) for c in set(G)|drawn.BLANK}); al=0
for n,v in GN.items():
    if 'alternateCodepoint' in v and n in CODE and nm(CODE[n]) in cs:
        u=int(v['alternateCodepoint'][2:],16)
        if u not in cmap: cmap[u]=nm(CODE[n]); al+=1
fb=FontBuilder(1000,isTTF=False); fb.setupGlyphOrder(order); fb.setupCharacterMap(cmap)
fb.setupCFF(ps+'-Regular',{'version':VER,'FullName':full,'FamilyName':full,'Weight':'Regular','Notice':nam[0]},cs,{})
fb.setupHorizontalMetrics(met); y1=max(b[3] for b in BB.values())*U; y0=min(b[1] for b in BB.values())*U
fb.setupHorizontalHeader(ascent=1150,descent=-700,lineGap=0)
desc=f'Music notation in the hand of {FAM}: the signs of the Standard Music Font Layout (SMuFL 1.4) at their own codepoints, for music programs. Letters and numbers are those of {FAM}. The other signs are written along lines that were found in pictures of printed signs (Bravura, SIL OFL 1.1), about a hundred from their names alone.'
fb.setupNameTable({'copyright':nam[0],'familyName':full,'styleName':'Regular','uniqueFontIdentifier':f'{VER};COON;{ps}-Regular','fullName':full,'version':f'Version {VER} beta','psName':ps+'-Regular','manufacturer':nam[8],'designer':nam[9],'description':desc,'licenseDescription':nam[13],'licenseInfoURL':nam[14]},mac=False)
fb.setupOS2(sTypoAscender=1150,sTypoDescender=-700,sTypoLineGap=0,usWinAscent=math.ceil(y1),usWinDescent=math.ceil(-y0),fsSelection=0xC0,achVendID='COON',fsType=0,usWeightClass=400,sxHeight=250,sCapHeight=500,version=4); fb.setupPost(isFixedPitch=0); f=fb.font
f['head'].fontRevision=float(VER); f['OS/2'].recalcUnicodeRanges(f); f['OS/2'].ulUnicodeRange3|=1<<(88-64)
al_=[nm(c) for c in G]
fea='languagesystem DFLT dflt; @ALL=['+' '.join(al_)+'];\nlookup SP { '+' '.join('pos %s @ALL\' <0 %d 0 0>;'%(nm(0xEB90+i),(125*(i+1) if i<8 else -125*(i-7))) for i in range(16))+f' pos uniE09E @ALL\' <0 250 0 0>; pos uniE09F @ALL\' <0 -250 0 0>; }} SP;\nfeature mark {{ lookup SP; }} mark; feature kern {{ lookup SP; }} kern;'
addOpenTypeFeaturesFromString(f,fea)
os.makedirs(OUT,exist_ok=True); f.save(f'{OUT}/{full}.otf'); print('font',len(order),'glyphs',len(cmap),'characters',al,'with a second address',os.path.getsize(f'{OUT}/{full}.otf'),round(time.time()-t0),'s')
# ---------------------------------------------------------------- measurements
R3=lambda v:round(float(v),3); name={c:n for c,n in N.items()}; A={}
def anch(c,k,x,y): A.setdefault(name[c],{})[k]=[R3(x),R3(y)]
def runs(v): i=np.nonzero(v)[0]; return np.split(i,np.nonzero(np.diff(i)>6)[0]+1) if len(i) else []
for c in cl('noteheads')&set(G):
    if 'Whole' in name[c]: continue
    m,x0,yt=rast(G[c],100); dx,dy=SH[c]; xs=np.nonzero(m.any(0))[0]; 
    rt=runs(m[:,xs[-1]-4:xs[-1]+1].any(1)); lf=runs(m[:,xs[0]:xs[0]+5].any(1)); yy=lambda i:yt+dy-i/100
    anch(c,'stemUpSE',BB[c][2],yy(rt[0].mean())); anch(c,'stemDownNW',BB[c][0],yy(lf[-1].mean()))
for c in cl('accidentals')&set(G):
    m,x0,yt=rast(G[c],50); m=m[np.ix_(m.any(1),m.any(0))]; h,w=m.shape; b=BB[c]; k=lambda i,n,lo,hi:lo+(hi-lo)*i/n
    top=np.where(m.any(0),m.argmax(0),h); bot=np.where(m.any(0),m[::-1].argmax(0),h)
    for key,pr,side in(('cutOutNE',top,1),('cutOutSE',bot,1),('cutOutSW',bot,0),('cutOutNW',top,0)):
        v=pr[::-1] if side else pr; e=np.minimum.accumulate(v); ar=(np.arange(w)+1)*e; i=int(ar.argmax()); 
        if ar[i]<.04*2500 or i+1<5 or e[i]<5: continue
        x=b[2]-(i+1)/w*(b[2]-b[0]) if side else b[0]+(i+1)/w*(b[2]-b[0]); d=e[i]/h*(b[3]-b[1]); anch(c,key,x,b[3]-d if key[6]=='N' else b[1]+d)
for c in range(0xE240,0xE250):
    if c not in G: continue
    m,x0,yt=rast(G[c],100); i=np.nonzero(m[:,:14].any(1))[0]; dx,dy=SH[c]
    if c%2==0: anch(c,'stemUpNW',0,max(0,yt+dy-i[0]/100) if yt+dy-i[0]/100<1.5 else 0)
    else: anch(c,'stemDownSW',0,min(0,yt+dy-i[-1]/100))
for c in WAVE&set(G): anch(c,'repeatOffset',ADV[c],0)
for c in cl('dynamics')&set(G):
    m,x0,yt=rast(G[c],50); a=np.nonzero(m)[1]; anch(c,'opticalCenter',x0+SH[c][0]+a.mean()/50,0)
wd=lambda c:BB[c][2]-BB[c][0]; ht=lambda c:BB[c][3]-BB[c][1]
def strips(c):
    m,_,_=rast(G[c],200); v=m[m.shape[0]//2] if ht(c)>wd(c) else m[:,m.shape[1]//2]; z=runs2(v); return [(a/200,b/200) for a,b in z]
def runs2(v): d=np.diff(np.r_[0,v.astype(int),0]); return list(zip(np.nonzero(d>0)[0],np.nonzero(d<0)[0]))
th=ht(0xE010); fi=strips(0xE032); du=strips(0xE031); da=[(a,b) for a,b in [(x/200,y/200) for x,y in runs2(rast(G[0xE036],200)[0].any(1))]]; rp=rast(G[0xE040],200)[0].any(0); rr=runs2(rp)
thin=min(b-a for a,b in fi); thick=max(b-a for a,b in fi)
ED={'textFontFamily':[FAM,'serif'],'staffLineThickness':th,'stemThickness':wd(0xE210),'beamThickness':.5,'beamSpacing':.25,'legerLineThickness':ht(0xE022),'legerLineExtension':.4,'slurEndpointThickness':.1,'slurMidpointThickness':.22,'tieEndpointThickness':.1,'tieMidpointThickness':.22,'thinBarlineThickness':wd(0xE030),'thickBarlineThickness':wd(0xE034),'dashedBarlineThickness':wd(0xE036),'dashedBarlineDashLength':.5,'dashedBarlineGapLength':.25,'barlineSeparation':du[1][0]-du[0][1],'thinThickBarlineSeparation':fi[1][0]-fi[0][1],'repeatBarlineDotSeparation':(rr[2][0]-rr[1][1])/200,'bracketThickness':.5,'subBracketThickness':.16,'hairpinThickness':.16,'octaveLineThickness':.16,'pedalLineThickness':.16,'repeatEndingLineThickness':.16,'arrowShaftThickness':.16,'lyricLineThickness':.16,'textEnclosureThickness':.16,'tupletBracketThickness':.16,'hBarThickness':1.0}
ED={k:R3(v) if not isinstance(v,list) else v for k,v in ED.items()}
J={'fontName':full,'fontVersion':float(VER),'engravingDefaults':ED,'glyphAdvanceWidths':{name[c]:R3(round(ADV[c]*U)/U) for c in sorted(ADV)},'glyphBBoxes':{name[c]:{'bBoxNE':[R3(b[2]),R3(b[3])],'bBoxSW':[R3(b[0]),R3(b[1])]} for c,b in sorted(BB.items())},'glyphsWithAnchors':{n:A[n] for n in sorted(A)}}
json.dump(J,open(f'{OUT}/{full}.json','w',encoding='utf8'),indent=1,ensure_ascii=False); print('anchors for',len(A),ED)
