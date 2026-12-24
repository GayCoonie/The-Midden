"""patchlines.py WS - the four signs whose stored path was a double line get Fieldhand's single line (ownline.py), in the stores that habit.py leaves alone"""
import sys,os,pickle; sys.path[:0]=['/home/claude/w/code','/home/claude/w/pua']; os.chdir('/home/claude/w/code')
from outl import read_skb; from skb import write_skb; import ownline
WS=sys.argv[1]; WHERE=pickle.load(open('/home/claude/w/out/where.pkl','rb'))
for s in sys.argv[2:]:
    q=f'{WS}/out/sk_{s}.skb'; sk=read_skb(q); new={k:r for k,r in ownline.lines(s,WHERE).items() if k in sk}; order=list(sk); sk.update(new); os.remove(q); write_skb(q,[sk[k] for k in order]); print(s,len(new))
