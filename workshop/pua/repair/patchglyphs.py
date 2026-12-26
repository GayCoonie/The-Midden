"""patchglyphs.py STYLE_STORE.oub IN.ttf OUT.ttf HEX,... - letters that were inked anew go into a finished file. A glyph of a square script (kana, Bopomofo) lies in the font where it lies in the ink. In every other script the room on both sides of the ink stays what it was."""
import sys,os; O,IN,OUT,L=sys.argv[1:5]; O,IN,OUT=map(os.path.abspath,(O,IN,OUT)); sys.argv=['x']; sys.path[:0]=['/home/claude/w/pua/repair','/home/claude/w/code','/home/claude/w/pua']
import numpy as np, paths; from skb import read_oub; from tame import tame; from fontTools.ttLib import TTFont; from fontTools.ttLib.tables._g_l_y_f import Glyph,GlyphCoordinates; from fontTools.ttLib.tables.ttProgram import Program
W=paths.W; f=TTFont(IN,recalcTimestamp=False,recalcBBoxes=False); cm=f.getBestCmap(); gs=f['glyf']; Q=dict(read_oub(O)); hm=f['hmtx'].metrics
for c in (int(h,16) for h in L.split(',')):
    s,k=W[c]; assert O.endswith(f'_{s}.oub'),(hex(c),s); q=Q[k]; nm=cm[c]; g=gs[nm]; w=hm[nm][0]; square=s in('kana','upright')
    x,y,on=np.array(q.x,float),np.array(q.y,float),(np.array(q.on)&1).astype(bool); e=np.array(q.ends,int)
    for _ in range(3):
        if not tame(x,y,on,e): break
    x0,x1,y1=g.xMin,g.xMax,g.yMax; dx=0 if square else x0-round(float(x.min()))
    z=Glyph(); z.numberOfContours=len(e); z.coordinates=GlyphCoordinates([(int(round(u+dx)),int(round(v))) for u,v in zip(x,y)]); z.flags=bytearray(int(v) for v in on); z.endPtsOfContours=[int(v) for v in e]; z.program=Program(); z.program.fromBytecode(b''); gs[nm]=z; z.recalcBounds(gs)
    hm[nm]=(w if square else w+(z.xMax-x1),z.xMin)
    if 'vmtx' in f: h,t=f['vmtx'].metrics[nm]; f['vmtx'].metrics[nm]=(h,t+y1-z.yMax)
    print('%X'%c,(x0,x1),'->',(z.xMin,z.xMax),hm[nm])
f['maxp'].recalc(f); f.save(OUT+'.new'); os.replace(OUT+'.new',OUT)
