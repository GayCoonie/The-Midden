"""zn.py - Znamenny marks on neumes: every neume with every mark, and every mark on every other mark, is set with the source font; we look where the mark lands and fit one spot per kind of mark. The font's own tables are not read. -> sol/znamenny.pkl"""
import sys; sys.path[:0]=['/home/claude/own','/home/claude/w/code']
from place import *; from bb import *
p='/home/claude/w/data/NotoZnamennyMusicalNotation-Regular.ttf'; d=open(p,'rb').read(); t=TTFont(p); o=t.getGlyphOrder(); cm=t.getBestCmap(); inv={}
for c,g in cm.items(): inv.setdefault(g,c)
gl=t['glyf']; ink={g for g in o if gl[g].numberOfContours!=0 and g!='.notdef'}; S=Ask(Shaper(d,o),o,ink); cs=[c for c in cm if 0x1cf00<=c<=0x1cfc3 and cm[c] in ink]
marks=[c for c in cs if CAT[c][0]=='M']; neum=[c for c in cs if CAT[c][0]!='M' ]+[c for c in(0x25cc,) if c in cm]
R={}; Z={}; still=0
for b in neum:
    for m in marks:
        q=S.raw(chr(b)+chr(m)); 
        if len(q)!=2: print('odd',hex(b),hex(m),q); continue
        (g,_,x,y,a),(h,_,u,v,w)=q; R[b,m]=(u-x,v-y); still+=(u-x==a and v==0)
print('pairs',len(R),'marks',len(marks),'neumes',len(neum),'mark left where the pen stands',still)
adv={c:S.raw(chr(c))[0][4] for c in neum}
loose=[m for m in marks if all(R[b,m]==(adv[b],0) for b in neum)]; print('never placed by the source',[hex(m) for m in loose])
R={k:v for k,v in R.items() if k[1] not in loose}
some=neum[:6]; free=0
for p1 in marks:
    for m in marks:
        if m in loose: continue
        e=[]; f=0
        for b in some:
            q=S.raw(chr(b)+chr(p1)+chr(m))
            if len(q)!=3: continue
            by={g:(x,y) for g,_,x,y,a in q}
            if len(by)<3: continue
            (g,_,x,y,_),(h,_,u,v,_),(j,_,r,s_,_)=q
            if inv.get(h)!=p1: continue
            e.append((r-u,s_-v)); f+=near((r-x,s_-y),R[b,m],3)
        if e and f<len(e): Z[p1,m]=mode(e)[0]
        elif e: free+=1
own,K=classes(R,{m for _,m in R},neum); own2,K2=classes(Z,{m for _,m in Z},sorted({a for a,_ in Z}))
def model(b,m): 
    i,pt=own[m]; q=K[i].get(b); return q and (q[0]-pt[0],q[1]-pt[1])
bad=sum(1 for k,v in R.items() if not model(*k) or not near(model(*k),v,3)); print('kinds',len(K),'marks',len(own),'mark on mark pairs',len(Z),'free',free,'kinds',len(K2),'pairs that miss',bad)
pickle.dump(dict(own=own,K=K,own2=own2,K2=K2,loose=loose),open(SOLD+'znamenny.pkl','wb'))
