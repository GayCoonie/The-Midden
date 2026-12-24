"""oldko.py - old Korean. Unicode has 11,172 ready syllables, and all others are written as first letter, vowel and last letter.
Until version 1.310 the first letter kept its full size there, so the vowel was written across it. Now each first letter has nine frames, with and without a last letter below, and each vowel has two, laid out like the ready syllables in hangul.py.
As a script it writes the pen paths to out/sk_oldko.skb. assemble.py takes the inked forms and the rules from here."""
import hangul as H
from skb import S,DOT,pack,write_skb
from ucd import NAME
LEAD=[*range(0x1100,0x115F),*range(0xA960,0xA97D)]; VOW=[*range(0x1161,0x11A8),*range(0xD7B0,0xD7C7)]; TAIL=[*range(0x11A8,0x1200),*range(0xD7CB,0xD7FC)]
FILLER={0x115F:0,0x1160:0,0x3164:1000,0xFFA0:500}      # stand for a letter that is not there: blank, with these widths. HarfBuzz hides other invisible signs by itself, but not these four
KIND=['V1','V2','V3','H1','H2','H3','M1','M2','N']; TOP,BOT,FH=812,-62,238
FLAT={'O':('Mo',190),'YO':('yo',190),'U':('Mu',235),'YU':('yu',235),'EU':('eu',110),'ARAEA':('dot',124),'SSANGARAEA':('dots',124)}
SPLIT={'YI':['EU','I'],'WA':['O','A'],'WAE':['O','AE'],'OE':['O','I'],'WEO':['U','EO'],'WE':['U','E'],'WI':['U','I']}
VX={'V1':640,'V2':566,'V3':490,'M1':706,'M2':618,'N':640}      # where the upright vowel begins
def flat(t,box,out,r=62):
    x0,y0,x1,y1=box; k=FLAT[t][0]; line=lambda *p: out.append(S([(x0+x*(x1-x0),y0+y*(y1-y0),1.) for x,y in p])); at=(.5,) if k in('Mo','Mu') else (.32,.68)
    if k in('Mo','yo'):
        for x in at: line((x,1),(x,.10))
        line((0,.06),(1,.06))
    elif k in('Mu','yu'):
        line((0,.94),(1,.94))
        for x in at: line((x,.90),(x,0))
    elif k=='eu': line((0,.5),(1,.5))
    else:
        n=1 if k=='dot' else 2
        for i in range(n): out.append(S([((x0+x1)/2+(i-(n-1)/2)*170,(y0+y1)/2,float(r))],DOT))
def plan(c):
    """the kind of frame a vowel asks for: V upright, H flat, M flat then upright, N upright above flat"""
    T=[y for t in NAME[c].split()[-1].split('-') for y in SPLIT.get(t,[t])]; hs=[t for t in T if t in FLAT]; vs=[t for t in T if t not in FLAT]; stems=sum(2 if t in('AE','YAE','E','YE') else 1 for t in vs)
    if not hs: return ('V1' if stems==1 else 'V2' if stems==2 and len(vs)==1 else 'V3'),hs,vs
    if not vs: return ('H3' if len(hs)>1 else 'H1' if FLAT[hs[0]][1]<130 else 'H2'),hs,vs
    return ('N' if T[0] not in FLAT else 'M1' if stems==1 else 'M2'),hs,vs
def base(fin): return BOT+FH+66 if fin else BOT
def frame(k,fin):
    """the box of the first letter"""
    y=base(fin)
    if k[0]=='V': return 70,y+(24 if fin else 140),VX[k]-(50 if k=='V1' else 38),TOP-14
    if k[0]=='H': return 176,y+{'H1':(150,218),'H2':(178,240),'H3':(292,350)}[k][0 if fin else 1],824,TOP
    if k[0]=='M': return 84,y+(168 if fin else 262),VX[k]-54,TOP-8
    return 70,y+(196 if fin else 262),VX[k]-50,TOP-10
def vowel(c,fin):
    k,hs,vs=plan(c); b=base(fin); out=[]
    def up(x0,y0,x1,y1):
        w=(x1-x0)/len(vs)
        for i,t in enumerate(vs): H.put(H.V[H.VN[t]][1],(x0+i*w+(10 if i else 0),y0,x0+(i+1)*w-(0 if i==len(vs)-1 else 16),y1),out)
    def low(x0,y0,x1,y1,r=62):
        h=(y1-y0)/len(hs)
        for i,t in enumerate(hs): flat(t,(x0,y1-(i+1)*h+(0 if i==len(hs)-1 else 34),x1,y1-i*h),out,r)
    if k[0]=='V': up(VX[k],b,934,838)
    elif k[0]=='H':
        h=(FLAT[hs[0]][1] if len(hs)==1 else 320)*(.62 if fin else .86); y=b+(4 if fin else 20)+(26 if len(hs)==1 and h<100 else 0); dot=fin and k=='H1' and hs[0]!='EU'; low(56,y+18*dot,944,y+h+18*dot,46 if dot else 62)      # a dot that touched the last letter below it would read as another vowel
    elif k[0]=='M':
        h=(112 if fin else 160) if len(hs)==1 else (170 if fin else 250); y=b+(12 if fin else 56)-((6 if fin else 30) if hs in(['U'],['YU']) else 0); low(46,y,VX[k]-8,y+h); up(VX[k],b,944,838)
    else: h=112 if fin else 165; y=b+(6 if fin else 16); low(56,y,944,y+h); up(VX[k],y+h+34,934,838)
    return out
def letters(c,box): return H.to_S(H.cons_strokes(sum((H.cons(t) for t in NAME[c].split()[-1].split('-')),[])),box)
def forms():
    """every form: name -> (key in the store, strokes, width). Vowels and last letters are written back over the letter before them"""
    out={}; back=lambda ss: [S([(x-1000,y,w) for x,y,w in s.p],s.kind,s.st,s.en,s.fl,s.ang) for s in ss]
    for c in LEAD:
        for i,k in enumerate(KIND):
            for fin in(0,1): out[f'jl{c:04X}.{k}{"t" if fin else ""}']=(c*32+i*2+fin,lambda c=c,k=k,fin=fin: letters(c,frame(k,fin)),1000)
    for c in VOW:
        for fin in(0,1): out[f'jv{c:04X}{".t" if fin else ""}']=(c*32+fin,lambda c=c,fin=fin: back(vowel(c,fin)),0)
    for c in TAIL: out[f'jt{c:04X}']=(c*32,lambda c=c: back(letters(c,(110,BOT,862,BOT+FH))),0)
    return out
def add(B,oub):
    """the forms go into the font under construction. Returns {form: form for vertical text}, where a sign that is written back needs the middle of the cell as its origin"""
    F={k:(n,w) for n,(k,_,w) in forms().items()}; over={}
    for k,g in oub:
        n,w=F.pop(k); B.add(n,g,w)
        if not w: B.add(n+'.v',g,0,(),500); over[n]=n+'.v'
    assert not F,('not inked',len(F)); B.add('jl115F',None,1000); return over
def rules(f,gn):
    """ljmo picks the frame by the vowel and by whether a last letter follows, vjmo by the last letter, tjmo sets it below"""
    from fontTools.ttLib.tables import otTables as ot
    from fontTools.otlLib.builder import buildSingleSubstSubtable as sub,buildCoverage
    from assemble import joinfeature,mklookup
    LL=f['GSUB'].table.LookupList; gm=f.getReverseGlyphMap(); cov=lambda L: buildCoverage(set(L),gm); n0=len(LL.Lookup)
    def later(m): LL.Lookup.append(mklookup([sub(m)],0,1)); return len(LL.Lookup)-1
    def chain(inp,look,i):
        s=ot.ChainContextSubst(); s.Format=3; s.BacktrackGlyphCount=0; s.BacktrackCoverage=[]; s.InputGlyphCount=1; s.InputCoverage=[cov(inp)]; s.LookAheadGlyphCount=len(look); s.LookAheadCoverage=[cov(x) for x in look]
        r=ot.SubstLookupRecord(); r.SequenceIndex=0; r.LookupListIndex=i; s.SubstCount=1; s.SubstLookupRecord=[r]; return s
    lead=[gn(c) for c in LEAD]; v=[gn(c) for c in VOW]; vow={k:[gn(c) for c in VOW if plan(c)[0]==k] for k in KIND}; tail=[gn(c) for c in TAIL]
    a=joinfeature(f,'ljmo',mklookup([],0,6),'GSUB'); b=joinfeature(f,'vjmo',mklookup([],0,6),'GSUB'); joinfeature(f,'tjmo',mklookup([sub({gn(c):f'jt{c:04X}' for c in TAIL})],0,1),'GSUB')
    put=lambda i,S: (setattr(LL.Lookup[i],'SubTable',S),setattr(LL.Lookup[i],'SubTableCount',len(S)))
    put(a,[chain(lead,[vow[k]]+([tail] if t else []),later({gn(c):f'jl{c:04X}.{k}{t}' for c in LEAD})) for t in('t','') for k in KIND]+[chain([gn(0x115F)],[v],later({gn(0x115F):'jl115F'}))])
    put(b,[chain(v,[tail],later({gn(c):f'jv{c:04X}.t' for c in VOW})),chain(v,[],later({gn(c):f'jv{c:04X}' for c in VOW}))]); LL.LookupCount=len(LL.Lookup); return len(LL.Lookup)-n0
if __name__=='__main__':
    F=forms(); write_skb('/home/claude/w/out/sk_oldko.skb',[pack(k,s(),w,seed=k*7+3&0xffffffff) for k,s,w in F.values()]); print('forms of old Korean letters',len(F))
