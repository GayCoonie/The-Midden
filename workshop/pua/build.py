"""build.py STYLE OUT.ttf [VERSION] - the Private volume of a family: characters that live in the Private Use Area, at the codepoints other fonts use for them.
Outlines come from the pen paths in letters.py, inked by brush.c with the settings of params.sh. Widths come from the ink (the same margins as spacing.py). Tengwar signs are attached to their letters with rules that are measured from the ink."""
import sys,os; WAS=os.getcwd(); sys.path[:0]=['/home/claude/w/code','/home/claude/w/pua']; os.chdir('/home/claude/w/code')
import numpy as np
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from ttf import Builder
from skb import *
from spacing import SIDE
import letters as L, ink as I
st,out=sys.argv[1:3]; out=os.path.join(WAS,out); ver=sys.argv[3] if len(sys.argv)>3 else '0.100'; FAM={'W':'Wodewose','R':'Ringmend'}[st]
COONIE="Some glyph shapes were derived from rendered images of OFL fonts, not from their font code. We offer the non-OFL licenses on the understanding that US law does not protect letter shapes. Elsewhere, the original designers may hold rights that we can't license, so OFL is the safe choice there."      # Coonie's wording, as in assemble.py
NOTE={0:f'Copyright 2026 The {FAM} Project Authors (Coonie).',8:'Coonie',9:'Coonie, drawn by program with Claude',10:'Test file: private-use characters. Scripts, letters, signs, numbers and labels at the codepoints that Catrinity, the Under-ConScript Unicode Registry and many other fonts use.',
      13:'Licensed under OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0, at your choice. '+COONIE,14:'https://github.com/GayCoonie/The-Midden/blob/main/LICENSING.md'}
nm=lambda c:'uni%04X'%c if c<0x10000 else 'u%X'%c
B=Builder(); nd=run(st,[pack(1,parse("[c]90,20! 510,20! 510,680! 90,680!; 170,120 430,580; 170,580 430,120"),600)],'H=40','/tmp/pnd'+st)[1]; B.add('.notdef',nd,600); B.add('space',None,250,(0x20,)); B.add('uni00A0',None,250,(0xa0,))
cs=sorted(L.C); g=I.ink(st,cs); m=SIDE[st]; miss=[c for c in cs if not len(g[c].x)]; assert not miss,miss
WIDE=set(range(0xEB40,0xEB60))      # their loose dots must not be taken for the dots of the next letter
STAFF={*range(0xE770,0xE778),0xE77F}      # the lines of one note run into the next
sh={}; TIGHT={0xE058}        # leans on the letter before it
for c in cs:
    q=g[c]; x0,x1=int(q.x.min()),int(q.x.max())
    if c in L.MARK: B.add(nm(c),q,0,(c,),0); continue
    a,b=(-16,-16) if c in STAFF else (m//4,m) if c in TIGHT else (m+34,m+34) if c in WIDE else (m,m); sh[c]=a-x0; B.add(nm(c),q,x1-x0+a+b,(c,),a-x0)
# ---- everything that trace/all.py drew: the rest of the Catrinity chart
import pickle; sys.path.append('/home/claude/w/pua/trace'); EX={c:v for c,v in pickle.load(open(f'/tmp/pua/all_{st}.pkl','rb')).items() if c not in L.C and len(v[0].x)}; HALF=215 if st=='W' else 270; XM={}; XB=[]
for c in sorted(EX):
    q,adv,mm,mark,kind,src=EX[c]; x0,x1=int(q.x.min()),int(q.x.max())
    if mark or adv==0: B.add(nm(c),q,0,(c,),-HALF if mark else 0); sh[c]=-HALF if mark else 0; XM[c]=mark or 'own'; continue
    if adv is not None: B.add(nm(c),q,int(round(adv)),(c,),0); sh[c]=0
    else: a=m if mm is None else mm; B.add(nm(c),q,x1-x0+2*a,(c,),a-x0); sh[c]=a-x0
    if src=='letters' and not 0x101000<=c<=0x1012FF: XB.append(c)
B.shift=sh
B.add('uni25CC',run(st,[pack(1,parse('o '+' '.join(f'{250+200*np.cos(t):.0f},{250+200*np.sin(t):.0f},22' for t in np.arange(0,2*np.pi,np.pi/6))),500)],'H=30','/tmp/pdc'+st)[1],602 if st=='W' else 640,(0x25cc,),50)
# where the signs sit: over the middle of the bow, clear of the ink that is there
def middle(c):
    """x of the middle of the bow in recipe units"""
    if 0xE000<=c<=0xE01F: i=c-0xE000; dbl=(i//4 in(1,3,4)) if i<24 else i>27; side=1 if i%4<2 else -1; return side*(290 if dbl else 165)
    return {0xE029:-165,0xE031:165,0xE035:-150,0xE036:-155,0xE037:-165,0xE038:-165,0xE03A:300,0xE03B:165,0xE03C:140,0xE078:165,0xE079:290}.get(c)
F=[]; anch={}
for c in cs:
    if c in L.MARK or not 0xE000<=c<=0xE07D: continue
    q=g[c]; k=I.SX[st]; mx=middle(c); mx=mx*k if mx is not None else (int(q.x.min())+int(q.x.max()))/2; near=np.abs(q.x-mx)<120; top=max(int(q.y[near].max()) if near.any() else 460,440); low=min(int(q.y[near].min()) if near.any() else 40,40)
    anch[c]=(round(mx+B.shift[c]),top+(70 if st=='W' else 62),low-(60 if st=='W' else 52),250)
dc=B.box['uni25CC']; anch[0x25cc]=((dc[0]+dc[2])//2,dc[3]+(70 if st=='W' else 62),dc[1]-60,(dc[1]+dc[3])//2)
for c in XB:
    q=EX[c][0]; mx=(int(q.x.min())+int(q.x.max()))/2+sh[c]; anch[c]=(round(mx),max(int(q.y.max()),440)+(70 if st=='W' else 62),min(int(q.y.min()),40)-(60 if st=='W' else 52),250)
marks={}
for c,w in L.MARK.items():
    q=g[c]; y=int(q.y.min()) if w=='top' else int(q.y.max()); marks[c]={'top':(0,y),'bottom':(0,y),'tail':(0,y),'mid':(0,250)}[w]
    F.append('markClass %s <anchor %d %d> @%s;'%(nm(c),*marks[c],w))
for c,w in XM.items():
    q=EX[c][0]
    if w in('top','bottom','mid'): F.append('markClass %s <anchor %d %d> @%s;'%(nm(c),-HALF,{'top':int(q.y.min()),'bottom':int(q.y.max()),'mid':250}[w],w))
F+=['feature mark {']
for n,i in (('top',1),('bottom',2),('mid',3),('tail',2)):
    F.append(f' lookup {n} {{'); F+=['  pos base %s <anchor %d %d> mark @%s;'%(nm(c),a[0],a[i],n) for c,a in anch.items()]; F.append(f' }} {n};')
F.append('} mark;'); F.append('feature mkmk {')
for n in('top','bottom'):
    F.append(f' lookup {n}2 {{')
    for c,w in L.MARK.items():
        if w==n: q=g[c]; F.append('  pos mark %s <anchor 0 %d> mark @%s;'%(nm(c),int(q.y.max())+45 if n=='top' else int(q.y.min())-45,n))
    for c,w in XM.items():
        if w==n: q=EX[c][0]; F.append('  pos mark %s <anchor %d %d> mark @%s;'%(nm(c),-HALF,int(q.y.max())+45 if n=='top' else int(q.y.min())-45,n))
    F.append(f' }} {n}2;')
F.append('} mkmk;'); allm=' '.join(nm(c) for c in [*L.MARK,*XM]); allb=' '.join(nm(c) for c in anch)
F.append('table GDEF { GlyphClassDef [%s],,[%s],; } GDEF;'%(allb,allm))
f=B.font(FAM+' Private',names=NOTE,version=ver,xh=500 if st=='W' else 520); addOpenTypeFeaturesFromString(f,'languagesystem DFLT dflt;\n'+'\n'.join(F)); f.save(out); print(out,len(B.cm),'characters',os.path.getsize(out))
