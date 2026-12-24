import pickle; from render import *; import parts
from letters2 import MOVED
BLK=BLK0=['Private Use Variation Selectors','Control Pictures Appendix-A','Control Pictures Appendix-B']
CS=[c for b in BLK for c in sorted(BY) if ROW[c]['block']==b and c not in MOVED]
import numbers2,math
from numbers2 import *
CS=[c for b in BLK0 for c in sorted(BY) if ROW[c]['block']==b and c not in MOVED]
OWN={0xF03C6:numbers2.key('FF|FE',neg=True,r=200),0xF03C7:numbers2.key('FF|FF',neg=True,r=200)}
def tag(ch):
    """the family's own character over a luggage tag"""
    def go(st):
        f=F[st]; ss=[]; hs=1.0
        if ch!=' ':
            t=f.run([ord(ch)]); b=f.box(t); k=min(.80,560/max(b[2]-b[0],1)); q=f.scaled(t,k,0,225); hs=q.hs; b=f.box(q); d=380-(b[0]+b[2])/2; ss=sh(q.s,lambda x,y:(x+d,y))
        w=(.30 if st=="W" else .22)/hs; P=lambda p,fl=PLAIN|NOLIM:S([(float(x),float(y),w) for x,y in p],STROKE,0,0,fl)
        ss+=[P([(130,20),(560,20),(610,-30),(610,-120),(560,-170),(130,-170)],CLOSED|NOLIM|PLAIN),P([(520+46*math.cos(i*math.pi/8),-75+46*math.sin(i*math.pi/8)) for i in range(16)],CLOSED|NOLIM|PLAIN),P([(525,-75),(620,-60),(680,-10),(690,50)])]
        return ink(ss,'LGX',hs=hs,adv=760)
    return go
for i in range(0x20,0x7F): OWN[0x100000+i]=tag(chr(i))
def one(st,c): return OWN[c](st) if c in OWN else sign(st,c,wk=.80 if st=='R' else .9)
def table(st,cs=None): return {c:one(st,c) for c in (cs or CS)}
if __name__=='__main__':
    P='/tmp/pua/trc.pkl'
    if os.path.exists(P): parts._tr.update(pickle.load(open(P,'rb')))
    presign(CS); pickle.dump(parts._tr,open(P,'wb')); D={st:table(st) for st in 'WR'}; W=inked('W',D['W'],'ct'); R=inked('R',D['R'],'ct'); pickle.dump((CS,W,R),open('/tmp/pua/c1.pkl','wb')); print(len(CS))
