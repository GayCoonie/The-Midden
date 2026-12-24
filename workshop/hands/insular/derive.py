"""derive.py - builds the wider Latin, Greek and Cyrillic repertoire out of the hand-drawn parts of one face."""
import re, math, copy, random, unicodedata
from skb import *
from ucd import NAME,CAT,DEC,CCC,GRAPHIC,GSET,block
MK={0x300:'grave',0x301:'acute',0x302:'circ',0x303:'tilde',0x304:'macron',0x306:'breve',0x307:'dot',0x308:'dier',0x309:'hook',0x30a:'ring',0x30b:'dacute',0x30c:'caron',0x30d:'vline',0x30e:'dvline',0x30f:'dgrave',0x310:'candra',0x311:'ibreve',0x312:'tcomma',0x313:'comma',0x314:'rcomma',0x315:'commar',0x31b:'horn',0x323:'dotb',0x324:'dierb',0x325:'ringb',0x326:'commab',0x327:'cedilla',0x328:'ogonek',0x329:'vlineb',0x32a:'bridge',0x32c:'caronb',0x32d:'circb',0x32e:'breveb',0x32f:'ibreveb',0x330:'tildeb',0x331:'macronb',0x333:'dmacronb',0x335:'sstroke',0x336:'lstroke',0x337:'ssol',0x338:'lsol',0x340:'grave',0x341:'acute',0x342:'peri',0x343:'comma',0x345:'iota',0x483:'titlo'}
ABOVE=set('grave acute circ tilde macron breve dot dier hook ring dacute caron vline dvline dgrave candra ibreve tcomma comma rcomma peri titlo'.split())
BELOW=set('dotb dierb ringb commab cedilla ogonek vlineb bridge caronb circb breveb ibreveb tildeb macronb dmacronb iota'.split())
class Gl:
    __slots__=('adv','s','hs','anc','src')
    def __init__(g,adv,s,hs=1.0,anc=None,src='drawn'): g.adv=adv; g.s=s; g.hs=hs; g.anc=anc or {}; g.src=src
    def copy(g): return Gl(g.adv,[S(list(q.p),q.kind,q.st,q.en,q.fl,q.ang) for q in g.s],g.hs,dict(g.anc),g.src)
def T(ss,f,ws=1.0,flip=False):
    out=[]
    for q in ss:
        p=[(*f(x,y),w*(ws if q.kind in(DOT,CUT,HAIR) else 1)) for x,y,w in q.p]
        if flip: p=p[::-1]
        out.append(S(p,q.kind,q.en if flip else q.st,q.st if flip else q.en,q.fl,q.ang))
    return out
class Face:
    def __init__(F,A,M,style):
        F.A=A; F.M=M; F.st=style; F.cache={}; F.fix={}
        if style=='W': F.xh,F.cap,F.asc,F.desc,F.nx,F.ny,F.mh,F.mc=500,700,760,-226,44,37,168,-175
        else: F.xh,F.cap,F.asc,F.desc,F.nx,F.ny,F.mh,F.mc=520,700,742,-236,66,66,188,-230
        F.marks={k:parse(v) for k,v in M.items()}
        for v in F.marks.values():
            for q in v: q.fl|=NOLIM
    # ---- geometry helpers
    def box(F,g):
        X=[];Y=[]
        for q in g.s:
            k=q.kind==DOT; e=q.p[0][2] if k else 0
            ex=e if k else F.nx*g.hs*(.9 if q.fl&THIN else 1); ey=e if k else F.ny*g.hs
            for x,y,w in q.p: X+= [x-ex,x+ex]; Y+=[y-ey,y+ey]
        return (min(X),min(Y),max(X),max(Y)) if X else (0,0,g.adv,0)
    def anchors(F,g):
        if g.anc: return g.anc
        x0,y0,x1,y1=F.box(g); 
        top=[x for q in g.s for x,y,w in q.p if y>y1-0.42*(y1-y0)]; bot=[x for q in g.s for x,y,w in q.p if y<y0+0.30*(y1-y0)]
        xt=(min(top)+max(top))/2 if top else (x0+x1)/2; xc=(x0+x1)/2
        g.anc={'top':(0.35*xt+0.65*xc,y1),'bot':(xc,min(y0,8)),'mid':(xc,(max(y0,0)+min(y1,F.cap))/2),'right':(x1,y1),'x0':x0,'x1':x1}
        return g.anc
    def rec(F,ch):
        a,r=F.A[ch]; ss=parse(r)
        for q in ss:
            if q.kind in (STROKE,): q.fl|=NOLIM
        return Gl(a,ss)
    # ---- main entry
    def glyph(F,cp):
        if cp in F.cache: return F.cache[cp]
        F.cache[cp]=None
        g=F._glyph(cp); F.cache[cp]=g; return g
    def _glyph(F,cp):
        ch=chr(cp)
        if cp in F.fix: return F.fix[cp](F)
        if ch in F.A: return F.rec(ch)
        nm=NAME.get(cp,''); d=DEC.get(cp,'')
        if CAT.get(cp)=='Zs': return Gl({0x2000:500,0x2001:1000,0x2002:500,0x2003:1000,0x2004:333,0x2005:250,0x2006:167,0x2007:F.A['0'][0],0x2008:F.A['.'][0],0x2009:160,0x200a:90,0x202f:120,0x205f:222,0x3000:1000,0x1680:0}.get(cp,F.A[' '][0]),[],src='space') if cp!=0x1680 else None
        if cp in MK: return F.markglyph(MK[cp])
        for f in (F.canon,F.compat,F.byname):
            g=f(cp,ch,nm,d)
            if g is not None: return g
        return None
    def markglyph(F,k):
        g=Gl(0,T(F.marks[k],lambda x,y:(x+F.mc,y+(F.xh if k in ABOVE or k in('horn','commar') else (F.xh/2 if k in('sstroke','lstroke','ssol','lsol') else 0)))),src='mark')
        g.anc={'mark':(F.mc,F.xh if k in ABOVE or k in('horn','commar') else (F.xh/2 if k in('sstroke','lstroke','ssol','lsol') else 0)),'cls':'top' if k in ABOVE else ('bot' if k in BELOW else ('right' if k in('horn','commar') else 'mid')),'mtop':(F.mc,F.xh+F.mh),'mbot':(F.mc,-F.mh)}
        return g
    def compose(F,base,marks,cp=0,nm=''):
        g=base.copy(); a=dict(F.anchors(base)); top=a['top'][1]; bot=a['bot'][1]; tx=a['top'][0]; bx=a['bot'][0]
        ab=[m for m in marks if m in ABOVE]; 
        greekcap='GREEK CAPITAL' in nm and not any(m in('dier','macron','breve') for m in ab)
        if greekcap and ab:
            sh=0; X=a['x0']-F.nx*1.2; w=0
            ss=[]
            for i,m in enumerate(ab):
                ss+=T(F.marks[m],lambda x,y,i=i,n=len(ab):(X+(x*.8)+(i-(n-1)/2)*F.nx*1.9*(m!='peri'),F.cap-230+y*.95+(70 if m=='peri' else 0)))
            lo=min(x for q in ss for x,_,_ in q.p)-F.nx*.7; sh=max(0,20-lo)
            g.s=T(g.s,lambda x,y:(x+sh,y))+T(ss,lambda x,y:(x+sh,y)); g.adv+=sh; tx+=sh; bx+=sh; ab=[]
        i=0
        while i<len(ab):
            m=ab[i]
            if m in('comma','rcomma') and i+1<len(ab) and ab[i+1] in('grave','acute'):
                k=F.nx*1.25; g.s+=T(F.marks[m],lambda x,y:(x+tx-k,y+top))+T(F.marks[ab[i+1]],lambda x,y:(x+tx+k*.8,y+top)); top+=F.mh; i+=2; continue
            if m=='dier' and i+1<len(ab) and ab[i+1] in('grave','acute') and 'GREEK' in nm:
                g.s+=T(F.marks['dier'],lambda x,y:(tx+x*1.35,y+top))+T(F.marks[ab[i+1]],lambda x,y:(x+tx,y+top+14)); top+=F.mh; i+=2; continue
            g.s+=T(F.marks[m],lambda x,y:(x+tx,y+top)); top+=F.mh*(.92 if m not in('macron','dot','dier') else .74); i+=1
        for m in marks:
            if m in BELOW:
                if m in('ogonek',): xx,yy=F.hookat(g) if hasattr(F,'hookat') else (a['x1']-F.nx*1.35,max(0,bot) if bot>-60 else 0); g.s+=T(F.marks[m],lambda x,y:(x+xx,y+yy))
                elif m=='cedilla': g.s+=T(F.marks[m],lambda x,y:(x+bx,y+max(bot,-10)))
                elif m=='iota' and bot<-60 and hasattr(F,'stemx'): g.s+=T(F.marks[m],lambda x,y:(x+a['x0']+F.nx*1.2,y+8))      # beside the tail of eta, under its first leg
                else: g.s+=T(F.marks[m],lambda x,y:(x+bx,y+bot)); bot-=F.mh
            elif m=='horn': g.s+=T(F.marks[m],lambda x,y:(x+a['right'][0]-F.nx*.6,y+a['right'][1]-F.ny)); g.adv+=int(F.nx*.7)
            elif m=='commar': g.s+=T(F.marks[m],lambda x,y:(x+a['right'][0]-20,y+a['right'][1]-60)); g.adv+=int(F.nx*1.2)
            elif m in('sstroke','lstroke','ssol','lsol'): mx,my=a['mid']; g.s+=T(F.marks[m],lambda x,y:(x+mx,y+my))
        for q in g.s: q.fl|=NOLIM if q.kind==STROKE else 0
        g.anc={**a,'top':(tx,top),'bot':(bx,bot)}; g.src='composed'; return g
    def canon(F,cp,ch,nm,d):
        if not d or d[0]=='<': return None
        n=unicodedata.normalize('NFD',ch) if cp<0x1df00 else ''.join(chr(int(x,16)) for x in d.split())
        if len(n)<1 or n==ch: 
            n=''.join(chr(int(x,16)) for x in d.split())
        b=ord(n[0]); ms=[ord(c) for c in n[1:]]
        if any(m not in MK for m in ms): return None
        keys=[MK[m] for m in ms]
        if cp in(0x10f,0x13e,0x165,0x13d): keys=['commar']
        if cp in(0x122,0x136,0x137,0x13b,0x13c,0x145,0x146,0x156,0x157): keys=['commab']
        if cp==0x123: keys=['tcomma']
        if any(k in ABOVE for k in keys): b={0x69:0x131,0x6a:0x237,0x456:0x131,0x458:0x237}.get(b,b)
        g=F.glyph(b)
        if g is None: return None
        if not keys: return g.copy()
        if g.src=='mark':
            r=g.copy(); r.s=r.s+T(F.marks[keys[0]],lambda x,y:(x+F.mc,y+F.xh+(F.mh*.8 if keys[0] in ABOVE else 0))); return r
        return F.compose(g,keys,cp,nm)
    # ---- compatibility forms
    def scaled(F,g,k,dx=0,dy=0,hs=None,kx=None):
        kx=kx or k; r=Gl(int(g.adv*kx),T(g.s,lambda x,y:(x*kx+dx,y*k+dy),k),(hs or (0.36+0.64*k))*g.hs,src='derived'); return r
    def run(F,cps,k=1.0,dy=0,gap=0,hs=None):
        x=0; out=[]; H=1
        for c in cps:
            g=F.glyph(c)
            if g is None: return None
            r=F.scaled(g,k,x,dy,hs) if (k!=1 or dy) else Gl(g.adv,T(g.s,lambda a,b,x=x:(a+x,b)),g.hs)
            out+=r.s; H=r.hs; x+=g.adv*k+gap
        return Gl(int(x),out,H,src='derived')
    def ring(F,rx,ry,cx,cy,w=.55): 
        p=[(cx+rx*math.cos(t*math.pi/18+1.9),cy+ry*math.sin(t*math.pi/18+1.9),w) for t in range(36)]
        return S(p,STROKE,0,0,CLOSED|NOLIM|PLAIN if F.st=='W' else CLOSED|NOLIM)
    def compat(F,cp,ch,nm,d):
        if not d or d[0]!='<': return None
        tag,seq=d[1:].split('>'); cps=[int(x,16) for x in seq.split()]
        if tag=='super':
            g=F.run(cps,.60,F.cap*.60 if CAT.get(cps[0],'')[:1]!='N' or True else 0)
            if g is None: return None
            g2=F.run(cps,.60,F.asc-F.cap*.62); return g2
        if tag=='sub': return F.run(cps,.60,-150)
        if tag=='wide':
            g=F.glyph(cps[0]); 
            if g is None or g.src=='space': return Gl(1000,[],src='space') if g is not None else None
            if block(cps[0]) not in('Basic Latin','Latin-1 Supplement','Currency Symbols'): return None
            r=g.copy(); dx=(1000-g.adv)/2; r.s=T(r.s,lambda x,y:(x+dx,y)); r.adv=1000; return r
        if tag=='circle' and 'NEGATIVE' not in nm and 'IDEOGRAPH' not in nm and 'HANGUL' not in nm and 'KATAKANA' not in nm:
            return F.enclosed(cps,'ring')
        if tag=='fraction':
            n=[c for c in cps]; i=n.index(0x2044) if 0x2044 in n else -1
            if i<0: return None
            a=F.run(n[:i],.54,F.cap*.46); b=F.run(n[i+1:],.54,-6) if n[i+1:] else Gl(0,[])
            if a is None or b is None: return None
            sl=parse("[n t]0,0 210,%d"%F.cap)
            x1=a.adv+20; x2=x1+110+ (30 if F.st=='R' else 0)
            return Gl(int(x2+b.adv+20),T(a.s,lambda x,y:(x+16,y))+T(sl,lambda x,y:(x+x1-70,y))+T(b.s,lambda x,y:(x+x2,y)),a.hs,src='derived')
        if tag=='font':
            m=re.match(r'MATHEMATICAL (BOLD ITALIC|BOLD|ITALIC|FRAKTUR|BOLD FRAKTUR)( .*)',nm)
            if not m or re.match(r'MATHEMATICAL BOLD (SCRIPT|FRAKTUR)',nm) and F.st=='R' or 'SCRIPT' in nm: return None
            g=F.glyph(cps[0]); sty=m[1]
            if g is None: return None
            if sty=='FRAKTUR' or 'BOLD FRAKTUR' in nm:
                if F.st!='W': return None
                return Gl(g.adv,g.s,1.24 if 'BOLD' in nm else 1.0,src='derived')
            sl=.21 if 'ITALIC' in sty else 0; k=1.05 if 'BOLD' in sty else 1
            return Gl(int(g.adv*k),T(g.s,lambda x,y:(x*k+y*sl-sl*F.xh*.5,y)),(1.22 if 'BOLD' in sty else .84)*g.hs,src='derived')
        if tag in('compat','noBreak'):
            if any(block(c) in('CJK Unified Ideographs','Hangul Jamo','Arabic','Hebrew','Thai','Lao','Tibetan','Katakana') for c in cps): return None
            if cps[0]==0x20 and len(cps)>1 and all(c in MK for c in cps[1:]):
                ks=[MK[c] for c in cps[1:]]; w=300 if F.st=='W' else 380; g=Gl(w,[]); g.anc={'top':(w/2,F.xh-20),'bot':(w/2,0),'mid':(w/2,F.xh/2),'right':(w/2,F.xh),'x0':w/2-60,'x1':w/2+60}; r=F.compose(g,ks,cp,''); r.adv=w; return r
            if nm.startswith('PARENTHESIZED'): 
                g=F.run(cps[1:-1],.66,F.cap*.10)
                if g is None: return None
                pl=parse("[n w.62]~96,%d 20,%d 0,%d 20,%d 96,%d"%(F.asc,F.cap*.68,F.cap*.36,F.cap*.04,-120)); w=F.nx*1.1
                pr=T(pl,lambda x,y:(-x,y)); return Gl(int(g.adv+w*2+120),T(pl,lambda x,y:(x+w,y))+T(g.s,lambda x,y:(x+w+60,y))+T(pr,lambda x,y:(x+g.adv+w+120,y)),g.hs,src='derived')
            if nm.startswith('ROMAN NUMERAL') or nm.startswith('SMALL ROMAN'): return F.run(cps,1,0,-int(F.nx*.5) if len(cps)>1 else 0)
            if nm.startswith('SQUARE'): return None
            return F.run(cps)
        return None
    def enclosed(F,cps,how):
        L=len(cps); r=430; cy=F.cap*.5; g=F.run(cps,{1:.72,2:.56}.get(L,.44),0)
        if g is None: return None
        k={1:.72,2:.56}.get(L,.44); 
        if L==1 and F.box(F.glyph(cps[0]))[2]-F.box(F.glyph(cps[0]))[0]>470: g=F.run(cps,.56,0); k=.56
        x0,y0,x1,y1=F.box(g); dx=480-(x0+x1)/2; dy=cy-(y0+y1)/2; body=T(g.s,lambda x,y:(x+dx,y+dy))
        if how=='ring': return Gl(960,[F.ring(r-10,r-10,480,cy)]+body,g.hs,src='derived')
        if how=='box':
            q=r-24; e=[(480-q,cy+q),(480+q,cy+q),(480+q,cy-q),(480-q,cy-q)]
            return Gl(960,[S([(x,y,.55) for x,y in densify([(a[0],a[1],1) for a in e+[e[0]]],40) for x,y in [(x,y)]] if False else [(x,y,.55) for x,y,_ in densify([(a[0],a[1],1) for a in e+[e[0]]],40)],STROKE,0,0,NOLIM|PLAIN|(CLOSED if F.st=='R' else 0))]+body,g.hs,src='derived')
        n=48; w=(21 if F.st=='W' else 27)*(1 if L==1 else .8)
        if how=='disc': pts=[(480+r*math.cos(-t*2*math.pi/n),cy+r*math.sin(-t*2*math.pi/n),1) for t in range(n)]
        elif how=='tile': q=r-6; pts=[(480-q,cy-q,1),(480-q,cy+q,1),(480+q,cy+q,1),(480+q,cy-q,1)]
        else: # rounded tile
            q=r-6; c=110; pts=[]
            for (ax,ay,s) in ((-1,1,180),(1,1,90),(1,-1,0),(-1,-1,270)):
                for i in range(7): t=math.radians(s-15*i); pts.append((480+ax*(q-c)+c*math.cos(t),cy+ay*(q-c)+c*math.sin(t),1))
        cut=[S([(x,y,(w if s.kind!=DOT else s.p[0][2])*(.62 if s.fl&THIN else 1)) for x,y,_ in (s.p+[s.p[0]] if s.fl&CLOSED else s.p)] if s.kind!=DOT else [(s.p[0][0],s.p[0][1],s.p[0][2]),(s.p[0][0]+1,s.p[0][1],s.p[0][2])],CUT) for s in body]
        return Gl(960,[S(pts,FILL,0,0,NEWGRP|PLAIN)]+cut,1,src='derived')
    # ---- rules read off the character's own name
    LET={'ALPHA':'ɑ','OPEN E':'ɛ','OPEN O':'ɔ','AE':'æ','OE':'œ','THORN':'þ','ETH':'ð','WYNN':'ƿ','YOGH':'ȝ','ENG':'ŋ','LONG S':'ſ','EZH':'ʒ','DOTLESS I':'ı','DOTLESS J':'ȷ','R ROTUNDA':'ꝛ','SHARP S':'ß','SCHWA':'ə'}
    def letter(F,s,case):
        if len(s)==1 and s.isalpha(): c=s.lower() if case=='SMALL' else s
        elif s in F.LET: c=F.LET[s]; c=c if case=='SMALL' else c.upper()
        else: return None
        return c if len(c)==1 and (c in F.A) else None
    def byname(F,cp,ch,nm,d):
        m=re.match(r'(?:LATIN|MODIFIER LETTER|CYRILLIC|COMBINING LATIN) ?(.*)',nm)
        if nm.startswith('NEGATIVE CIRCLED') or nm.startswith('DINGBAT NEGATIVE CIRCLED') or nm.startswith('NEGATIVE SQUARED') or nm.startswith('SQUARED LATIN CAPITAL LETTER') or nm.startswith('REGIONAL INDICATOR') or nm.startswith('DINGBAT CIRCLED SANS') or nm.startswith('DINGBAT NEGATIVE CIRCLED SANS') or nm.startswith('CIRCLED ITALIC') or nm.startswith('DOUBLE CIRCLED'):
            t=nm.split()[-1]; num=dict(zip('ZERO ONE TWO THREE FOUR FIVE SIX SEVEN EIGHT NINE TEN ELEVEN TWELVE THIRTEEN FOURTEEN FIFTEEN SIXTEEN SEVENTEEN EIGHTEEN NINETEEN TWENTY'.split(),range(21)))
            s=str(num[t]) if t in num else (t if len(t)==1 or (nm.startswith('NEGATIVE SQUARED ') and t in('IC','PA','SA','AB','WC')) else None)
            if s is None: return None
            how='disc' if 'NEGATIVE CIRCLED' in nm else ('rtile' if 'REGIONAL' in nm else ('tile' if 'NEGATIVE SQUARED' in nm else ('box' if 'SQUARED' in nm else 'ring')))
            g=F.enclosed([ord(c) for c in s],how)
            if g and nm.startswith('DOUBLE'): g.s.append(F.ring(330,330,480,F.cap*.5,.32))
            return g
        if nm=='REPLACEMENT CHARACTER':
            q=430; cy=F.cap*.5; w=26; b=F.scaled(F.glyph(63),.8,0,0); x0,y0,x1,y1=F.box(b); dx=480-(x0+x1)/2;dy=cy-(y0+y1)/2
            return Gl(960,[S([(480-q,cy,1),(480,cy+q,1),(480+q,cy,1),(480,cy-q,1)],FILL,0,0,NEWGRP|PLAIN)]+[S([(x+dx,y+dy,w if s.kind!=DOT else s.p[0][2]) for x,y,_ in s.p]+([(s.p[0][0]+dx+1,s.p[0][1]+dy,s.p[0][2])] if s.kind==DOT else []),CUT) for s in b.s],1,src='derived')
        if not m: return None
        r=m[1]
        k=re.match(r'(SMALL|CAPITAL) LETTER (TURNED|REVERSED|INSULAR|SIDEWAYS)? ?(.+?)(?: WITH (.*))?$',r)
        if nm.startswith('COMBINING LATIN'):
            q=re.match(r'COMBINING LATIN (SMALL|CAPITAL) LETTER (.+?)( BELOW)?$',nm)
            if q:
                c=F.letter(q[2],q[1]); 
                if not c: return None
                g=F.glyph(ord(c)); b=F.box(g); s=.46; xc=(b[0]+b[2])/2; yo=(F.xh+58) if not q[3] else -58-s*b[3]
                r2=Gl(0,T(g.s,lambda x,y:((x-xc)*s+F.mc,y*s+yo),s),.56,src='mark'); r2.anc={'mark':(F.mc,F.xh if not q[3] else 0),'cls':'top' if not q[3] else 'bot','mtop':(F.mc,yo+b[3]*s),'mbot':(F.mc,yo-20)}; return r2
            return None
        q=re.match(r'LETTER SMALL CAPITAL (TURNED |REVERSED |INVERTED )?(.+?)( WITH STROKE)?$',r)
        if q and nm.startswith('LATIN'):
            c=F.letter(q[2],'CAPITAL')
            if not c: return None
            g=F.scaled(F.glyph(ord(c)),F.xh/F.cap,hs=.90,kx=.80); g=F.turn(g,q[1],F.xh)
            return F.compose(g,['sstroke']) if q[3] else g
        if nm.startswith('MODIFIER LETTER') or nm.startswith('LATIN SUBSCRIPT') or nm.startswith('SUPERSCRIPT LATIN'):
            q=re.match(r'(?:MODIFIER LETTER|LATIN SUBSCRIPT|SUPERSCRIPT LATIN) (SMALL|CAPITAL) (?:LETTER )?(TURNED |REVERSED )?(.+)$',nm)
            if q:
                c=F.letter(q[3],q[1]); 
                if not c: return None
                g=F.turn(F.glyph(ord(c)).copy(),q[2],F.xh if q[1]=='SMALL' else F.cap); return F.scaled(g,.60,0,-150 if 'SUBSCRIPT' in nm else F.asc-F.cap*.62)
            return None
        if not k or not nm.startswith('LATIN'): return None
        case,mod,base,w=k.groups(); c=F.letter(base,case)
        if not c or mod in('INSULAR','SIDEWAYS'): return None
        g=F.glyph(ord(c)); H=F.xh if case=='SMALL' else F.cap
        if mod: 
            if c in 'ijt' and mod=='TURNED' and w: return None
            g=F.turn(g.copy(),mod,H)
        if not w: return g if mod else None
        parts=re.split(r' AND ',w); keys=[]
        MW={'ACUTE':'acute','GRAVE':'grave','CIRCUMFLEX':'circ','TILDE':'tilde','DIAERESIS':'dier','MACRON':'macron','BREVE':'breve','DOT ABOVE':'dot','DOT BELOW':'dotb','CARON':'caron','RING ABOVE':'ring','OGONEK':'ogonek','CEDILLA':'cedilla','HOOK ABOVE':'hook','COMMA BELOW':'commab','STROKE':'sstroke','DIAGONAL STROKE':'ssol','OBLIQUE STROKE':'ssol','DOUBLE GRAVE':'dgrave','INVERTED BREVE':'ibreve','HORN':'horn','LINE BELOW':'macronb','CIRCUMFLEX BELOW':'circb','TILDE BELOW':'tildeb','BREVE BELOW':'breveb','DIAERESIS BELOW':'dierb','RING BELOW':'ringb','VERTICAL LINE ABOVE':'vline','MIDDLE TILDE':'mtilde'}
        for p in parts:
            if p not in MW: return None
            keys.append(MW[p])
        if c in 'ij' and any(x in ABOVE for x in keys) and not mod: g=F.glyph({'i':0x131,'j':0x237}[c])
        special=[x for x in keys if x in('sstroke','mtilde')]; keys=[x for x in keys if x not in('sstroke','mtilde')]
        r=F.compose(g,keys,cp,nm) if keys else g.copy()
        a=F.anchors(g)
        for x in special:
            if x=='mtilde': mx,my=a['mid']; r.s+=T(F.marks['tilde'],lambda x_,y_:(x_*1.25+mx,y_-150+my)); continue
            l=c.lower(); x0,x1=a['x0'],a['x1']; stem=x0+F.nx
            if case=='SMALL' and l in 'bhkþ': X,Y,W=stem,F.xh+100,1.15
            elif case=='SMALL' and l=='d': X,Y,W=(F.stemx(g) if hasattr(F,'stemx') else x1-F.nx if F.st=='R' else x0+F.nx*2.2),F.xh+110,1.1
            elif l=='l' and case=='SMALL': X,Y,W=stem+6,F.xh*.62,1.0
            elif l=='l': X,Y,W=stem+6,F.cap*.42,1.2
            elif case=='SMALL' and l in 'pq': X,Y,W=(x0+x1)/2,F.xh*.5,1.6
            elif case=='SMALL' and l=='t': X,Y,W=(x0+x1)/2-10,F.xh*.42,1.0
            elif case=='SMALL': X,Y,W=(x0+x1)/2,F.xh*.5,1.25
            elif l in 'dbð': X,Y,W=stem+20,F.cap*.5,1.0
            elif l=='h': X,Y,W=(x0+x1)/2,F.cap*.80,2.2
            else: X,Y,W=(x0+x1)/2,F.cap*.5,1.3
            r.s+=T(F.marks['sstroke'],(lambda x_,y_:(x_*W+X,y_+Y+(x_*W*.42 if l=='l' else 0))))
        r.src='derived'
        for q in r.s: q.fl|=NOLIM if q.kind==STROKE else 0
        return r
    def turn(F,g,mod,H):
        if not mod: return g
        mod=mod.strip(); A=g.adv
        if mod in('TURNED',): f=lambda x,y:(A-x,H-y); fl=True
        elif mod=='REVERSED': f=lambda x,y:(A-x,y); fl=False
        elif mod=='INVERTED': f=lambda x,y:(x,H-y); fl=True
        else: return g
        return Gl(A,T(g.s,f,1,fl),g.hs,src='derived')
def jitter(g,seed,amp):
    """a second telling of the same letter: everything drifts a little"""
    r=random.Random(seed); a=[r.uniform(-1,1) for _ in range(12)]
    def f(x,y): return (x+amp*(a[0]*math.sin(y/170+a[1]*3)+a[2]*.5*math.sin(x/120+a[3]*3)),y+amp*.7*(a[4]*math.sin(x/150+a[5]*3)))
    h=g.copy(); h.s=T(h.s,f); return h
