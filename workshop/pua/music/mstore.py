"""mstore.py - the pictures of the notation signs for the tracing programs: 160 pixels to a staff space = 400 units, base line at row 1200. Import it before anything that imports cstore."""
import sys,os,pickle,numpy as np
sys.path[:0]=['/home/claude/w/pua/music','/home/claude/w/pua/trace','/home/claude/w/pua']
import cstore
D=pickle.load(open('/tmp/mus/bpics.pkl','rb'))
def mpic(c,clean=True):
    b,s,x0=D[c]; return np.unpackbits(b)[:s[0]*s[1]].reshape(s).astype(bool)
def orig(c): return D[c][2]/cstore.K      # units from the left edge of the picture to the origin
cstore.BASE=1200; cstore.pic=mpic
