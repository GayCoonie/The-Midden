"""lgcfont.py STYLE - the hand-drawn heart of a face: Latin, Greek, Cyrillic, marks, punctuation, alternates, ornaments and their OpenType logic."""
import sys,json,subprocess,random,unicodedata,time,re
import numpy as np
from derive import *; from ttf import *; from outl import read_skb
from ucd import *
import cov, ins_face as IN, wode_extra as WE, ring_extra as RE
O='/home/claude/w/out/'
PR=dict(l.strip().split('=',1) for l in open('params.sh') if '=' in l and l[0]!='#'); PR={k:v.strip('"') for k,v in PR.items()}
def unpack(d):
    ns=struct.unpack_from('<H',d,18)[0]; adv=struct.unpack_from('<f',d,12)[0]; o=20; out=[]
    for _ in range(ns):
        k,s,e,fl,n,a=struct.unpack_from('<BBBBHf',d,o); o+=10; q=np.frombuffer(d,'<f4',3*n,o).reshape(-1,3); o+=12*n; out.append(S([tuple(map(float,p)) for p in q],k,s,e,fl,a))
    return adv,out
def gn(c):
    ch=chr(c) if isinstance(c,int) else c; c=ord(ch)
    return ch if ch.isascii() and ch.isalpha() else ('space' if c==32 else ('uni%04X'%c if c<0x10000 else 'u%05X'%c))
MONO={'W':600,'R':622}      # the width of a letter whose name says it is monospace
TUCK=80
def load_ext(F):
    """skeletons from open fonts for the rare letters nobody has drawn yet, brought to this face's proportions"""
    from fontTools.ttLib import TTFont
    kx,ky,side=(.82,.915,66) if F.st=='W' else (.82,.97,84); n=0
    for name in ('lgcx','lgcy','lgcz'):
        try: t=TTFont(O+f'sub/{name}.ttf',lazy=True)
        except Exception: continue
        sk=read_skb(O+f'sk_{name}.skb'); ids={g:i for i,g in enumerate(t.getGlyphOrder())}
        for c,g in t.getBestCmap().items():
            if F.glyph(c) is not None and F.cache[c].src!='skel': continue
            if ids[g] not in sk: continue
            adv,ss=unpack(sk[ids[g]]); mark=CAT[c] in('Mn','Me')
            if mark:
                X=[x for q in ss for x,_,_ in q.p]; Y=[y for q in ss for _,y,_ in q.p]
                if not X: continue
                cx=(min(X)+max(X))/2; cc=CCC.get(c,230)
                if cc in(233,234):   # an accent over or under two letters: its middle sits where the first letter ends
                    y0,y1=min(Y),max(Y); f=(lambda x,y:((x-cx)*kx*1.05,(y-y0)*ky+F.xh+96)) if cc==234 else (lambda x,y:((x-cx)*kx*1.05,(y-y1)*ky-88)); cls='dtop' if cc==234 else 'dbot'
                elif cc==230 or cc>230: y0=min(Y); f=lambda x,y:((x-cx)*kx*1.05+F.mc,(y-y0)*ky+F.xh+96); cls='top'
                elif cc in(220,202,218,222): y1=max(Y); f=lambda x,y:((x-cx)*kx*1.05+F.mc,(y-y1)*ky-88); cls='bot'
                else: f=lambda x,y:((x-cx)*kx*1.05+F.mc,y*ky); cls='mid'
                g2=Gl(0,T(ss,f),.62 if F.st=='W' else .55,src='skelmark'); g2.anc={'mark':(0,F.xh if cls=='dtop' else 0),'cls':cls} if cls[0]=='d' else {'mark':(F.mc,F.xh if cls=='top' else (0 if cls=='bot' else F.xh/2)),'cls':cls,'mtop':(F.mc,F.xh+F.mh),'mbot':(F.mc,-F.mh)}
            else:
                X=[x for q in ss for x,_,_ in q.p]      # as wide as what is drawn, plus the same margin on both sides; the width in the source font plays no part
                if not X: continue
                l,r=min(X),max(X); m=[x for q in ss for x,y,_ in q.p if -40<=y*ky<=F.xh+40]
                if CAT[c]=='Ll' and m and 'MONOSPACE' not in NAME[c]: l,r=min(l+TUCK/kx,min(m)),max(r-TUCK/kx,max(m))      # the loop or tail of a small letter may reach over its neighbour, as in f and j
                w=(r-l)*kx; a=int(w+2*side)
                if 'MONOSPACE' in NAME[c]: a=int(max(MONO[F.st],w+side))       # these letters exist to be equally wide
                dx=(a-w)/2-l*kx; g2=Gl(a,T(ss,lambda x,y:(x*kx+dx,y*ky)),1.0,src='skel')
            F.cache[c]=g2; n+=1
    # Fairfax HD letters: one fixed width per letter there, proportional here
    sk=read_skb(O+'sk_xfLet.skb'); kx=.88 if F.st=='W' else .95; ky=.97 if F.st=='W' else 1.02; sb=side
    for c,d in sk.items():
        if F.glyph(c) is not None and F.cache[c].src!='skel': continue
        adv,ss=unpack(d); X=[x for q in ss for x,_,_ in q.p]; Y=[y for q in ss for _,y,_ in q.p]
        if not X: continue
        if CAT[c] in('Mn','Me'):
            cx=(min(X)+max(X))/2; cc=CCC.get(c,230)
            if cc in(233,234): y0,y1=min(Y),max(Y); f=(lambda x,y:((x-cx)*kx,(y-y0)*ky+F.xh+96)) if cc==234 else (lambda x,y:((x-cx)*kx,(y-y1)*ky-88)); cls='dtop' if cc==234 else 'dbot'
            elif cc in(220,202,218,222,10): y1=max(Y); f=lambda x,y:((x-cx)*kx+F.mc,(y-y1)*ky-88); cls='bot'
            elif cc in(0,1,21): f=lambda x,y:((x-cx)*kx+F.mc,y*ky); cls='mid'
            else: y0=min(Y); f=lambda x,y:((x-cx)*kx+F.mc,(y-y0)*ky+F.xh+96); cls='top'
            g2=Gl(0,T(ss,f),.62 if F.st=='W' else .55,src='skelmark'); g2.anc={'mark':(0,F.xh if cls=='dtop' else 0),'cls':cls} if cls[0]=='d' else {'mark':(F.mc,F.xh if cls=='top' else (0 if cls=='bot' else F.xh/2)),'cls':cls,'mtop':(F.mc,F.xh+F.mh),'mbot':(F.mc,-F.mh)}
        else: x0=min(X); g2=Gl(int((max(X)-x0)*kx+2*sb),T(ss,lambda x,y:((x-x0)*kx+sb,y*ky)),1.0,src='skel')
        F.cache[c]=g2; n+=1
    # let compositions that failed before find their bases now
    for c in GRAPHIC:
        if F.cache.get(c,0) is None: 
            del F.cache[c]
    # the corrected signs, and everything made out of another sign, once more now that every base is there
    for c in list(F.cache):
        g=F.cache[c]
        if c in F.fix or (g is not None and g.src in('derived','composed')): del F.cache[c]
    return n
LGCBLK=set(cov.B)-{'Dingbats','Mathematical Operators','Arrows','Halfwidth and Fullwidth Forms'}
def tail_point(g):
    best=None
    for i,q in enumerate(g.s):
        if q.kind!=STROKE or q.fl&CLOSED or len(q.p)<2: continue
        x,y,_=q.p[-1]; score=x-abs(y-50)*1.4
        if best is None or score>best[0]: best=(score,i)
    return best[1] if best else None
def final(F,ch):
    g=F.glyph(ord(ch)).copy(); i=tail_point(g)
    if F.st=='R' and ch in 'bops\u00fe':
            x1=F.box(g)[2]-F.nx; P=[(x1-84,84),(x1-30,2),(x1+56,-48),(x1+150,-36),(x1+216,44),(x1+196,142),(x1+120,170),(x1+76,118)]
            g.s.insert(0,S(crom([(x,y,.94-.03*k,False) for k,(x,y) in enumerate(P)]),STROKE,4,0,NOLIM)); g.adv+=196; return g
    if i is None: return None
    q=g.s[i]; ex,ey,w=q.p[-1]
    if F.st=='R':
        if ey<-40: P=[(ex-70,ey-34),(ex-190,ey-18),(ex-262,ey+80),(ex-206,ey+166),(ex-126,ey+128)]; add=60
        else: P=[(ex+46,ey-46),(ex+150,ey-84),(ex+268,ey-44),(ex+322,ey+66),(ex+280,ey+168),(ex+190,ey+176),(ex+150,ey+116)]; add=250
        n=len(q.p); cut=6 if n>8 else 1; back=q.p[-min(n,cut+1)]; c=crom([(*back[:2],1.0,False),(ex,ey,1.0,False)]+[(a,b,1.0-.05*k,False) for k,(a,b) in enumerate(P)])
        keep=q.p[:-min(n,cut+1)] or []; q.p=keep+c; q.en=0; g.adv+=add
    else:
        P=[(ex,ey,8),(ex+44,ey-30,7.5),(ex+120,ey-36,6.5),(ex+206,ey+8,5),(ex+262,ey+96,3.6),(ex+250,ey+170,2.4),(ex+206,ey+176,1.2)] if ey>-60 else [(ex,ey,7),(ex-70,ey-26,6.5),(ex-150,ey+6,5),(ex-190,ey+76,3.4),(ex-150,ey+116,1.4)]
        P=[(ex-14,ey-10,.8),(ex+50,ey-44,.85),(ex+140,ey-54,.85),(ex+222,ey-10,.8),(ex+252,ey+70,.7)] if ey>-60 else [(ex+10,ey+6,.8),(ex-60,ey-30,.85),(ex-150,ey-16,.8),(ex-190,ey+50,.7)]      # a turn of the same pen, no hairline
        g.s.append(S(crom([(*p,False) for p in P]),STROKE,0,2,NOLIM)); g.adv+=130 if ey>-60 else 20
    return g
def swash(F,ch):
    g=F.glyph(ord(ch)).copy(); g.adv+=0; b=F.box(g); x0=b[0]+F.nx
    P=[(x0+30,90),(x0-30,-30),(x0+40,-120),(x0+190,-150),(x0+330,-96),(x0+380,10-20)]
    q=S(crom([(x,y,1.0,False) for x,y in P]),STROKE,0,0,NOLIM); g.s.insert(0,q); return g
def paws(g,small=1.0):
    h=g.copy(); out=[]
    for q in h.s:
        if q.kind==DOT and q.p[0][2]>30:
            x,y,r=q.p[0]; r*=1.22*small
            for a,b,k in RE.PAW: out.append(S([(x+a*r,y+b*r,r*k)],DOT,0,0,PLAIN))
        else: out.append(q)
    h.s=out; return h
def nl(rec):
    ss=parse(rec)
    for q in ss: q.fl|=NOLIM
    return ss
def give(F):
    """rare letters that nobody has drawn yet get the habits of this hand"""
    for c,g in F.cache.items():
        if g is None or g.src not in('skel','skelmark') or CAT[c][0] not in 'LMN': continue
        Y=[p[1] for q in g.s for p in q.p]; X=[p[0] for q in g.s for p in q.p]; u=min(1,max(.45,max(max(Y)-min(Y),max(X)-min(X))/470)) if X else 1; g.s=IN.scribe(g.s,c,u); g.adv+=16 if g.src=='skel' else 0
def build(st,fam):
    t0=time.time(); F=cov.FW if st=='W' else cov.FR; F.cache={}; nx=load_ext(F); give(F); print(st,'borrowed skeletons',nx,round(time.time()-t0,1),flush=True)
    G={}; UNI={}   # name -> (Gl, run class), code point -> name
    skip=set(proc_cps())
    for c in GRAPHIC:
        if c in skip: continue
        ok=block(c) in LGCBLK or c in F.cache or c in F.fix or chr(c) in F.A
        if not ok and not (block(c) in('Dingbats','Mathematical Operators','Halfwidth and Fullwidth Forms','Combining Diacritical Marks for Symbols','CJK Symbols and Punctuation') ): continue
        g=F.glyph(c)
        if g is None: continue
        n=gn(c); G[n]=(g,'LGX' if g.src.startswith('skel') or (g.src=='composed' and any(not q.fl&NOLIM for q in g.s if q.kind==STROKE)) else 'LAT'); UNI[c]=n
    print('encoded',len(UNI),flush=True)
    for c,t,k in ((0x2A74,'::=',-20),(0x2A75,'==',-30),(0x2A76,'===',-30)): g=F.run([ord(x) for x in t],1,0,k); g.src='derived'; G[gn(c)]=(g,'LAT'); UNI[c]=gn(c)
    G['uniFFFD']=(Gl(900,nl("[f]450,790! 870,350! 450,-90! 30,350!; [x]~310,440,34 340,560,38 450,600,40 560,540,42 540,430,42 460,360,40 450,270,36; [x]o 450,150,46")),'LAT'); UNI[0xFFFD]='uniFFFD'
    for c in (0x11D45,0x11D97): G[gn(c)]=(cov.corefix.tiny('plus','bot')(F),'LAT'); UNI[c]=gn(c)
    if 0x2044 not in UNI:
        g=F.glyph(0x2f).copy(); g.s=T(g.s,lambda x,y:(x-g.adv*.18,y)); g.adv*=.64; g.src='derived'; G['uni2044']=(g,'LAT'); UNI[0x2044]='uni2044'
    low='abcdefghijklmnopqrstuvwxyz'; up=low.upper(); dig='0123456789'
    ALT={}
    for c,(d,r) in {0x1D1F7:('2',(.52,-50,1.08,130)),0x1D1F8:('4',(.70,120,1.12,300)),0x1D1F9:('5',(.55,620,1.12,790)),0x1D1FA:('6',(.45,600,1.08,790)),0x1D1FB:('7',(.10,260,.86,420)),0x1D1FC:('9',(-.06,-60,.60,130)),0x1D1FD:('5',(-.06,-60,.55,130)),0x1D1FE:('7',(.05,60,.75,220))}.items():
        g=F.glyph(ord(d)).copy(); w=g.adv; g.s+=nl('[w.7]%d,%d %d,%d'%(r[0]*w,r[1],r[2]*w,r[3])); g.src='derived'; G[gn(c)]=(g,'LAT'); UNI[c]=gn(c)
    cyc=[c for c in low+up+dig+".,;:!?&-'\""]+(list('þðȝæœßſꝛ⁊')); amp=7 if st=='W' else 9
    G['i.trk']=(F.glyph(ord('i')).copy(),'LAT')
    for c in cyc:
        for v in (2,3): G[gn(c)+'.v%d'%v]=(jitter(F.glyph(ord(c)),ord(c)*31+v,amp),'LAT')
    for c in low+('þðæȝœ' if st=='W' else 'þðæœ'):
        U=c.upper(); G[gn(c)+'.sc']=(F.scaled(F.glyph(ord(U)),F.xh/F.cap*1.04,hs=.92,kx=.84),'LAT')
    FIN=[c for c in low]+['þ','ð']
    for c in FIN:
        g=final(F,c)
        if g: G[gn(c)+'.fin']=(g,'LAT'); ALT.setdefault('fin',[]).append(c)
    tw=max(F.A[d][0] for d in dig); 
    for d in dig:
        g=F.glyph(ord(d)); dx=(tw-g.adv)/2; G[gn(d)+'.tf']=(Gl(tw,T(g.s,lambda x,y:(x+dx,y)),src='derived'),'LAT')
        for sfx,k,dy in (('sups',.60,F.asc-F.cap*.62),('sinf',.60,-150),('numr',.54,F.cap*.46),('dnom',.54,-6)): G[gn(d)+'.'+sfx]=(F.scaled(g,k,0,dy),'LAT')
    if st=='W':
        for c in up+'ÞÐȜÆ': G[gn(c)+'.lomb']=(IN.dotted(F,c),'LAT')
        for n,b,a,r,_ in IN.ALT: G[n.replace('ampersand','uni0026')]=(Gl(a+16,IN.scribe([S([(x+9,y,w) for x,y,w in q.p],q.kind,q.st,q.en,q.fl|NOLIM,q.ang) for q in parse(r)],ord(b)*7)),'LAT')
        for d,g in IN.figures(F).items(): G[gn(d)+'.os']=(g,'LAT')
        G['uni0030.zero']=(F.glyph(48).copy(),'LAT'); G['uni0030.zero'][0].s+=nl("[w.5]170,250 300,470")
        sm={'e':0x364,'t':0x36d,'u':0x367,'d':0x369,'a':0x363,'c':0x368}
        def sup(b,m,nm):
            g=F.glyph(ord(b)).copy(); mk=F.glyph(sm[m]); X=[x for q in mk.s for x,_,_ in q.p]; Y=[y for q in mk.s for _,y,_ in q.p]; bx=F.box(g)
            left={'þ':230,'w':(bx[0]+bx[2])/2-40,'q':(bx[0]+bx[2])/2-90}[b]; dy=F.xh+(92 if b!='q' else 86)-min(Y); dx=left-min(X); g.s=g.s+T(mk.s,lambda x,y:(x+dx,y+dy)); g.src='derived'; G[nm]=(g,'LAT')
        sup('þ','e','thorn_e'); sup('þ','t','thorn_t'); sup('þ','u','thorn_u'); sup('w','t','w_t'); sup('q','d','q_d')
        LG={'f_f':('ff',-62),'f_i':('fı',-40),'f_l':('fl',-40),'f_f_i':('ffı',-52),'f_f_l':('ffl',-50),'f_t':('ft',-40),'t_t':('tt',-38),'s_t':('st',-30),'c_t':('ct',-46),'c_h':('ch',-44),'c_k':('ck',-44),'t_z':('tz',-34),'longs_t':('ſt',-34),'longs_longs':('ſſ',-52),'longs_i':('ſı',-34)}
        for n,(s,gap) in LG.items():
            g=F.run([ord(c) for c in s],1,0,gap); g.src='derived'
            for q in g.s: q.fl|=NOLIM
            if n in('c_t','s_t'):      # the pen goes on from the head of the first letter to the top of the t
                P=[(x,y) for q in g.s if q.kind==STROKE for x,y,_ in q.p]; tx,ty=max((p for p in P if p[0]>g.adv*.5),key=lambda p:p[1]); hx,hy=max((p for p in P if p[0]<g.adv*.5 and p[1]>330),key=lambda p:p[0])
                g.s+=nl("[w.62]~%d,%d %d,%d %d,%d %d,%d"%(hx,hy,hx+34,ty+36,(hx+tx)/2+24,ty+96,tx,ty))
            G[n]=(g,'LAT')
        ORN=WE.ORN
    else:
        for c in low+up+dig: pass
        for c in 'AFHIKMNPQRTXY': G[c+'.swsh']=(swash(F,c),'LAT')
        PAWS=[ord(c) for c in "ij.,;:!?…·¡¿÷"]+[c for c in UNI if any(q.kind==DOT and q.p[0][2]>30 for q in G[UNI[c]][0].s) and block(c) in('Latin-1 Supplement','Latin Extended-A','Latin Extended Additional','Cyrillic') and c not in(0xa1,0xb7,0xbf,0xf7)]
        PAWS=list(dict.fromkeys(PAWS))
        for c in PAWS: G[UNI[c]+'.paw']=(paws(G[UNI[c]][0]),G[UNI[c]][1])
        ALT['paw']=PAWS
        G['uni0030.zero']=(Gl(496,F.glyph(48).copy().s+[S([(248,350,46)],DOT)]),'LAT')
        LG={'f_f':('ff',-34),'f_i':('fı',-30),'f_l':('fl',-26),'f_f_i':('ffı',-34),'t_t':('tt',-40)}
        for n,(s,gap) in LG.items():
            g=F.run([ord(c) for c in s],1,0,gap); G[n]=(g,'LAT')
            for q in g.s: q.fl|=NOLIM
        for k,(a,r) in RE.FACE.items(): G['face_'+k]=(Gl(a,nl(r)),'LAT')
        G['o_o.coon']=(Gl(RE.OO[0],nl(RE.OO[1])),'LAT'); ORN=RE.ORN
    pua=0x10FF80      # E000 is Tengwar in every other font
    for k,(a,r) in ORN.items(): G['orn.'+k]=(Gl(a,nl(r)),'LAT'); UNI[pua]='orn.'+k; pua+=1
    # ink
    names=list(G); out={}
    for cls in ('LAT','LGX','BRM'):
        ks=[i for i,n in enumerate(names) if G[n][1]==cls]
        if not ks: continue
        recs=[pack(i,[S(densify(q.p,24) if q.kind in(STROKE,) and len(q.p)<4 else q.p,q.kind,q.st,q.en,q.fl,q.ang) for q in G[names[i]][0].s],G[names[i]][0].adv,G[names[i]][0].hs,seed=(hash_(names[i])),fine=1 if cls!='LGX' else 0) for i in ks]
        par=PR['LAT'+st]+(' THORN=1.0' if cls=='BRM' else '') if cls!='LGX' else PR['LGX'+st]
        out.update(run(st,recs,par,'/tmp/lgc'+st))
    print('inked',len(out),round(time.time()-t0,1),flush=True)
    return F,G,UNI,ALT,names,out,ORN
def hash_(s):
    h=2166136261
    for c in s.encode(): h=((h^c)*16777619)&0xffffffff
    return h
def proc_cps():
    import proc
    L=[c for c in GRAPHIC if block(c) in('Box Drawing','Block Elements','Braille Patterns','Archaic Cuneiform Numerals') or c in proc.SELECT or re.match(r'(SEPARATED )?BLOCK (QUADRANT|SEXTANT|OCTANT)-',NAME[c])]
    return L
if __name__=='__main__':
    import pickle
    st=sys.argv[1]; F,G,UNI,ALT,names,out,ORN=build(st,'')
    pickle.dump({'G':{n:(g.adv,g.anc if g.anc else dict(F.anchors(g)) if g.s and 'mark' not in g.src else g.anc,g.src,c) for n,(g,c) in G.items()},'UNI':UNI,'ALT':ALT,'names':names,'orn':list(ORN)},open(O+f'lgc_{st}.pkl','wb'))
    import shutil
    # keep the traced outlines beside it
    with open(O+f'{st}_lgc.pkl','wb') as f: pickle.dump({names[k]:(g.adv,g.ends,g.on,g.x,g.y,g.dx,g.dy) for k,g in out.items()},f)
    print('saved',len(names))
