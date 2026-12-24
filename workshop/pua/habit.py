"""habit.py HAND WORKSPACE [STORE ...] - gives every stored pen path the habits of a hand (goth or insular) and writes the new store into WORKSPACE/out.
The paths come from /home/claude/w/out. Every new letter is held against the old one: the same number of pieces, the same number of closed white spaces. Where that changes, a milder form is taken, and the old path as the last way out.
Pictures, signs, numbers made of wedges, Han and kana stay as they are. Writes WORKSPACE/out/habit.json: {store: {glyph: what was done}}"""
import sys,os,json,struct,time,collections; HAND,WS=sys.argv[1],sys.argv[2]; sys.path[:0]=['/home/claude/w/code','/home/claude/w/pua']; os.chdir('/home/claude/w/code')
from multiprocessing import Pool
from skb import S,pack,write_skb,STROKE,DOT,FILL,CUT,CLOSED,CONS,CONE; from store import unpack; from outl import read_skb; import own
from fontTools.ttLib import TTFont
from ucd import block,CAT
import hands,ownline
O='/home/claude/w/out/'; OUT=WS+'/out/'
STORES=['liv','his','NotoSerifTibetan','NotoSerifAhom','NotoSerifDogra','NotoSerifDivesAkuru','NotoSerifYezidi','NotoSerifToto','NotoSerifOldUyghur','NotoSerifMakasar','NotoSerifNPHmong','NotoSerifTodhri','NotoSerifOttomanSiyaq','NotoSansTamilSupplement','NotoSerifKhojki','NotoSansTifinagh','NotoSansSinhala','NotoSansSyriacWestern','NotoNaskhArabic','xKirat','xGurung','xOlOnal','xBeria','xScheh','xpx']
KEEP={'Zyyy','Zinh','Zzzz','Egyp','Xsux','Hluw','Lina','Maya','Ugar','Xpeo','Sgnw','Dupl','Brai'}      # pictures, signs, wedges
NIB={'Thaa':-20}      # single letters of that kind: run turnpen.py after this program. letters that run along the nib and would come out as hairlines: the scribe turns the pen
WIDE={'Yiii','Bamu','Nshu','Hmng','Mend'}
def give(a):
    k,rec,sc,c=a; adv,ss=unpack(rec); hs=struct.unpack_from('<f',rec,8)[0]; n,how=hands.take(HAND,ss,k,sc in own.JOINED,c,sc=sc)
    if sc in NIB:
        for q in n:
            if q.kind==STROKE and q.ang>900: q.ang=NIB[sc]
        if how in('keep','old'): how+=' turned'
    return k,(rec if how in('keep','old') else pack(k,n,adv,hs)),how
def work(s):
    sk=read_skb(O+f'sk_{s}.skb'); sk.update({k:r for k,r in ownline.lines(s,WHERE).items() if k in sk}); sub=O+f'sub/{s}.ttf'
    if os.path.exists(sub):
        W={c:g for c,(q,g) in WHERE.items() if q==s}; P=own.Part(0,s,list(W)); ids={g:i for i,g in enumerate(P.order)}; sc={ids[g]:v for g,v in P.seen.items()}; ch={}
        for c,k in W.items(): ch.setdefault(k,c); sc.setdefault(k,own.scr(c))
    else: cp=(lambda k:k>>5) if s=='oldko' else (lambda k:k if k<0x110000 else k-0x1000000); ch={k:cp(k) for k in sk}; sc={k:own.scr(cp(k)) for k in sk}      # oldko: the forms that an old Korean letter takes in a syllable, 32 numbers for each letter
    J=[]; out={}; how={}
    for k,r in sk.items():
        c=ch.get(k); v=sc.get(k)
        if v is None or v in KEEP or (c is not None and (CAT.get(c) in('So','Sc','Sm') or 'Ideogram' in (block(c) or ''))): out[k]=r; how[k]='sign'; continue
        J.append((k,r,v,c))
    return J,out,how,sc,list(sk)
if __name__=='__main__':
    import pickle; WHERE=pickle.load(open(O+'where.pkl','rb')); T0=time.time(); H={}; tot=collections.Counter()
    with Pool(4) as p:
        for s in sys.argv[3:] or STORES:
            J,out,how,sc,order=work(s)
            for k,r,h in p.imap_unordered(give,J,chunksize=24): out[k]=r; how[k]=h
            q=OUT+f'sk_{s}.skb'; os.path.lexists(q) and os.remove(q); write_skb(q,[out[k] for k in order]); H[s]={str(k):v for k,v in how.items()}; n=collections.Counter(how.values()); tot+=n; bad=collections.Counter(sc.get(k) for k,h in how.items() if h in('old','mild')); print('%5.0f s'%(time.time()-T0),s,dict(n),bad.most_common(8),flush=True)
    q=OUT+'habit.json'; old=json.load(open(q)) if os.path.exists(q) else {}; old.update(H); json.dump(old,open(q,'w')); print(dict(tot))
