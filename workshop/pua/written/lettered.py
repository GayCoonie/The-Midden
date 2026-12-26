"""lettered.py - emoji with writing in them (ATM, 10, BACK, July 17 ...) get the letters of the family itself. The shared drawings have plain printed ones there.
WS=workspace of the hand: python3 lettered.py W|R TARGET_OUT      reads w/out/sk_NotoEmoji.skb, writes TARGET_OUT/sk_NotoEmoji.skb
Places and sizes come from Fieldhand (fieldhand-shared/written-signs/lettered.py), whose emoji are 1/1.27 as large."""
import sys,os,pickle,struct,math; WS=os.environ['WS']; ST,OUT=sys.argv[1:3]; sys.path[:0]=['/home/claude/w/pua/written',WS+'/code']; os.chdir(WS+'/code')
import cov; from skb import S,pack,STROKE,DOT,FILL,CUT,HAIR,CLOSED,NOLIM,NEWGRP,write_skb; from outl import read_skb; from store import unpack
sys.path.append('/home/claude/w/pua/newlines'); sys.path.append('/home/claude/w/pua/repair')
import written
from shapely.geometry import box
from shapely.ops import unary_union
F={'W':cov.FW,'R':cov.FR}[ST]; HT={'W':47,'R':68}[ST]; K=1.27; T=lambda x,y:(x*K,y*K-146); HAND=os.environ.get('HAND','')
if not F.cache.get('ext'):      # rare letters are not needed here
    pass
def word(t,cx,base,cap,wide,white,fat=1.):
    g=F.run([ord(c) for c in t],1.0)
    if g is None: raise KeyError(t)
    k=cap*K/F.cap; X=[p[0] for z in g.s for p in z.p]; l,h=min(X),max(X); a=min(k,wide*K/(h-l)); ox,oy=T(cx,base); out=[]; ss=[(q,[(ox+a*(x-(l+h)/2),oy+k*y,w) for x,y,w in q.p]) for q in g.s]
    for q,p in ss:
        if white:
            if q.kind==STROKE:
                r=max(19.,HT*{'W':.74,'R':.62}[ST]*g.hs*min(1.,a)*fat); pp=[(x,y,max(15.,r*min(1.25,w))) for x,y,w in p]; pp=pp+[pp[0]] if q.fl&CLOSED else pp; d=[pp[0]]
                for u,v in zip(pp,pp[1:]):
                    n=max(1,int(math.dist(u[:2],v[:2])/10)); d+=[tuple(u[i]+(v[i]-u[i])*j/n for i in range(3)) for j in range(1,n+1)]
                out.append(S(d,CUT))
            elif q.kind==DOT: x,y,w=p[0]; out.append(S([(x,y,w*k),(x+3,y,w*k)],CUT))
        else: out.append(S([(x,y,(w*g.hs*max(.42,a)*1.1*fat if q.kind==STROKE else w*k)) for x,y,w in p],q.kind,q.st,q.en,q.fl,q.ang))
    return out
def edit(ss,boxes,words,white):
    B=unary_union([box(*T(b[0],b[1]),*T(b[2],b[3])) for b in boxes]) if boxes else None; out=[]; i=0; done=False
    while i<len(ss):
        q=ss[i]
        if q.kind!=FILL:
            if B is None or not all(B.buffer(12).contains(written.shapely.Point(p[0],p[1])) for p in q.p): out.append(q)
            i+=1; continue
        j=i+1
        while j<len(ss) and ss[j].kind==FILL and not ss[j].fl&NEWGRP: j+=1
        P=written.poly(ss[i:j])
        if B is not None:
            if white and P.intersects(B) and not done: P=P.union(B); done=True
            elif not white: P=P.difference(B)
        out+=written.fills(P,q.fl) if not P.is_empty else []; i=j
    if white and not done: raise ValueError('no solid under the words')
    for w in words: out+=word(*w[:5],white,*w[5:])
    return out
low={'goth':1,'insular':1}.get(HAND,0); big=lambda t: t.capitalize() if low else t      # capitals only, that is no way to write blackletter
P={}; A=lambda c,white,boxes,*w: P.setdefault(c,[]).append((white,boxes,w))
A(0x1F3E7,1,[(125,150,870,620)],('ATM',495,265,265,680)); A(0x1F51F,0,[(190,60,745,720)],('10',465,190,455,470,1.2))
A(0x1F520,1,[(170,90,800,720)],('A',365,430,215,230),('B',640,430,215,220),('C',365,140,215,220),('D',640,140,215,230)); A(0x1F521,1,[(170,90,800,720)],('a',365,440,215,220),('b',640,440,215,220),('c',365,150,215,220),('d',640,150,215,220))
A(0x1F522,1,[(170,90,800,720)],('1',365,430,215,220),('2',640,430,215,220),('3',365,140,215,220),('4',640,140,215,220)); A(0x1F523,1,[(225,105,800,365)],('&',345,140,205,230),('%',650,140,205,250)); A(0x1F524,1,[(150,220,830,620)],('abc',500,300,270,640))
for c,t in((0x1F519,'BACK'),(0x1F51A,'END'),(0x1F51B,'ON!'),(0x1F51C,'SOON'),(0x1F51D,'TOP')): A(c,1,[(140,40,850,285)],(big(t),488,82,180,690 if len(t)>3 else 590))
A(0x1F6BE,1,[(150,165,860,610)],('WC',500,262,290,640))
A(0x1F4C5,1,[(285,510,705,745)],('July',500,580,140,370)); A(0x1F4C5,0,[(230,50,790,440)],('17',500,115,275,420,1.1)); A(0x1F4C6,1,[(270,515,690,750)],('July',478,590,135,360)); A(0x1F4C6,0,[(240,130,635,440)],('17',442,165,245,320,1.1))
A(0x1F3EA,1,[(190,505,520,770)],('24',355,548,190,280)); A(0x1F3E8,0,[(365,335,655,650)],('H',505,365,255,240)); A(0x1F3E6,0,[(415,455,600,672)],('$',505,492,145,170))
for c,t,x in((0x1F947,'1',487),(0x1F948,'2',497),(0x1F949,'3',500)): A(c,0,[(400,80,600,345)],(t,x,112,215,200))
A(0x1F4B1,0,[(140,262,405,750),(530,90,840,525)],('$',275,350,320,250),('¥',690,112,365,290))
for c,t in((0x1F4B4,'¥'),(0x1F4B5,'$'),(0x1F4B7,'£'),(0x1F4B6,'€')): A(c,0,[(195,325,385,628)],(t,293,372,205,190))
A(0x1F3B0,0,[(243,222,367,398),(410,222,523,398),(572,222,703,398)],('7',303,245,135,95),('7',465,245,135,95),('7',640,245,135,95))
def main():
    W=pickle.load(open('/home/claude/w/out/where.pkl','rb')); sk=read_skb('/home/claude/w/out/sk_NotoEmoji.skb'); bad=[]
    for c,L in P.items():
        s,k=W[c]; assert s=='NotoEmoji'; adv,ss=unpack(sk[k]); key,seed,hs,_,fine,_=struct.unpack_from('<IIffHH',sk[k],0)
        try:
            for white,b,w in L: ss=edit(ss,b,w,white)
        except (ValueError,KeyError) as e: bad.append(('%X'%c,repr(e))); continue
        sk[k]=pack(key,ss,adv,hs,seed,fine)
    write_skb(OUT+'/sk_NotoEmoji.skb.new',list(sk.values())); os.replace(OUT+'/sk_NotoEmoji.skb.new',OUT+'/sk_NotoEmoji.skb'); print(ST,HAND,len(P)-len(bad),'lettered',bad)
main()
