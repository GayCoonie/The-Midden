"""pair4.py - a note by hand and the same text in print under every line, for scripts that a reader may not be able to read freely. The words are numbered. In some of them the print has another letter.
compare(key, part, seed) -> (picture, {number of a changed word: [word by hand, word in print]}, words)"""
import sys,os,json,random; sys.path[:0]=['/home/claude/par/blind','/home/claude/par/blind/r4','/home/claude/par/fam','/home/claude/w/code']
import numpy as np, notes4 as N4, setpar as S, nearest as NE
from PIL import Image,ImageDraw,ImageFont
from fontTools import unicodedata as UD
SS=2; LAB=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13*SS); _P={}
def letters(sc,rf):
    """the plain letters of a script as nearest.py compares them"""
    if sc not in _P:
        cs=[c for c in sorted(S.cm(rf)) if UD.script(chr(c))==sc and UD.category(chr(c))[0] in 'LMC']; B={}
        for c in cs:
            b=NE.mask(rf,chr(c),NE.Z)
            if b: B[c]=NE.prep(b)
        _P[sc]=(B,{c:NE.field(B[c][0]) for c in B},np.stack([NE.small(B[c][0]) for c in B]),list(B))
    return _P[sc]
def other(c,sc,rf,used,R):
    """a letter that looks somewhat like c in print but clearly isn't"""
    B,F,Z,L=letters(sc,rf)
    if c not in B: return None
    s=Z@NE.small(B[c][0]); o=[]
    for i in np.argsort(-s)[:40]:
        e=L[i]
        if e==c or UD.category(chr(e))!=UD.category(chr(c)) or e not in used and R.random()<.6: continue
        d=NE.dist(B[c][0],F[c],B[e][0],F[e])
        if d>=1.45: o.append((d,e))
        if len(o)>=9: break
    if not o: return None
    return R.choice(sorted(o)[:6])[1]
def height(W,p):
    f=S.font(p,200); h=[f.getbbox(w) for w in W]; return sum(b[3]-b[1] for b in h)/len(h)
def printed(text,rf):
    """the plain font that the pen paths of these letters were read from: the same kind of letter as in Fieldhand"""
    import pickle,collections; global WH
    if WH is None: WH=pickle.load(open('/home/claude/par/out/where.pkl','rb'))
    n=collections.Counter(WH[ord(c)][0] for c in text if ord(c) in WH and (UD.category(c)[0]=='L' or UD.category(c)=='Cn')).most_common(1); p=NE.SUB+n[0][0]+'.ttf' if n else rf
    L=[ord(c) for c in text if UD.category(c)[0] in 'LM' or UD.category(c)=='Cn']
    if any(UD.script(chr(c))=='Glag' for c in L): return '/usr/share/fonts/truetype/freefont/FreeSerif.ttf'      # Fieldhand writes the round kind
    return p if os.path.exists(p) and sum(c in S.cm(p) for c in L)>.95*len(L) else rf
WH=None
def compare(key,part=0,seed=0,size=46,width=1150,n=3,total=62):
    for total in(62,95,140):
        r=_compare(key,part,seed,size,width,n,total)
        if len(r[2])>=10: break
    return r
def _compare(key,part,seed,size,width,n,total):
    R=random.Random(f'{key}{part}{seed}'); q=N4.put(key,part,total); sc=N4.G[key]['script']; T=S.T[q]; text=T[2]; rtl=N4.rtl(sc); ff,f2=S.pick(q,'F'); rf,r2=S.pick(q,'R'); rf=r2=printed(text,rf)
    text=''.join(c if c in ' |' or ord(c) in S.JOINERS or (ord(c) in S.cm(ff) and ord(c) in S.cm(rf) and UD.category(c)[0]!='P') else ' ' for c in text)      # stops and signs that one of the two lacks are left out
    W=[p for w in text.split() for p in w.split('|') if p]; W=[w for w in W if any(UD.category(c)[0] in 'LN' or UD.category(c)=='Cn' for c in w)]; cl=lambda w: len(N4.clusters(w))
    if sum(map(cl,W))/len(W)<2.2: W=[''.join(W[i:i+3]) for i in range(0,len(W),3)]      # every letter by itself: three to a word
    W=[p for w in W for p in ([w] if cl(w)<=11 else [''.join(N4.clusters(w)[i:i+6]) for i in range(0,cl(w),6)])]
    k=height(W,ff)/height(W,rf); zf=round(size*SS); zr=round(size*k*SS); fa,fb,ra,rb=S.font(ff,zf),S.font(f2,zf),S.font(rf,zr),S.font(r2,zr); used={ord(c) for c in text}; pr=list(W); key_={}
    order=[i for i in range(len(W)) if len(W[i])>=2]; R.shuffle(order)
    for i in order:
        if len(key_)>=n: break
        w=W[i]; js=[j for j,c in enumerate(w) if (UD.category(c)[0]=='L' or UD.category(c)=='Cn') and ord(c) in S.cm(ff)]; R.shuffle(js)
        for j in js:
            e=other(ord(w[j]),sc,rf,used,R)
            if e is None: continue
            pr[i]=w[:j]+chr(e)+w[j+1:]; key_[i+1]=[w,pr[i],'%X>%X'%(ord(w[j]),e)]; break
    def seg(w,b):      # stops at the end come from the second file
        i=len(w)
        while i>0 and ord(w[i-1]) not in S.cm(b) and ord(w[i-1]) not in S.JOINERS: i-=1
        return w[:i],w[i:]
    def wid(w,a,b,base): u,v=seg(w,base); return (a.getlength(u) if u else 0)+(b.getlength(v) if v else 0)
    wf=[wid(w,fa,fb,ff) for w in W]; wr=[wid(w,ra,rb,rf) for w in pr]; gap=round(size*SS*.55); X=[]; lines=[[]]; x=0; lim=(width-70)*SS
    for i in range(len(W)):
        a=max(wf[i],wr[i],26*SS)
        if x and x+a>lim: lines.append([]); x=0
        lines[-1].append((i,x,a)); x+=a+gap
    up=lambda f,ws,base: max([-f.getbbox(seg(w,base)[0] or 'x',anchor='ls')[1] for w in ws]+[1]); dn=lambda f,ws,base: max([f.getbbox(seg(w,base)[0] or 'x',anchor='ls')[3] for w in ws]+[1]); u1,d1,u2,d2=up(fa,W,ff),dn(fa,W,ff),up(ra,pr,rf),dn(ra,pr,rf); step=18*SS+u1+d1+8*SS+u2+d2+26*SS; H=step*len(lines)+20*SS
    im=Image.new('L',(width*SS,H),255); D=ImageDraw.Draw(im)
    def word(w,x,y,a,b,base):
        u,v=seg(w,base); n=a.getlength(u) if u else 0; m=b.getlength(v) if v else 0
        if rtl: u and D.text((x+m,y),u,font=a,fill=0,anchor='ls'); v and D.text((x,y),v,font=b,fill=0,anchor='ls')
        else: u and D.text((x,y),u,font=a,fill=0,anchor='ls'); v and D.text((x+n,y),v,font=b,fill=0,anchor='ls')
    for r,L in enumerate(lines):
        y0=10*SS+r*step
        for i,x,a in L:
            X0=(35*SS+x) if not rtl else width*SS-35*SS-x-a; c=X0+a/2; D.text((c,y0+14*SS),str(i+1),font=LAB,fill=95,anchor='ms'); y1=y0+20*SS+u1; word(W[i],c-wf[i]/2,y1,fa,fb,ff); y2=y1+d1+8*SS+u2; word(pr[i],c-wr[i]/2,y2,ra,rb,rf)
        D.line((20*SS,y0+step-12*SS,(width-20)*SS,y0+step-12*SS),fill=205,width=SS)
    return im.resize((im.width//SS,im.height//SS),Image.LANCZOS),key_,W
if __name__=='__main__':
    for k in sys.argv[1:]:
        im,ky,W=compare(k); im.save(f'/home/claude/par/blind/r4/pr_{k}.png'); print(k,im.size,len(W),{a:v[2] for a,v in ky.items()})
