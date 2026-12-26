"""patchhan.py W|R OUTDIR IN.ttf OUT.ttf - letters that were inked anew go into a file that is not assembled again (Han A, B, C): each lies where the old one lay. OUTDIR has the new inks, OUTDIR/old150 those of version 1.500"""
import sys,os; st,D,IN,OUT=sys.argv[1:5]; sys.argv=['x']; sys.path[:0]=['/home/claude/w/pua/repair','/home/claude/w/code','/home/claude/w/pua']
import numpy as np, paths; from skb import read_oub; from tame import tame; from fontTools.ttLib import TTFont; from fontTools.ttLib.tables._g_l_y_f import Glyph,GlyphCoordinates; from fontTools.ttLib.tables.ttProgram import Program
W=paths.W; f=TTFont(IN,recalcTimestamp=False,recalcBBoxes=False); cm=f.getBestCmap(); gs=f['glyf']; by={}
for c in cm:
    if c in W: by.setdefault(W[c][0],{}).setdefault(W[c][1],[]).append(c)
n=[]; miss=[]
for s,K in by.items():
    a,b=f'{D}/old150/{st}_{s}.oub',f'{D}/{st}_{s}.oub'
    if not(os.path.exists(a) and os.path.exists(b)): continue
    A,B=read_oub(a),read_oub(b); P,Q={k:g for k,g in A if k in K},{k:g for k,g in B if k in K}
    for k,o in P.items():
        q=Q[k]
        if len(o.x)==len(q.x) and np.array_equal(o.x,q.x) and np.array_equal(o.y,q.y): continue
        for c in K[k]:
            g=gs[cm[c]]
            if g.isComposite() or not g.numberOfContours: miss.append(c); continue
            dx,dy=g.xMin-int(np.min(o.x)),g.yMin-int(np.min(o.y))
            if (g.xMax-int(np.max(o.x)),g.yMax-int(np.max(o.y)))!=(dx,dy): miss.append((hex(c),dx,dy,g.xMax-int(np.max(o.x)),g.yMax-int(np.max(o.y))))
            x,y,on=np.array(q.x,float),np.array(q.y,float),(np.array(q.on)&1).astype(bool); e=np.array(q.ends,int)
            for _ in range(3):
                if not tame(x,y,on,e): break
            z=Glyph(); z.numberOfContours=len(e); z.coordinates=GlyphCoordinates([(int(round(u+dx)),int(round(v+dy))) for u,v in zip(x,y)]); z.flags=bytearray(int(v) for v in on); z.endPtsOfContours=[int(v) for v in e]; z.program=Program(); z.program.fromBytecode(b''); nm=cm[c]; gs[nm]=z; z.recalcBounds(gs)
            w,_=f['hmtx'].metrics[nm]; f['hmtx'].metrics[nm]=(w,z.xMin)
            if 'vmtx' in f: h,t=f['vmtx'].metrics[nm]; f['vmtx'].metrics[nm]=(h,t+g.yMax-z.yMax)
            n.append(c)
m=f['maxp']; m.recalc(f)
f.save(OUT+'.new'); os.replace(OUT+'.new',OUT); print(OUT,'patched',' '.join('%X'%c for c in sorted(n)),'| not in the same place',miss)
