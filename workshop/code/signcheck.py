"""signcheck.py - the signs that stand on, around or before another character, in the finished files of both families: do they take no room of their own, and are they where they belong?
Version 1.310 had faults here that no other check looked for: voicing signs beside their kana, Korean fillers with a box, notes that fell apart, old Korean letters on top of each other."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys,unicodedata,random
import numpy as np,cv2,uharfbuzz as hb
from fontTools.ttLib import TTFont
import oldko,extras
from ucd import *
D='/home/claude/w/fonts/'; bad=0; K=.1; S=260
class Face:
    def __init__(s,fn): s.t=TTFont(D+fn,lazy=True); s.f=hb.Font(hb.Face(hb.Blob.from_file_path(D+fn))); s.g=s.t['glyf']; s.o=s.t.getGlyphOrder(); s.cm=s.t.getBestCmap(); s.memo={}
    def shape(s,x,**k):
        b=hb.Buffer(); b.add_str(x); b.guess_segment_properties(); b.cluster_level=hb.BufferClusterLevel.CHARACTERS
        for a,v in k.items(): setattr(b,a,v)
        hb.shape(s.f,b,{}); X=Y=0; out=[]
        for i,p in zip(b.glyph_infos,b.glyph_positions): out.append((i.codepoint,X+p.x_offset,Y+p.y_offset,p.x_advance,p.y_advance)); X+=p.x_advance; Y+=p.y_advance
        return out,X,Y
    def box(s,g): q=s.g[s.o[g]]; return (q.xMin,q.yMin,q.xMax,q.yMax) if q.numberOfContours else None
    def ink(s,g,x,y):
        """one glyph as a picture, set down at x, y"""
        im=np.zeros((S,S),np.uint8); q=s.g[s.o[g]]
        if not q.numberOfContours: return im
        if g not in s.memo:
            P,E,_=q.getCoordinates(s.g); P=np.array(P,float); a=0; L=[]
            for e in E: L.append(P[a:e+1]); a=e+1
            s.memo[g]=L
        cv2.fillPoly(im,[np.round(np.c_[(p[:,0]+x)*K+60,200-(p[:,1]+y)*K]).astype(np.int32) for p in s.memo[g]],1); return im
def say(ok,what,*a):
    global bad; bad+=not ok; print('  ','ok   ' if ok else 'WRONG',what,*a,flush=True)
hexes=lambda L: ' '.join(L[:8])+(' ...' if len(L)>8 else '')
for fam in('Wodewose','Wuduwasa','Ringmend'):
    print(fam); A,M,C=Face(fam+'HanA-Regular.ttf'),Face(fam+'-Regular.ttf'),Face(fam+'HanC-Regular.ttf')
    # Korean fillers
    f=[c for c in oldko.FILLER if c not in A.cm or A.box(A.shape(chr(c))[0][0][0]) or c in M.cm]; say(not f,'Korean fillers are blank and only in Han A',[hex(c) for c in f])
    # voicing signs on kana, in both directions
    wide=[]; off=[]; on=[]; up=[]; n=0
    for c in extras.KANA:
        if c not in A.cm or len(unicodedata.normalize('NFD',chr(c)))>1: continue      # が has its sign already
        for v in extras.VOICE:
            x=chr(c)+chr(v); g,X,Y=A.shape(x); n+=1
            if X!=A.shape(chr(c))[1]: wide.append('%X'%c)
            if len(g)==1: continue      # there is a ready kana for it
            a,b=(A.ink(*q[:3]) for q in g); k=A.box(g[0][0]); z=A.box(g[1][0]); cx=(z[0]+z[2])/2+g[1][1]; cy=(z[1]+z[3])/2+g[1][2]
            if not(cx>(k[0]+k[2])/2 and cy>(k[1]+k[3])/2): off.append('%X'%c)
            if (a&b).sum()>.12*b.sum(): on.append('%X+%X'%(c,v))
            if A.shape(x,direction='ttb')[2]!=-1000: up.append('%X'%c)
    say(not wide,'kana with a voicing sign are as wide as without,',n,'pairs',hexes(wide)); say(not off,'the sign is in the upper right corner',hexes(off)); say(len(on)<n*.03,'pairs where an eighth of the sign or more lies on the kana:',len(on),hexes(on)); say(not up,'in vertical text they take one cell',hexes(up))
    w=[hex(c) for c in extras.CORNER if A.shape('天'+chr(c))[1]!=1000 or A.shape('天'+chr(c),direction='ttb')[2]!=-1000]; say(not w,'tone marks at the corners take no room',w)
    # old Korean
    rnd=random.Random(1); ok=lambda c: c in A.cm; L=[c for c in oldko.LEAD if ok(c)]; V=[c for c in oldko.VOW if ok(c)]; T=[c for c in oldko.TAIL if ok(c)]; meet=[]; parts=[]; size=[]; m=0
    for i in range(6000):
        s=chr(rnd.choice(L))+chr(rnd.choice(V))+(chr(rnd.choice(T)) if i%2 else '')
        if len(unicodedata.normalize('NFC',s))==1: continue
        g,X,Y=A.shape(s); q=[A.ink(*z[:3]) for z in g]; m+=1; k=sum(z.sum() for z in q); over=k-(sum(q)>0).sum()
        if len(g)!=len(s): parts.append(s)
        if over>.04*k: meet.append(s)
        if X!=1000 or A.shape(s,direction='ttb')[2]!=-1000: size.append(s)
    say(not size,'old Korean syllables take one cell,',m,'tried',size[:4]); say(not parts,'and one form for each letter',parts[:4]); say(len(meet)<m*.03,'syllables whose letters lie on each other with 4% of their ink or more:',len(meet),meet[:6])
    # notes
    w=['%X'%c for c in extras.READY if [q[0] for q in M.shape(unicodedata.normalize('NFD',chr(c)))[0]]!=[q[0] for q in M.shape(chr(c))[0]]]; say(not w,'the',len(extras.READY),'ready notes and their parts look the same',hexes(w)); far=[]; signs=[]
    for c in extras.HEADS:
        if c in extras.READY: continue
        for s in(0x1d165,0x1d166):
            g,X,Y=M.shape(chr(c)+chr(s))
            if len(g)==1: continue      # a ready note
            a,b=(M.box(q[0]) for q in g); gap=b[0]+g[1][1]-(a[2]+g[0][1]); (gap>4 or b[2]+g[1][1]<a[0]) and far.append('%X+%X'%(c,s))
    say(not far,'stems touch their heads',hexes(far))
    for c in(0x1d157,0x1d158,0x1d15f,0x1d160,0x1d1bb):
        w=M.shape(chr(c))[1]
        for a,b in((0x1d167,0x1d169),(0x1d17b,0x1d182),(0x1d185,0x1d18b),(0x1d1aa,0x1d1ad)):
            for s in range(a,b+1):
                if M.shape(chr(c)+chr(s))[1]!=w: signs.append('%X+%X'%(c,s))
    say(not signs,'signs on notes take no room',hexes(signs))
    # arrows, dots, half marks and rings
    Z=[*map(ord,'aeinoxABEMW09#+'),0x3b1,0x3a9,0x416,0x44f,0x10d0,0x561,0xe01,0x905,0x2200,0x222b,0x25a1]; room=[]; aside=[]; cut=[]; half=[]
    for c in Z:
        w=M.shape(chr(c))[1]
        for s in extras.GENERAL:
            if s not in M.cm: continue
            g,X,Y=M.shape(chr(c)+chr(s)); b=M.box(g[0][0]); z=M.box(g[-1][0]); x0,x1=z[0]+g[-1][1],z[2]+g[-1][1]; l0,l1=b[0]+g[0][1],b[2]+g[0][1]
            if s in extras.AROUND:
                if x0<-90 or x1>X+90: cut.append('%X+%X'%(c,s))
                if s!=0x20e7 and not(x0<l0+20 and x1>l1-20) and x1-x0>l1-l0+40: aside.append('%X+%X'%(c,s))
            elif X!=w: room.append('%X+%X'%(c,s))
            elif s in extras.HALF and extras.HALF[s][0][-1]!='m':
                if abs((x1-X) if extras.HALF[s][0][-1]=='l' else x0)>36: half.append('%X+%X'%(c,s))
            elif s!=0x20f0 and abs((x0+x1)/2-(l0+l1)/2)>120: aside.append('%X+%X'%(c,s))
    say(not room,'arrows, dots and lines take no room',hexes(room)); say(not aside,'they sit over the middle of the letter, or go round it',hexes(aside)); say(not cut,'rings keep clear of the neighbours',hexes(cut)); say(not half,'halves of a sign meet between two letters',hexes(half))
    # strokes that were stored as their two edges
    thick=lambda F,c: (lambda im: 2*cv2.distanceTransform(im,cv2.DIST_L2,5).max()/K)(F.ink(F.t.getGlyphID(F.cm[c]),0,0)); t={'%X'%c:round(thick(F,c)) for F,L in((C,(0x191cd,0x191ce,0x191cf)),(A,(0x3121,0x31bf))) for c in L}; say(min(t.values())>45,'strokes at their widest',t)
print('wrong:',bad); sys.exit(bad>0)
