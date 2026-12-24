"""apply.py - lays the letters that were written anew over the stored pen paths that all our fonts share, because blind readers took the old shapes for other letters.
Thai and Lao with their small loops, Hebrew ת and ם, the hook of Urdu ہ, the vowel sign u of Meitei (all shared with Fieldhand, typed by hand there), Khmer រ and វ, the tone marks of N'Ko, and the knobs at the ends of strokes in the scripts of India (न had lost its own and looked like त).
Starts from out/prehand/sk_liv.skb, which is kept on the first run, so it can run again. Writes out/sk_liv.skb and out/newpens.json {store: {number: kind of pen}}: 'LOO' for letters with small loops, 'ZIG' for letters written leg by leg"""
import sys,os,re,json,struct,shutil,importlib; WS=os.environ.get('WS','/home/claude/w'); sys.path[:0]=[WS+'/code','/home/claude/w/pua/newlines']; os.chdir(WS+'/code')
import numpy as np, pickle
from fontTools.ttLib import TTFont
from skb import *; from outl import read_skb; from store import unpack
import own,zig
O=WS+'/out/'; PRE=O+'prehand/'; W=pickle.load(open(O+'where.pkl','rb')); LOOPS={'thai','lao'}; PENS={}
KNOB={'Deva','Gujr','Orya','Newa','Shrd','Takr','Modi','Khoj','Mult','Gonm','Guru','Limb','Khmr','Osge','Tnsa','Vaii'}
def pts(ss): return np.array([v[:2] for q in ss for v in (densify(q.p,20) if len(q.p)>1 else q.p)],float)
def box(ss): p=pts(ss); return p[:,0].min(),p[:,1].min(),p[:,0].max(),p[:,1].max()
def right(P,lo=200,hi=440):
    """x of the right stem: the signs above a letter hang on it"""
    m=(P[:,1]>lo)&(P[:,1]<hi); return P[m,0].max() if m.any() else P[:,0].max()
def main():
    os.makedirs(PRE,exist_ok=True); src=PRE+'sk_liv.skb'
    if not os.path.exists(src): shutil.copy2(O+'sk_liv.skb',src)
    SK=read_skb(src); order=TTFont(O+'sub/liv.ttf',lazy=True).getGlyphOrder(); I={n:i for i,n in enumerate(order)}; out={}
    adv=lambda k: struct.unpack_from('<f',SK[k],12)[0]; seed=lambda k: struct.unpack_from('<I',SK[k],4)[0]; hs=lambda k: struct.unpack_from('<f',SK[k],8)[0]; old=lambda k: unpack(SK[k])[1]
    def put(k,ss,z=False,m=None,a=None):
        if z: ss=zig.split(ss)
        if z or m in LOOPS: PENS[k]='LOO' if m in LOOPS else 'ZIG'
        out[k]=pack(k,ss,adv(k) if a is None else a,hs(k),seed(k))
    for m in('thai','lao','bits'):
        M=importlib.import_module(m); A=getattr(M,'ALT',{}); own_=getattr(M,'OWN',{}); Z=getattr(M,'ZIG',())
        for ch,r in M.LET.items(): k=W[ord(ch)][1]; ss=parse(r); d=right(pts(old(k)))-right(pts(ss)); put(k,[q.map(lambda x,y:(x+d,y)) for q in ss],ch in Z,m)
        for ch,r in getattr(M,'SIGN',{}).items(): put(W[ord(ch)][1],parse(r),False,m)
        for n,r in own_.items(): k=I[n]; ss=parse(r); d=right(pts(old(k)))-right(pts(ss)); put(k,[q.map(lambda x,y:(x+d,y)) for q in ss],A.get(n) in Z,m)
        for n,ch in A.items():
            if n in own_: continue
            k=I[n]; b=W[ord(ch)][1]; B,C=box(old(b)),box(old(k))
            if ch in M.LET: ss=parse(M.LET[ch]); d=right(pts(old(k)))-right(pts(ss)); f=C[1]/B[1] if B[1]<-20 else 1; put(k,[q.map(lambda x,y:(x+d,y*f if y<0 else y)) for q in ss],ch in Z,m)
            else: s=(C[2]-C[0])/(B[2]-B[0]); put(k,[q.map(lambda x,y:(C[0]+(x-B[0])*s,C[1]+(y-B[1])*s)) for q in parse(M.SIGN[ch])],False,m)
        if m=='thai': k=W[0xe33][1]; ss=parse(M.LET['า']); d=right(pts(old(k)))-right(pts(ss)); put(k,[q.map(lambda x,y:(x+d,y)) for q in ss]+parse(M.RINGAA),False,m)
    # Khmer: រ has a flat beak, វ a shelf with a tick that stands up at its end
    FOOT='175,185 137,184 95,171 70,147 61,110 69,74 95,47 133,37 168,50 180,76 182,130 182,240 182,372'
    put(W[ord('រ')][1],parse(f'~{FOOT}! 108,486! 138,556! 268,556'),a=300); put(W[ord('វ')][1],parse(f'~{FOOT}! 92,486! 122,556! 262,556! 262,700'),a=340)
    for n in('uni179C17B6','uni179C17C5'):
        k=I[n]; ss=old(k); q=ss[0].p; i=next(j for j,p in enumerate(q) if p[0]>300 and p[1]<540 and j>40); d=0; put(k,parse(f'~{FOOT}! 92,486! 122,556! 262,556! 262,700')+[S([(262,556,1.)]+q[i-4:],0)]+ss[1:],a=adv(k))
    for c in range(0x7eb,0x7f4):      # a fourth larger, from the middle of their lower edge
        k=W[c][1]; ss=old(k); x0,y0,x1,y1=box(ss); m=(x0+x1)/2; yb=y0 if c!=0x7f2 else y1; put(k,[q.map(lambda x,y:(m+(x-m)*1.22,yb+(y-yb)*1.22)) if q.kind!=DOT else S([(m+(x-m)*1.22,yb+(y-yb)*1.22,r*1.15) for x,y,r in q.p],DOT,q.st,q.en,q.fl,q.ang) for q in ss])
    # knobs: a stroke of the store that swells at its end was a knob in print and a small loop or a dab of the pen in writing
    P=own.Part(0,'liv',[c for c,(n,_) in W.items() if n=='liv']); sc={i:P.seen.get(n) for i,n in enumerate(P.order)}; n=0; J={}
    for k in SK:
        if k in out: continue
        s=sc.get(k) or ('Deva' if k<len(order) and order[k].endswith(('deva','devaMAR','devaNEP')) or k in {W[c][1] for c in range(0x900,0x980) if W.get(c,('',))[0]=='liv'} else 'Gujr' if k<len(order) and order[k].endswith('gujr') else None)
        if s not in KNOB: continue
        ss=old(k); med=max(.9,float(np.median([p[2] for q in ss if q.kind==0 for p in q.p] or [1]))); D=[]
        for q in ss:
            if q.kind or q.fl&1 or len(q.p)<4: continue
            for rev in(False,True):
                e=q.p[::-1] if rev else q.p; d=0; w=[e[0][2]]; at=[e[0]]
                for a,b in zip(e,e[1:]):
                    d+=float(np.hypot(b[0]-a[0],b[1]-a[1]))
                    if d>45: break
                    w.append(b[2]); at.append(b)
                if np.mean(w)>1.42*med: x,y=np.mean([p[:2] for p in at],0); D.append((float(x),float(y),min(80,41*float(np.mean(w)))))
        if D:
            for q in ss:
                if q.kind==0: q.p=[(x,y,min(w,med*1.1) if any((x-a)**2+(y-b)**2<(r*1.7)**2 for a,b,r in D) else w) for x,y,w in q.p]
            put(k,ss+[S([d],DOT) for d in D]); n+=1; J[s]=J.get(s,0)+1
    print('written anew',len(out)-n,'knobs',n,J)
    SK.update(out); write_skb(O+'sk_liv.skb',list(SK.values())); json.dump({'liv':PENS},open(O+'newpens.json','w'))
if __name__=='__main__': main()
