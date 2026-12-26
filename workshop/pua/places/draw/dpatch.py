"""dpatch.py main IN OUT | han IN OUT OLDMAIN NEWMAIN - lays the signs written with the pen (work/main_*.pkl and the variants chosen by eye from work/mend*.pkl) into a finished font.
Only outlines change: places, widths and rules stay (two quarter-tone signs get a new width). A sign that repeats all contours of a redrawn one (the "alternate style" signs of the private use area, two hands with a dollar) gets the new contours at the same place.
han: the copies of everyday signs that a Han file has of its own follow the main file."""
import sys,os,pickle,time,collections; from array import array
import numpy as np
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import Glyph,GlyphCoordinates
from fontTools.ttLib.tables import ttProgram
W='/home/claude/par/draw/work/'; h=lambda s: [int(x,16) for x in s.split()]
MEND={'mend1':{'solid':h('2628 1F31E 1F374 1F37E 1F37F 1F3C1 1F3C8 1F4EF 1F5BA 1F5D8 1F7AF 1F7B5 1F7C3 1F7E7 1F868 1F869 1FA54'),'solids':h('25AA 1F307 1F5A9 1F5AE 1FA55'),'calm':h('1F6BA')},'mend3':{'solid':h('1F58B 1F776 1FA9B'),'calm':h('1F58D 1F770'),'solids':h('1F775')},'mend2':{'solids':h('1002B0 1002B1 1002B4 1002B6 1002B7 1002B8 1002BB 1002DE 1002E6 100429 100426 100427 1003F6 1003F3 100315')}}
KEEP=h('1F3FD 1F3FE F046B')      # stay as they were: two of the five skin tones, a sign with quotation marks
def signs(own=True):
    """{code: ((x,y,on,ends), new width or None)}. own: with Fieldhand's letters inside emoji (lettered.py)"""
    N={}
    for n in('main_more','main_mus','main_pua','main_pics','main_uni'):
        for c,v in pickle.load(open(W+n+'.pkl','rb')).items(): N[c]=(v[0],v[3] if len(v)>3 else None)
    for f,ch in MEND.items():
        M=pickle.load(open(W+f+'.pkl','rb'))
        for var,C in ch.items():
            for c in C: N[c]=(M[var][c][0],None)
    for c in KEEP: N.pop(c,None)
    if own:
        for c,v in pickle.load(open(W+'main_lett.pkl','rb')).items(): N[c]=(v[0],None)
    return N
def glyph(o,dx=0,dy=0):
    x,y,on,ends=o; g=Glyph(); g.numberOfContours=len(ends); g.coordinates=GlyphCoordinates([(int(a)+dx,int(b)+dy) for a,b in zip(x,y)]); g.flags=array('B',[int(v)&1 for v in on]); g.endPtsOfContours=[int(e) for e in ends]; g.program=ttProgram.Program(); g.program.fromBytecode(b''); return g
def conts(g):
    if g.numberOfContours<=0: return []
    co=g.coordinates; a=0; o=[]
    for b in g.endPtsOfContours: q=[tuple(p) for p in co[a:b+1]]; o.append((q,[v&1 for v in g.flags[a:b+1]])); a=b+1
    return o
def rel(q): x0,y0=q[0]; return tuple((x-x0,y-y0) for x,y in q)
def put(f,n,g,adv=None):
    gs=f['glyf']; hm=f['hmtx'].metrics; o=gs[n]; g.recalcBounds(gs)
    if 'vmtx' in f and n in f['vmtx'].metrics and o.numberOfContours: a,t=f['vmtx'].metrics[n]; f['vmtx'].metrics[n]=(a,t+o.yMax-g.yMax)
    gs.glyphs[n]=g; hm[n]=(adv if adv is not None else hm[n][0],g.xMin)
def main(IN,OUT):
    t=time.time(); f=TTFont(IN,recalcTimestamp=False); gs=f['glyf']; cm=f.getBestCmap(); N=signs(); old={}; new={}
    a,b=gs[cm[0x25AA]],gs[cm[0x2B1D]]; x,y,on,ends=N[0x25AA][0]; sx=(b.xMax-b.xMin)/(a.xMax-a.xMin); sy=(b.yMax-b.yMin)/(a.yMax-a.yMin); N[0x2B1D]=((np.rint(b.xMax-(np.asarray(x)-a.xMin)*sx).astype(int)[::-1],np.rint(b.yMin+(np.asarray(y)-a.yMin)*sy).astype(int)[::-1],np.asarray(on)[::-1],ends),None) if len(ends)==1 else N[0x2B1D]
    for c in sorted(N,reverse=True):      # one glyph can serve two codes: that of Unicode comes last and stays
        if c in cm: new[cm[c]]=N[c]
    first=collections.defaultdict(list)
    for n in new:
        C=conts(gs[n]); old[n]=C
        if C: k=max(C,key=lambda q:len(q[0])); first[rel(k[0])].append((n,k[0][0]))
    done=0; rep=[]
    for n in f.getGlyphOrder():      # repeats
        if n in new or gs[n].isComposite(): continue
        C=conts(gs[n]); S={}
        for q,o in C: S.setdefault(rel(q),[]).append(q[0])
        for q,o in list(C):
            hit=False
            for w,p0 in first.get(rel(q),()):
                dx,dy=q[0][0]-p0[0],q[0][1]-p0[1]; want=[(rel(z),(z[0][0]+dx,z[0][1]+dy)) for z,_ in old[w]]
                if len(old[w])<=len(C) and all(r in S and p in S[r] for r,p in want):
                    if sum(len(z) for z,_ in old[w])<24: continue      # a plain dot or bar
                    gone=set(want); left=[(z,o2) for z,o2 in C if (rel(z),z[0]) not in gone]; X,Y,O,E=[list(v) for v in new[w][0]]; X=[int(v)+dx for v in X]; Y=[int(v)+dy for v in Y]; E=[int(v) for v in E]; O=[int(v) for v in O]
                    for z,o2 in left: X+=[p[0] for p in z]; Y+=[p[1] for p in z]; O+=list(o2); E.append(len(X)-1)
                    rep.append((n,w,len(left),(X,Y,O,E))); hit=True; break
            if hit: break
    for n,(o,adv) in new.items(): put(f,n,glyph(o),adv); done+=1
    for n,w,left,o in rep: put(f,n,glyph(o))
    print('signs',len(N),'glyphs',done,'repeats',len(rep),'with other parts',[(n,w,k) for n,w,k,_ in rep if k][:12],'%.0f s'%(time.time()-t),flush=True)
    pickle.dump(sorted(new)+[r[0] for r in rep],open(W+'patched.pkl','wb')); f.save(OUT); print(OUT,os.path.getsize(OUT),'%.0f s'%(time.time()-t))
def han(IN,OUT,OLD,NEW):
    t=time.time(); f=TTFont(IN,recalcTimestamp=False); a=TTFont(OLD,lazy=True); b=TTFont(NEW,lazy=True); ca,cb,cf=a.getBestCmap(),b.getBestCmap(),f.getBestCmap(); ga,gb,gf=a['glyf'],b['glyf'],f['glyf']; k=0; other=[]
    P=set(pickle.load(open(W+'patched.pkl','rb')))
    for c in sorted(set(ca)&set(cf)):
        if ca[c] not in P or cb[c] not in gb.glyphs and False: continue
        x,y=conts(ga[ca[c]]),conts(gf[cf[c]])
        if not x or not y: continue
        dx,dy=y[0][0][0][0]-x[0][0][0][0],y[0][0][0][1]-x[0][0][0][1]
        if len(x)==len(y) and all(rel(p[0])==rel(q[0]) and (q[0][0][0]-p[0][0][0],q[0][0][1]-p[0][0][1])==(dx,dy) for p,q in zip(x,y)):
            g=gb[cb[c]]; co=np.asarray(g.coordinates); put(f,cf[c],glyph((co[:,0],co[:,1],np.asarray(g.flags)&1,g.endPtsOfContours),dx,dy)); k+=1
        else: other.append(c)
    print('copies that follow',k,'others with their own shape',len(other),['%X'%c for c in other[:30]]); f.save(OUT); print(OUT,os.path.getsize(OUT),'%.0f s'%(time.time()-t))
if __name__=='__main__': (main if sys.argv[1]=='main' else han)(*sys.argv[2:])
