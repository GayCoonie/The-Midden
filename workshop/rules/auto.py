"""auto.py - writes shaping rules of our own for a script by asking a source font what it does with texts.
Nothing is read from the source font's rule tables. A text goes in, glyphs and places come out, and rules are fitted to that.
Usage: auto.py SOURCE SCRIPT ... ; the answer goes to sol/SOURCE_SCRIPT.json"""
import sys,os,json,random,time,pickle,re; sys.path[:0]=['/home/claude/w/rules','/home/claude/w/code']
from collections import Counter,defaultdict
from bb import *
from fontTools.ttLib.tables.otBase import OTLOffsetOverflowError; from ucd import NAME,CAT; import learn,book
from fontTools import unicodedata as UD
INV=json.load(open('/home/claude/w/rules/inv.json')); J='\u200d'; NJ='\u200c'; SOLD='/home/claude/w/rules/sol/'
JOIN={'Arab','Syrc','Mong','Nkoo','Phag','Mand','Mani','Phlp','Adlm','Rohg','Sogd','Chrs','Ougr','Dupl'}      # Duployan too: every letter takes its form from its neighbours
MAIN={'Khmr':(0x1780,0x17a2),'Java':(0xa98f,0xa9b2),'Bali':(0x1b13,0x1b33),'Sund':(0x1b8a,0x1ba0),'Batk':(0x1bc0,0x1be3),'Lepc':(0x1c00,0x1c23),'Cham':(0xaa06,0xaa28),'Mymr':(0x1000,0x1021),'Mlym':(0xd15,0xd39),'Taml':(0xb95,0xbb9),'Newa':(0x1140e,0x11434),'Tibt':(0xf40,0xf68),'Mtei':(0xabc0,0xabda)}      # the letters of everyday words, where their names do not show it
KINS=set(os.environ.get('KINS','Soyo Sidd').split())      # scripts whose letters each have their own form in a stack, with names that tell which letter it is
STACKS={'Tibt','Newa','Sidd','Zanb','Gonm','Diak','Kawi','Khmr','Java','Orya','Beng','Sinh','Telu','Knda','Mymr','Nand','Tirh','Kthi','Gran','Gujr'}      # scripts whose tall stacks are too many for learned rules alone
INDIC={'Deva','Beng','Guru','Gujr','Orya','Taml','Telu','Knda','Mlym'}
TAG={'Deva':'dev2','Beng':'bng2','Guru':'gur2','Gujr':'gjr2','Orya':'ory2','Taml':'tml2','Telu':'tel2','Knda':'knd2','Mlym':'mlm2','Mymr':'mym2','Laoo':'lao ','Yiii':'yi  ','Nkoo':'nko ','Vaii':'vai '}
BARE={'Lana','Rjng','Tagb','Tglg','Tavt','Mahj','Hmng','Nagm','Krai'}      # scripts in which the source shows no dotted circle for a lone sign and leaves every vowel where it was typed: a shaper that finds no rules under the script's own name does that
PLAIN={'Thai','Laoo','Hebr','Ethi','Armn','Thaa','Hmng','Tfng','Wcho','Mend','Bass','Avst','Phli','Prti','Merc','Sogo','Hung','Perm','Samr','Toto','Yezi','Hmnp','Glag','Copt','Geor','Cher','Bamu','Zyyy','Zinh','Nagm','Onao','Elym','Medf','Tnsa','Wara','Talu','Vith','Aghb','Sunu','Pauc','Krai','Tglg0'}      # no reordering in these
_src={}
def src(n):
    if n not in _src: _src[n]=source(n)
    return _src[n]
class Ask:
    """a font to ask; keeps the invisible characters in the answer"""
    def __init__(s,sh,order,ink): s.sh=sh; s.o=order; s.ink=ink; s.memo={}
    def raw(s,t):
        r=s.memo.get(t)
        if r is None:
            b=hb.Buffer(); b.cluster_level=hb.BufferClusterLevel.MONOTONE_CHARACTERS; b.flags=hb.BufferFlags.PRESERVE_DEFAULT_IGNORABLES; b.add_str(t); b.guess_segment_properties(); hb.shape(s.sh.f,b,{}); k=s.sh.k; x=0; r=[]
            for i,p in zip(b.glyph_infos,b.glyph_positions): r.append((s.o[i.codepoint],i.cluster,round((x+p.x_offset)*k),round(p.y_offset*k),round(p.x_advance*k))); x+=p.x_advance
            r=s.memo[t]=tuple(r[::-1] if b.direction=='rtl' else r)
        return r
    def g(s,t): return tuple(q[0] for q in s.raw(t))
    def v(s,t): return tuple(q[0] for q in s.raw(t) if q[0] in s.ink)
    def k(s,t): return tuple(q[0] for q in s.raw(t) if q[0] in s.ink or q[0] in s.own)      # without the source's own empty spacers
def kinds(cs):
    K=defaultdict(list)
    for c in cs:
        n=NAME.get(c,''); g=CAT.get(c,'Cf'); w=n.split(' LETTER ')[-1].split(' ')
        if g=='Lo' and re.search('PREFIXED|CLUSTER-INITIAL|REPHA|AKURU INITIAL',n): K['P'].append(chr(c)); continue      # letters that only stand before another
        if g[0]=='M':
            k='H' if re.search('VIRAMA|HALANT|COENG|SAKOT|STACKER|CONJOINER|PAMAAEH|JOINER',n) else 'M' if 'VOWEL SIGN' in n or ' VOWEL ' in n else 'D' if re.search('CONSONANT SIGN|SUBJOINED|MEDIAL',n) else 'S'
        elif g[0]=='L': k='V' if re.fullmatch('(SHORT |LONG |VOCALIC |INDEPENDENT VOWEL .*|CANDRA |ARCHAIC )*(A|AA|I|II|U|UU|E|EE|AI|O|OO|AU|R|RR|L|LL|EA|UE|UEE|AE|AU|OE)',' '.join(w)) and len(cs)<260 and ' LETTER ' in n and (len(w)>1 or w[0] not in('R','L')) else 'C'
        else: k='X'
        K[k].append(chr(c))
        if k=='C' and re.fullmatch('(K|KH|G|GH|NG|C|CH|J|JH|NY|TT|TTH|DD|DDH|NN|T|TH|D|DH|N|P|PH|B|BH|M|Y|R|L|V|W|SH|SS|S|H)A',w[0]) and len(w)==1: K['main'].append(chr(c))
    return K
HAR=[*range(0x64b,0x656),0x670]
EXTRA={'Arab':HAR+[0x640,0x60c,0x61b,0x61f,*range(0x600,0x606),0x6dd,0x890,0x891,0x8e2],'Gonm':[0x11d45],'Gong':[0x11d97],'Syrc':HAR+[0x640,0x70f],'Kthi':[0x110bd,0x110cd],'Mong':[0x180b,0x180c,0x180d,0x180f,0x180e,0x202f,0x1802,0x1803,0x1805],'Deva':[0x951,0x952,0x953,0x954,*range(0x1cd0,0x1cfa),0x964,0x965]}
def arab(cs):
    K=defaultdict(list)
    for c in cs:
        a=CAT.get(c,'Cf'); base=0x620<=c<=0x6ff or 0x750<=c<=0x77f or 0x870<=c<=0x8ff
        K['C' if a=='Lo' and base or c==0x640 else 'S' if a=='Mn' else 'X'].append(chr(c))
    K['usual']=[c for c in 'ابتثجحخدذرزسشصضطظعغفقكلمنهويءآأإؤئةىپچژگکیٹڈڑںھہۂۃےۓڤڭۆۇېەێۋۈ' if c in K['C']]; return K
MONG=[(0x1820,0x1843,.55),(0x1843,0x185d,.15),(0x185d,0x1873,.1),(0x1873,0x1878,.05),(0x1880,0x18ab,.15)]
def mongol(R):
    """a made-up word that keeps to the syllables and the vowel harmony of real ones"""
    kind=R.choices('HTSMA',(60,14,12,8,6))[0]; ch=lambda *r:[chr(c) for q in r for c in (range(q[0],q[1]) if isinstance(q,tuple) else (q,))]
    if kind=='H':
        V=R.choice([ch(0x1820,0x1820,0x1823,0x1824,0x1822),ch(0x1821,0x1821,0x1825,0x1826,0x1822)]); C=ch(0x1828,0x182a,0x182c,0x182d,0x182e,0x182f,0x1830,0x1831,0x1832,0x1833,0x1834,0x1835,0x1836,0x1837)*4+ch(0x182b,0x1838,(0x1839,0x1843),0x1827); E=ch(0x1828,0x1829,0x182a,0x182d,0x182d,0x182e,0x182f,0x1830,0x1833,0x1837,0x1837)
    elif kind=='T': V=ch(0x1820,(0x1844,0x184a),0x1822); C=ch((0x184b,0x185d),0x1828,0x182f,0x1830,0x1837,0x1834); E=ch(0x184a,0x1828,0x182f,0x1830,0x1837,0x184b,0x184f,0x1843)
    elif kind=='S': V=ch(0x1820,0x1823,(0x185d,0x1862)); C=ch((0x1862,0x1873),0x1828,0x182a,0x182f,0x182e,0x1836,0x1838); E=ch(0x1828,0x1829,0x1862,0x1830,0x182f,0x1837,0x182e,0x1870)
    elif kind=='M': V=ch(0x1820,0x1823,0x185d,0x1873,0x1860,0x1861); C=ch((0x1874,0x1878),0x1864,0x1865,0x1866,0x1828,0x182a,0x182f,0x182e,0x1836,0x1867,0x1868,0x1869,0x186f); E=ch(0x1828,0x1829,0x1874,0x1830,0x182f,0x1875,0x182e,0x1870)
    else: V=ch(0x1820,0x1822,0x1824,0x1821,0x1823,0x1887,0x1888); C=ch((0x1889,0x189b),0x1828,0x182a,0x182e,0x182f,0x1830,(0x189b,0x18a9)); E=ch(0x1828,0x182e,0x1830,0x1889)
    x=''
    for i in range(R.choices((1,2,3,4),(20,40,28,12))[0]):
        if i or R.random()<.78: x+=R.choice(C)
        x+=R.choice(V)
        if R.random()<.1: x+=R.choice([x[-1],'\u1822'])
        if R.random()<.28: x+=R.choice(E)
        if kind=='A' and R.random()<.1: x+=R.choice(ch(0x1880,0x1881,0x1885,0x1886,0x18a9))
    if kind=='H' and R.random()<.1: x+='\u180e'+('\u1820' if V[0]=='\u1820' else '\u1821')
    if R.random()<.07: i=R.randint(1,len(x)); x=x[:i]+R.choice('\u180b\u180c\u180d')+x[i:]
    if kind!='A' and R.random()<.05: x+='\u202f'+R.choice(['\u1824\u1828','\u1826\u1828','\u1822','\u1822\u1836\u1820\u1837','\u1833\u1824\u1837','\u1832\u1826\u1837','\u1833\u1821\u182d\u1821\u1828','\u1824\u1833','\u1826\u1833','\u1836\u1822\u1828'])
    return x
def shifters(R):
    """Khmer syllables with the two signs that change the voice of a consonant. They are common in real words, and random texts have too few of them"""
    C=[chr(c) for c in range(0x1780,0x17a3)]; V=['']+[chr(c) for c in range(0x17b6,0x17c6)]; p=R.choice((.3,.6,1))
    one=lambda: ('\u17a0\u17d2'+R.choice('\u179f\u179f\u1782\u179c\u1793\u179b\u1798') if R.random()<.12 else R.choice(C)+('\u17d2'+R.choice(C) if R.random()<.2 else ''))+(R.choice('\u17c9\u17ca') if R.random()<p else '')+R.choice(V)+(R.choice('\u17c6\u17c7\u17cb\u17cd') if R.random()<.15 else '')
    return ''.join(one() for _ in range(R.choice((1,2,2,3))))
def tib(R):
    """a syllable as Tibetan builds them: letter before, letter above, root, letter below, vowel, one or two letters after, and the dot that ends it"""
    sub=lambda c: chr(ord(c)+0x50); up=R.random(); x=''
    if up<.3:
        a,rs=R.choice([('\u0f62','\u0f40\u0f42\u0f44\u0f47\u0f49\u0f4f\u0f51\u0f53\u0f56\u0f58\u0f59\u0f5b'),('\u0f63','\u0f40\u0f42\u0f44\u0f45\u0f47\u0f4f\u0f51\u0f54\u0f56\u0f67'),('\u0f66','\u0f40\u0f42\u0f44\u0f49\u0f4f\u0f51\u0f53\u0f54\u0f56\u0f58\u0f59')]); r=R.choice(rs); x=a+sub(r)
    else: r=R.choice('\u0f40\u0f41\u0f42\u0f44\u0f45\u0f46\u0f47\u0f49\u0f4f\u0f50\u0f51\u0f53\u0f54\u0f55\u0f56\u0f58\u0f59\u0f5a\u0f5b\u0f5d\u0f5e\u0f5f\u0f60\u0f61\u0f62\u0f63\u0f64\u0f66\u0f67\u0f68'); x=r
    if R.random()<.35:
        q=[c for c,s in(('\u0fb1','\u0f40\u0f41\u0f42\u0f54\u0f55\u0f56\u0f58\u0f67'),('\u0fb2','\u0f40\u0f41\u0f42\u0f4f\u0f50\u0f51\u0f53\u0f54\u0f55\u0f56\u0f58\u0f66\u0f67'),('\u0fb3','\u0f40\u0f42\u0f56\u0f5f\u0f62\u0f66'),('\u0fad','\u0f40\u0f41\u0f42\u0f49\u0f51\u0f5a\u0f5e\u0f5f\u0f62\u0f63\u0f64\u0f66\u0f67')) if r in s]
        if q: x+=R.choice(q)
    if R.random()<.05: x+='\u0f71'
    if R.random()<.6: x+=R.choice('\u0f72\u0f74\u0f7a\u0f7c')
    if R.random()<.04: x+=R.choice('\u0f7e\u0f83\u0f7f')
    if R.random()<.3: x=R.choice('\u0f42\u0f51\u0f56\u0f58\u0f60')+x
    if R.random()<.6: x+=R.choice('\u0f42\u0f44\u0f51\u0f53\u0f56\u0f58\u0f60\u0f62\u0f63\u0f66')+('\u0f66' if R.random()<.15 else '\u0f60\u0f72' if R.random()<.08 else '')
    return x+R.choice(('\u0f0b','\u0f0b','\u0f0b','\u0f0d',''))
class Solver:
    def __init__(s,name,sc,extra=None,seed=1,log=print):
        extra=EXTRA.get(sc,()) if extra is None else extra; s.extra=tuple(extra); s.name=name; s.sc=sc; s.log=log; s.t0=time.time(); S,t=src(name); s.t=t; s.o=t.getGlyphOrder(); s.cm=dict(t.getBestCmap()); s.cs=sorted(set(sum([d.get(sc,[]) for k,d in INV.items() if k.split('|')[0]==name],[]))|{c for c in extra if c in s.cm}); gl=t['glyf']; s.ink={g for g in s.o if gl[g].numberOfContours!=0 and g!='.notdef'}-{s.cm.get(c) for c in(0x180b,0x180c,0x180d,0x180e,0x180f,0x202f)}
        s.S=Ask(S,s.o,s.ink); s.S.own=set(s.cm.values()); s.K=kinds(s.cs) if sc!='Arab' else arab(s.cs);
        if sc in MAIN: s.K['main']=[c for c in s.K['C'] if MAIN[sc][0]<=ord(c)<=MAIN[sc][1]]
        s.sel=[]; s.R=random.Random(seed); s.CM={}; s.seeds=[]; s.layers=[]; s.tag=(TAG.get(sc) or sc.lower(),); s.skipping=False; s.late='rlig' if sc in JOIN else 'ccmp' if sc in PLAIN else 'pres'; s.marks=set(); s.subs=set(); s.cons=set(); s.cur=None; s.hot=None
        if sc in BARE: s.tag=('DFLT',); s.late='ccmp'
        taken=set(s.cm.values())
        for c in s.cs:      # a letter goes straight to the glyph it shows alone, if its first glyph is never seen
            r=s.S.v(chr(c)); 
            if len(r)==1 and r[0]!=s.cm[c] and r[0] not in taken: s.CM[c]=r[0]; taken.add(r[0])
        s.CM.update({c:g for c,g in getattr(S,'first',{}).items() if c in s.cs})
        C=s.K['main'] if len(s.K['main'])>9 else s.K['C']
        if sc not in JOIN and sc not in PLAIN and len(C)>4:
            R=random.Random(5); XY=[(R.choice(C),R.choice(C)) for _ in range(40)]; H=[]; ALL=[(a,b) for a in C for b in C]; ALL=ALL if len(ALL)<1500 else R.sample(ALL,1500)
            for m in [chr(c)+z for c in s.cs if CAT.get(c,'Cf')[0]=='M' for z in ('',J)]:
                if m[-1]==J and (m[0] in H or 0x200d not in s.cm): continue
                old=re.search('VIRAMA|HALANT|COENG',NAME.get(ord(m[0]),'')) and m[-1]!=J      # a vowel killer that joins only some pairs of letters counts too
                if sum(s.S.v(a+m+b)!=s.S.v(a+m)+s.S.v(b) and s.S.v(a+m+b)!=s.S.v(b)+s.S.v(a+m) for a,b in (ALL if old else XY))>=(3 if old else 11) or old and sum(s.cm.get(ord(m)) not in s.S.v(a+m+b)!=s.S.v(a)+s.S.v(b) for a,b in XY)>=3: H.append(m)
            for k in 'MSDH': s.K[k]=[m for m in s.K[k] if m not in H]
            s.K['H']=H if sc!='Sinh' else ['\u0dca\u200d']
    # ---- texts
    def rnd(s,R):
        K=s.K; C=K['C'] or K['X'] or K['V']; pick=lambda q:R.choice(q) if q else ''
        if s.sc in JOIN:
            x=''; pool=C+K['V']
            if s.sc=='Mong':
                a,b,_=R.choices(MONG,[q[2] for q in MONG])[0]; pool=[c for c in pool if a<=ord(c)<b]
                if R.random()<.3 and a!=0x1820: pool=pool+[c for c in C+K['V'] if 0x1820<=ord(c)<0x1843]
            if s.sc=='Arab' and R.random()<.7: pool=K['usual']
            for _ in range(R.randint(1,5) if s.sc!='Mong' else R.randint(1,7)):
                x+=R.choice(pool)
                if R.random()<.25: x+=pick(K['M']+K['S']+K['D'])
                if R.random()<.06: x+=pick(K['M']+K['S']+K['D'])
                if s.sel and R.random()<.1: x+=R.choice(s.sel)
            return x
        if R.random()<.06: return ''.join(chr(R.choice(s.cs)) for _ in range(R.randint(2,4)))
        if K['P'] and R.random()<.1: K={**K,'C':K['P']}
        x=pick(C) if R.random()<.88 or not K['V'] else pick(K['V'])
        if K['H']:
            while R.random()<.38 and len(x)<6: x+=pick(K['H'])+pick(C)
        if K['D'] and R.random()<.3: x+=pick(K['D'])
        if K['M'] and R.random()<.75: x+=pick(K['M'])
        if K['M'] and R.random()<.08: x+=pick(K['M'])
        if K['S'] and R.random()<.35: x+=pick(K['S'])
        if K['S'] and R.random()<.08: x+=pick(K['S'])
        if K['H'] and R.random()<.05: x+=pick(K['H'])
        if R.random()<.12: x+=pick(C)
        return x
    def plain(s,R):
        """the kind of cluster that real words are made of"""
        K=s.K; C=K['main'] if len(K['main'])>9 else K['C'] or K['X']; pick=lambda q:R.choice(q) if q else ''
        if s.sc=='Mong': return mongol(R)
        if s.sc in JOIN or s.sc in PLAIN: return s.rnd(R)
        if s.sc=='Khmr' and R.random()<.45: return shifters(R)
        x=s.cluster(R)
        while R.random()<.4 and len(x)<24: x=s.cluster(R)+x
        return x
    def ordered(s,R):
        """one to three syllables with every kind of sign that the script has, in the order in which people type them: letter, dot or shifter, letter below, medial, vowel, tone, the rest"""
        if s.sc=='Khmr': return shifters(R)
        if not hasattr(s,'kinds'):
            nm=lambda c: NAME.get(ord(c),''); cs=[chr(c) for c in s.cs]; M=[c for c in cs if CAT[ord(c)][0]=='M' and c not in s.K['H']]; has=lambda *w: [c for c in M if any(x in nm(c) for x in w)]
            med,ton,vow,dot=has('MEDIAL','SUBJOINED'),has('TONE'),has('VOWEL SIGN'),has('SHIFTER','NUKTA','ASAT'); L=[c for c in cs if CAT[ord(c)]=='Lo' and 'LETTER' in nm(c) and not re.search(r'LETTER (A|AA|I|II|U|UU|E|EE|AI|O|OO|AU|VOCALIC .*)$',nm(c))]
            s.kinds=L or s.K['C'] or s.K['X'],dot,med,vow,ton,[c for c in M if c not in med+ton+vow+dot]
        C,dot,med,vow,ton,rest=s.kinds; x=''
        for _ in range(R.choice((1,1,2,3))):
            x+=R.choice(C)
            if dot and R.random()<.12: x+=R.choice(dot)
            if s.K['H'] and R.random()<.3: x+=R.choice(s.K['H'])+R.choice(C)
            for q,p in ((med,.3),(vow,.7),(ton,.3),(rest,.15)):
                if q and R.random()<p: x+=R.choice(q)
        return x
    def everyday(s,R):
        """a syllable of signs that the script's real words use often, in every combination: ra before it or not, one letter or two, a vowel sign, an end sign"""
        if not hasattr(s,'daily'):
            n=Counter(c for w in s.words() for c in w); top=max(n.values(),default=0); use=[c for c in n if n[c]>=max(3,top/1500) and ord(c) in s.cs]; nm=lambda c: NAME.get(ord(c),''); H=[c for c in use if c in s.K['H']]
            C=[c for c in use if c in s.K['C']]; V=[c for c in use if CAT[ord(c)][0]=='M' and 'VOWEL SIGN' in nm(c)]; E=[c for c in use if CAT[ord(c)][0]=='M' and re.search('ANUSVARA|CANDRABINDU|BINDI|TIPPI|VISARGA|SIGN ANUSVARAYA',nm(c))]; s.daily=C,H,V,E,[c for c in C if nm(c).endswith(' LETTER RA')]
        C,H,V,E,ra=s.daily
        if not C: return ''
        x=R.choice(C)
        if H and R.random()<.6: x+=R.choice(H)+R.choice(C)
        if H and ra and R.random()<.35: x=ra[0]+H[0]+x
        if V and R.random()<.8: x+=R.choice(V)
        if E and R.random()<.45: x+=R.choice(E)
        return x
    def cluster(s,R):
        """a syllable or two"""
        if s.sc=='Tibt' and R.random()<.75: return tib(R)
        K=s.K; C=K['main'] if len(K['main'])>9 else K['C'] or K['X']; pick=lambda q:R.choice(q) if q else ''
        if s.hot is None: s.hot=[c for c in C if re.search(r'LETTER (RA|YA)$',NAME.get(ord(c),''))]; s.ra=[c for c in s.hot if NAME[ord(c)].endswith(' RA')]
        x=pick(C) if R.random()<.9 or not K['V'] else pick(K['V'])
        if K['H'] and s.ra and R.random()<.09: x=pick(s.ra)+pick(K['H'])+pick(C)      # in real words ra and ya meet other letters far more often than the rest do
        if K['H'] and R.random()<.4: x+=pick(K['H'])+(pick(s.hot) if s.hot and R.random()<.2 else pick(C))
        if K['P'] and R.random()<.1: x=pick(K['P'])+x
        if K['D'] and R.random()<.2: x+=pick(K['D'])
        if K['M'] and R.random()<.75: x+=pick(K['M'])
        if K['S'] and R.random()<.2: x+=pick(K['S'])
        if K['H'] and R.random()<.04: x+=pick(K['H'])
        if R.random()<.5: x+=pick(C)+(pick(K['M']) if K['M'] and R.random()<.5 else '')
        return x
    def texts(s,n=30000,pairs=22000):
        K=s.K; C=K['C']; A=[chr(c) for c in s.cs]; R=s.R; T=[c for c in A]; s.sel=[chr(c) for c in(0x180b,0x180c,0x180d,0x180f,0x180e,0x202f)] if s.sc=='Mong' else []
        P=[a+b for a in A for b in A]; T+=P if len(P)<=pairs else R.sample(P,pairs)
        if s.sc in JOIN: T+=[z for a in A for z in(J+a,a+J,J+a+J)]; T+=[a+f for a in A for f in s.sel]; T+=[J*l+a+f+J*r for a in A for f in s.sel for l in(0,1) for r in(0,1)]
        Q=[a+h+b for h in K['H'] for a in C for b in C]; T+=Q if len(Q)<15000 else R.sample(Q,15000)
        B=K['C']+K['V']; MM=K['M']+K['S']+K['D']+K['H']; Q=[a+x+y for a in B for x in MM for y in MM]; T+=Q if len(Q)<20000 else R.sample(Q,20000)
        Q=[a+h+b+m for h in K['H'] for a in (K['main'] or C) for b in (K['main'] or C) for m in K['M']]; T+=Q if len(Q)<26000 else R.sample(Q,26000)
        Q=[a+h+b+h for h in K['H'] for a in (K['main'] or C) for b in (K['main'] or C)]; T+=Q if len(Q)<4000 else R.sample(Q,4000)
        if K['H'] and (s.sc in STACKS or s.sc in KINS): A3=K['main'] if len(K['main'])>9 else C; T+=[''.join((R.choice(A3),R.choice(K['H']),R.choice(A3),R.choice(K['H']),R.choice(A3),R.choice(K['M']+['']))) for _ in range(8000)]      # three letters high
        if K['H']: T+=[s.plain(R) for _ in range(8000)]
        L3=C if s.sc in JOIN else B
        if len(L3)<=32: T+=[a+b+c for a in L3 for b in L3 for c in L3]
        elif s.sc in JOIN: T+=[''.join(R.choice(L3) for _ in range(3)) for _ in range(40000)]
        if s.sc=='Mong': T=T[:30000]+[s.plain(R) for _ in range(30000)]
        T+=[s.rnd(R) for _ in range(n)]; return list(dict.fromkeys(x for x in T if x))
    # ---- forms by joining, repha and prebase forms, conjuncts
    def seed(s):
        S=s.S; cm={**s.cm,**s.CM}; K=s.K; add=lambda f,k,m: m and s.seeds.append((f,k,dict(m)))
        if s.sc=='Dupl': return
        if s.sc in JOIN:
            F={'isol':{},'init':{},'medi':{},'fina':{}}; L=K['usual'] or K['C']+K['V']; D=[c for c in L if len(S.v(c))<3 and S.v(c+c)!=S.v(c)*2 and S.v(c+c+c)[1:2]!=S.v(c)[:1]][:60]; D=s.R.sample(D,min(8,len(D))) or L[:4]
            def part(t,i):
                q=S.raw(t); r=tuple(g for g,k,*_ in q if k==i and g in s.ink); return r if any(k>i for _,k,*_ in q) or i==len(t)-1 else None
            for c in s.cs:
                a=chr(c)
                if CAT.get(c,'Cf')[0]!='L' or 0xfb50<=c<=0xfefc: continue
                for f,q in(('isol',[(a,0)]),('init',[(a+x,0) for x in D]),('medi',[(x+a+y,1) for x in D for y in D]),('fina',[(x+a,1) for x in D])):
                    e=Counter(r for r in (part(*z) for z in q) if r)
                    if not e: continue
                    r=e.most_common(1)[0][0]
                    if r!=(cm[c],) and len(r)<6: F[f].setdefault(cm[c],r)
            if s.sc=='Syrc':      # alaph has three more forms, by the letter before it; the abbreviation line is stretched by the shaper
                a='\u0710'; g=cm.get(0x710)
                for f,q in(('fin2',[(x+a,1) for x in '\u0718\u0717\u0728\u072c']),('fin3',[(x+a,1) for x in '\u0715\u072a']),('med2',[(x+a+y,1) for x in D for y in D]+[(x+a+y,1) for x in '\u0718\u0717' for y in D])):
                    e=Counter(r for r in (part(*z) for z in q) if r); r=e.most_common(1)[0][0] if e else ()
                    if len(r)==1 and r[0]!=g: add(f,'s',{g:r[0]})
                if 0x70f in s.cm:
                    r=min((S.v('\u070f'+c) for c in '\u0710\u0718'),key=len)[:-1]
                    if len(r)>1: add('stch','m',{s.cm[0x70f]:r})
            for f in F: add(f,'s',{a:b[0] for a,b in F[f].items()}) if all(len(b)==1 for b in F[f].values()) else add(f,'m',F[f])
            return
        if s.sc in PLAIN or s.sc in BARE: return
        C=K['C']; R=s.R; hq=lambda h: tuple(cm[ord(x)] for x in h)
        M_=K['main'] if len(K['main'])>9 else C; some=R.sample(M_,min(14,len(M_))); alone={c:S.v(c) for c in C}
        N0=s.build(); jump={}
        for k in 'MDSH':
            for m in K[k]:
                e=Counter()
                for x in some:
                    q=S.v(x+m)
                    if len(q)==2 and q[1:]==alone[x] and N0.v(x+m)[:1]==alone[x]: e[q[0]]+=1
                if e and e.most_common(1)[0][1]>=.5*len(some): jump[cm[ord(m)]]=e.most_common(1)[0][0]
        add('pref','s',jump)
        for h in K['H']+(['\u103a\u1039'] if s.sc=='Mymr' else []):
            for r in C:      # a consonant that jumps over the next ones
                e=Counter()
                for x in some:
                    q=S.v(r+h+x)
                    if x!=r and len(alone[x])==1 and len(q)==2 and q[0]==alone[x][0] and q[1] not in(alone[r]+S.v(h)): e[q[1]]+=1
                if e and e.most_common(1)[0][1]>=.6*len(some) and all(S.v(r+h+x)[-1:]==(e.most_common(1)[0][0],) or 1 for x in some):
                    g=e.most_common(1)[0][0]
                    # is it a small form of the second letter instead?
                    if len({S.v(r+h+x)[-1] for x in some if S.v(r+h+x)})<=3: add('rphf','l',{(cm[ord(r)],*hq(h)):g})
                e=Counter()
                for x in some:
                    q=S.v(x+h+r)
                    if x!=r and len(alone[x])==1 and len(q)==2 and q[1]==alone[x][0] and q[0]!=alone[r][:1]: e[q[0]]+=1
                if e and e.most_common(1)[0][1]>=.6*len(some): add('pref','l',{(*hq(h),cm[ord(r)]):e.most_common(1)[0][0]})
        pre={q for f,k,m in s.seeds if k=='l' for q in m}
        # stacked, half and joined pairs
        blw=defaultdict(Counter); half=defaultdict(Counter); lig={}; n=Counter()
        for h in K['H']:
            for a in C:
                for b in C:
                    if (cm[ord(a)],*hq(h)) in pre or (*hq(h),cm[ord(b)]) in pre: continue
                    q=S.v(a+h+b); A,B=alone[a],alone[b]
                    if len(A)!=1 or len(B)!=1: continue
                    if len(q)==1: lig[(cm[ord(a)],*hq(h),cm[ord(b)])]=q[0]
                    elif len(q)==2 and q[0]==A[0] and q[1]!=B[0]: blw[(*hq(h),cm[ord(b)])][q[1]]+=1
                    elif len(q)==2 and q[1]==B[0] and q[0]!=A[0]: half[(cm[ord(a)],*hq(h))][q[0]]+=1
        nb=sum(sum(v.values()) for v in blw.values()); nh=sum(sum(v.values()) for v in half.values()); top=lambda d:{k:v.most_common(1)[0][0] for k,v in d.items()}
        s.info=f'pairs: one glyph {len(lig)}, lower form {nb}, half form {nh}'
        if s.sc in INDIC and s.sc not in STACKS and lig and nh<nb:      # three letters in one glyph, wherever two of them are one already. Learned rules would have to take out one part after the other, and lose sight of what was there
            h=K['H'][0]; one=lambda x: back.get(x); back={cm[ord(c)]:c for c in C}; two=[(back[q[0]],back[q[-1]]) for q in lig if q[0] in back and q[-1] in back]; n3=0
            for a,b,c in dict.fromkeys([(a,b,c) for a,b in two for c in C]+[(c,a,b) for a,b in two for c in C]):
                q=S.v(a+h+b+h+c)
                if len(q)==1: lig[tuple(cm[ord(x)] for x in a+h+b+h+c)]=q[0]; n3+=1
            s.info+=f', three in one glyph {n3}'
        if s.sc in INDIC: 
            add('akhn','l',lig)
            if nh>=nb:
                few={k:v for k,v in top(blw).items() if nb<=.05*(nb+nh) and blw[k][v]>9 and blw[k][v]>.8*sum(blw[k].values())}      # a lower form that only the letters without a joined pair show, like the ra under Devanagari tta: it must be there before the shaper looks for the place of a short i
                add('rkrf','l',few); add('half','l',top(half)); add('blwf','l',top(blw)) if nb>.05*(nb+nh) else 0
            else: add('blwf','l',top(blw))
        else:
            add('akhn','l',lig); add('blwf','l',top(blw))
            if nh>nb:      # where does a vowel sign go that is written before its letter: behind such a form, or before it? Behind it, if the shaper still sees the sign that joins the letters. Then the form has to come later
                e=Counter()
                for a,b in ((R.choice(C),R.choice(C)) for _ in range(300)):
                    for m in K['M']:
                        q=S.v(a+K['H'][0]+b+m); w=S.v(a+K['H'][0]+b)
                        if len(q)==3==len(w)+1 and q[1] not in w: e['late']+=q[0]==w[0] and q[2]==w[1]
                        if len(q)==3==len(w)+1 and q[0] not in w: e['early']+=q[1:]==w
                s.info+=f' vowel sign behind a half form {e["late"]}, before it {e["early"]}'; add(s.late if e['late']>e['early'] else 'half','l',top(half))
        if s.sc in INDIC: s.tune()
    def tune(s):
        """two questions about the early forms. Which letters keep a form that jumps to the front from coming about at all? And does a lower form belong under blwf or under pstf? A shaper picks the main letter of a stack by that, so ask both ways and look which one comes out like the source"""
        S=s.S; cm={**s.cm,**s.CM}; C=s.K['C']; R=random.Random(12); back={cm[ord(c)]:c for c in C}; h=s.K['H'][0]; g=cm[ord(h)]; some=R.sample(C,min(12,len(C)))
        for i,(f,k,m) in enumerate(s.seeds):
            if f!='pref' or k!='l' or hasattr(m,'after'): continue
            bars=[]
            for (a,b),y in m.items():
                if a!=g or b not in back: continue
                r=back[b]; loose=lambda t: b in S.v(t) and y not in S.v(t)
                for x in C:
                    if x==r: continue
                    if loose(x+h+r): bars.append((cm[ord(x)],))
                    elif sum(loose(z+h+x+h+r) for z in some)>.7*len(some): bars.append((g,cm[ord(x)]))
            if bars and len(bars)<.3*len(C): s.seeds[i]=(f,k,learn.Barred(m,bars)); s.info+=f' kept from jumping behind {len(bars)}'
        M=s.K['M']+['']*4; low=[(x,y) for f,k,m in s.seeds if f=='blwf' and k=='l' for x,y in m.items()]
        if len(low)>8: return      # a script with many lower forms: they stand under the letter, there is no question
        for x,y in low:
            c=next((back[q] for q in x if q in back),None)
            if not c: continue
            T=[R.choice(C)+h+c+h+R.choice(C)+R.choice(M) for _ in range(400)]+[R.choice(C)+h+R.choice(C)+h+c+R.choice(M) for _ in range(400)]; sd=s.seeds
            def rate(q): s.seeds=q; Z=s.build(); return sum(Z.v(t)==S.v(t) for t in T)
            q=[(f,k,{a:b for a,b in m.items() if a!=x} if f=='blwf' else m) for f,k,m in sd]; q=[z for z in q if z[2]]; at=next((z for z in q if z[0]=='pstf'),None); q=[(z[0],z[1],{**z[2],x:y}) if z is at else z for z in q] if at else q+[('pstf','l',{x:y})]
            a,b=rate(sd),rate(q); s.seeds=q if b>a+2 else sd; s.info+=f' {y} {"pstf" if b>a+2 else "blwf"} {a} {b}'
    def build(s,pos=None,upto=None):
        n=bare(s.t); L=Layout(n); sc=s.tag
        for q in n['cmap'].tables:
            if q.isUnicode() and q.format!=14:
                for c in s.CM:
                    if c in q.cmap: q.cmap[c]=s.CM[c]
        for f,k,m in s.seeds: m.write(L,feats=(f,),scripts=sc) if hasattr(m,'write') else {'s':L.single,'l':L.liga,'m':L.multiple}[k]({a:list(b) for a,b in m.items()} if k=='m' else m,feats=(f,),scripts=sc)
        for r in s.layers:
            if isinstance(r,tuple): learn.put(L,r[0],s.late,sc,keep=r[1],flag=r[2] if len(r)>2 else 0)
            else: learn.put(L,r,s.late,sc)
        if not L.L['GSUB']: L.single({s.o[1]:s.o[1]},feats=(s.late,),scripts=sc)      # so that the script is known
        if not pos and s.sc=='Hebr': L.markbase({s.cm[0x5b7]:('a',(0,0))},{s.cm[0x5d0]:{'a':(0,0)}},feats=('mark',),scripts=sc)      # a font that places marks: the shaper then leaves letters and points apart
        if pos: pos(L,sc)
        L.finish({g:3 if g in s.marks or g in s.subs else 2 if s.cons and g not in s.cons else 1 for g in s.o[1:]}); s.lay=L
        try: return Ask(Shaper(data(n)),s.o,s.ink)
        except OTLOffsetOverflowError:      # too many loose tables for one font: pack them tightly from here on
            if learn.TIGHT: raise
            learn.TIGHT=True; learn.LIM=600; s.log(' ',s.name,s.sc,'packs its rules tightly from here on',flush=True); return s.build(pos,upto)
    def score(s,N,ss,keep=300):
        ok=0; bad=[]
        for t in ss:
            if N.v(t)==s.S.v(t): ok+=1
            elif len(bad)<keep: bad.append(t)
        return ok/max(1,len(ss)),bad
    def words(s):
        global WORDS
        try: WORDS
        except NameError:
            WORDS=json.load(open('/home/claude/w/rules/words.json'))
            for k,v in (json.load(open(os.environ['MORE'])) if os.environ.get('MORE') else {}).items(): WORDS[k]=sorted({*WORDS.get(k,()),*v})      # words of spelling dictionaries, see dicts.py
        return [w for w in WORDS.get(s.sc,[]) if all(ord(c) in s.cm for c in w)]
    def nr(s): return sum(len(r[0]) if isinstance(r,tuple) else len(r) for r in s.layers)
    def look(s,T):
        z=Counter()
        for t in T:
            for g,k,x,y,a in s.S.raw(t):
                if g in s.ink: z[g,a==0]+=1
        s.marks={g for g,b in z if b and not z[g,False]}; s.seen={g for g,_ in z}; gl=s.t['glyf']; mid=lambda g:(gl[g].yMin+gl[g].yMax)/2*1000/s.t['head'].unitsPerEm
        if s.sc=='Mong':      # consonants, all forms: vowel harmony looks past them. The velars stay, because it is they that change
            C={c for c in s.K['C'] if NAME[ord(c)].split()[-1] not in('QA','GA','HA','KA','GAA','HAA','GHA')}; other=set()
            for t in T[:40000]:
                r=[q for q in s.S.raw(t) if q[0] in s.ink]; ks=sorted({q[1] for q in r})+[len(t)]
                for q in r:
                    cs=[c for c in t[q[1]:min(k for k in ks if k>q[1])] if ord(c) not in(0x180b,0x180c,0x180d,0x180e,0x180f,0x202f)]
                    (s.cons if len(cs)==1 and cs[0] in C else other).add(q[0])
            s.cons-=other
        s.low={g for g in s.marks if mid(g)<150}; s.high={g for g in s.marks if mid(g)>=300}
    def cut(s,t):
        """the syllables of a text. In the nine big Indian scripts a shaper applies 'pres' to one syllable at a time, so a rule there never sees the next one"""
        out=[]; L=s.L_ if hasattr(s,'L_') else setattr(s,'L_',({*s.K['C']},{*s.K['V']}|{*s.K['P']},{*s.K['H']})) or s.L_
        for c in t:
            if not out or c in L[1] or c in L[0] and not (out[-1][-1] in L[2] or out[-1][-1]==J and out[-1][-2:-1] in L[2]) or CAT.get(ord(c),'Cf')[0] in 'NPSZ': out.append(c)
            else: out[-1]+=c
        return out
    def fit(s,T,rounds,W,TE,say=''):
        """layers of rules from nothing, for these texts; stops when a round does not help"""
        if s.late=='pres' and s.sc in INDIC: T=list(dict.fromkeys(q for t in T for q in s.cut(t)))
        s.front=None; s.pre=forward(s) if s.sc=='Soyo' else []
        if s.sc in KINS: kin(s)
        if s.sc in STACKS and (s.sc not in KINS or s.sc=='Newa') and not os.environ.get('NOLIST'):      # a list of whole stacks comes first; it depends on where the shaper puts the letters, so there is one for every set of seeds
            import table; key=(s.late,repr(s.seeds)); s.fronts=getattr(s,'fronts',{}); s.front=s.fronts[key]=s.fronts.get(key) or table.front(s)
        s.layers=s.pre+([s.front] if s.front else []); f0=len(s.layers); best=None; low=s.low|s.subs; plan=[low,s.high] if s.skipping and len(low)>0 else [s.cons] if s.cons else []; tr=[(s.S.k(t),s.S.v(t)) for t in T]
        for it in range(rounds+1):
            N=s.build(); a,b1=s.score(N,W); b,b2=s.score(N,TE); p,b3=s.score(N,s.TP); sc=round((a if W else p)+p+.3*b,5); b1=b1+b3
            s.log(' ',s.name,s.sc,say,'round',it,'words %d %.4f'%(len(W),a),'ordinary %.4f'%p,'wild %.4f'%b,'rules',s.nr(),round(time.time()-s.t0,1),flush=True)
            if best is None or sc>best[0]+1e-9: best=(sc,a,b,len(s.layers),N,(b1,b2),p)
            elif it+f0-best[3]>=2 and not plan: break
            if it==rounds or (not b1 and not b2): break
            P=[]
            for t,(g,v) in zip(T,tr): x=N.g(t); P.append((x,x) if N.v(t)==v else (x,g))
            if it==0 and s.sc in KINS: P=[(x,y if x is y else learn.hold(x,y)) for x,y in P]
            r=None
            while plan:
                skip=plan.pop(0)
                if not skip: continue
                keep=(s.marks|s.subs)-skip; Q=[]
                for x,y in P: u=tuple(g for g in x if g not in skip); Q.append((u,u) if x is y else (u,tuple(g for g in y if g not in skip)))
                r=learn.learn(Q)
                if r: r=(r,frozenset(keep)) if skip is not s.cons else (r,None,2); break
            if not r: r=learn.learn(P)
            if not r: break
            s.layers.append(r)
        s.layers=s.layers[:best[3]]; return best
    def gsub(s,rounds=6,ntest=8000,budget=200):
        import hands
        if (s.name,s.sc) not in hands.SETS: return s.learned(rounds,ntest,budget)
        S=s.S; h=hands.Hand(S,s.name,s.sc); s.S=hands.Undone(S,h); s.learned(rounds,ntest,budget); s.S=S; s.layers=s.layers+[h.close()]; s.hand=1; s.N=s.build(); s.bad=[],[]; return s
    def learned(s,rounds,ntest,budget):
        T=s.texts(15000); s.look(T); RT=random.Random(77); TE=[t for t in (s.rnd(RT) for _ in range(ntest)) if t]; s.TP=[s.plain(RT) for _ in range(ntest)]; W=s.words(); W=random.Random(3).sample(W,16000) if len(W)>16000 else W; T+=W[1::2]; W=W[::2]; T+=list({t for t in (s.everyday(s.R) for _ in range(20000)) if t}) if s.K['H'] and W else []; s.hist=[]; s.seed(); full=s.seeds; R8=random.Random(8)
        jumps=any(f in('rphf','pref') for f,_,_ in full); low={y for f,k,m in full if f in('blwf','pstf') and s.sc in INDIC for y in m.values()}
        F0=R8.sample(T,min(len(T),11000)); t1,p1,w1=s.TP,TE,W; res=[]
        def way(nm,sd,z,split,out,TT,rounds):
            s.seeds=sd; s.skipping=z; learn.SPLIT=split; learn.OUT=out; s.subs=low if z or s.sc in INDIC and 0 else set(); b=s.fit(TT,rounds,W,TE,nm); return b[0],nm,sd,b,s.layers,z,s.subs,split,out
        full_TP=s.TP; s.TP=full_TP[:2000]; TE0=TE; TE=TE[:2000]
        # which way of asking suits this script? tried on a part of the texts
        z0=s.sc not in JOIN and s.sc not in PLAIN and bool(s.K['H']); nm=lambda z,q,o,j=True: ', '.join(['all seeds' if j else 'no jumps']+(['passing over marks'] if z else [])+(['cut apart'] if q else [])+(['left as it was'] if not o else []))
        if s.sc in INDIC:      # do the rules look past a syllable (word beginnings in Bengali)? then they go where the shaper lets them
            two=[]
            for l in ('pres','rlig'): s.late=l; q=way(l,full,False,True,True,F0,3); two.append((q[0],l))
            s.late=max(two)[1]; s.log('  the rules see',{'pres':'one syllable','rlig':'the whole text'}[s.late],two,flush=True)
        known=SOLD+f'{s.name}_{s.sc}.json'; known=book.load(known)['hist'][0][0] if os.environ.get('WARM') and os.path.exists(known) else None      # an earlier run has found the way: go straight to more texts
        if known and known.split(',')[0] in('all seeds','no jumps'):
            j='no jumps' not in known; res=[(0,known,full if j else [q for q in full if q[0] not in('rphf','pref')],None,None,'passing over marks' in known,None,'cut apart' in known or s.sc in KINS,'left as it was' not in known or s.sc in KINS)]; T+=[t for t in dict.fromkeys(s.plain(s.R) if k%3 else s.rnd(s.R) for k in range(int(os.environ['WARM']))) if t]
        else:
          for z in ((False,True) if z0 else (False,)):
            for q in (True,False): res.append(way(nm(z,q,True),full,z,q,True,F0,4))
        best=max(res,key=lambda r:r[0])
        if len(res)>1: res.append(way(nm(best[5],best[7],False),full,best[5],best[7],False,F0,4)); best=max(res,key=lambda r:r[0])
        if jumps and len(res)>1: res.append(way(nm(best[5],best[7],best[8],False),[q for q in full if q[0] not in('rphf','pref')],best[5],best[7],best[8],F0,4)); best=max(res,key=lambda r:r[0])
        s.TP=full_TP; TE=TE0; go=lambda TT,say: way(say,best[2],best[5],best[7],best[8],TT,rounds)
        s.way=best[1]; top=go(T,'all texts'); keep=(top[3],top[4]); s.subs=top[6]; have=set(T); b=top[3]; s.hist=[(best[1],b[1],b[2],b[6])]
        for turn in range(9):
            N=keep[0][4]; s.N=N
            if keep[0][0]>=2.2999 or time.time()-s.t0>budget: break
            more=[]; ok=all_=0
            for _ in range(4):
                new=[t for t in dict.fromkeys((s.rnd if k%2 else s.plain)(s.R) for k in range(12000)) if t and t not in have]; f=[t for t in new if N.v(t)!=s.S.v(t)]; g=[t for t in new if t not in set(f)]; more+=f+s.R.sample(g,min(len(g),len(f)//2+200))
                if len(more)>5000: break
            have.update(more); T=T+more; top=go(T,f'taught again {turn+1} (+{len(more)})'); b=top[3]; s.hist.append((turn+1,b[1],b[2],b[6]))
            gain=b[0]-keep[0][0]
            if gain>0: keep=(b,s.layers)
            if gain<.0006 and turn>0: break
        b,s.layers=keep; s.N=b[4]; s.bad=b[5]; s.log(s.name,s.sc,'DONE',s.way,'words %d %.4f'%(len(W),b[1]),'ordinary %.4f'%b[6],'wild %.4f'%b[2],'rules',s.nr(),'layers',len(s.layers),getattr(s,'info',''),round(time.time()-s.t0,1),flush=True); return s
def show(s,k=6):
    for t in s.bad[0][:k]+s.bad[1][:k]: s.log('   ',t.encode('unicode_escape').decode(),'want',s.S.v(t),'got',s.N.v(t))
def again(n,sc):
    """the answer of an earlier run, ready to use"""
    o=Solver(n,sc); d=book.load(SOLD+f'{n}_{sc}.json'); o.CM,o.seeds,o.layers,o.marks,o.late=d['CM'],d['seeds'],d['layers'],d['marks'],d['late']; o.subs=d.get('subs',set()); o.cons=d.get('cons',set()); o.N=o.build(); return o
def kin(s):
    """which glyphs are forms of the same letter: the source's glyph names say it, up to the first dot"""
    st=lambda g: g.split('.')[0]; learn.KIN.update({g:st(g) for g in s.ink if '.' in g}); learn.BACK.add('tailsoyo'); learn.MUTE.update(st(s.cm[ord(h[0])]) for h in s.K['H'])
    for c in s.K['C']+s.K['V'] if s.sc=='Soyo' else ():
        for g in s.S.v(c+s.K['D'][0]):
            if 'Sub' in g and 'head' not in g: learn.KIN[s.cm[ord(c)]]=st(g)
def forward(s):
    """the shaper puts a letter that is written before a stack behind the stack's last letter. Two steps bring it to the front again"""
    low={y for f,k,m in s.seeds if f=='blwf' for y in m.values()}; base={s.cm[ord(c)] for c in s.K['C']+s.K['V']}|{'uni25CC'}; A=learn.Rules(); B=learn.Rules(); far=4
    for p in [s.cm[ord(c)] for c in s.K['P']]:
        for k in range(far): A.append(learn.Rule({g:(p,g) for g in sorted(base)},(),{**{i:frozenset(low) for i in range(1,k+1)},k+1:frozenset({p})})); B.append(learn.Rule({g:(g,) for g in sorted(low if k else base)},(p,),{**{-i:frozenset(low) for i in range(1,k)},**({-k:frozenset(base)} if k else {}),-k-1:frozenset({p})}))
    return [A,B]
def rate(s,o,n=6000):
    """how many texts o gets right; the texts are the same for everyone"""
    if not getattr(s,'exam',None): R=random.Random(2024); s.exam=[t for t in (s.plain(R) for _ in range(n)) if t],[t for t in (s.rnd(R) for _ in range(n)) if t],s.words()
    p,r,w=(s.score(o.N,q)[0] for q in s.exam); return round((w if s.exam[2] else p)+p+.3*r,5),round(w,4),round(p,4),round(r,4)
def save(s):
    p=SOLD+f'{s.name}_{s.sc}.json'; pt=lambda h: (h[1]+h[3] if s.words() else 2*h[3])+.3*h[2]
    if os.path.exists(p) and os.environ.get('WARM') and not os.environ.get('NEW'):      # keep the better of the two runs, measured on the same texts
        try: a=rate(s,s); b=rate(s,again(s.name,s.sc))
        except Exception as e: s.log('the earlier run cannot be compared',repr(e)[:200]); a,b=(1,),(0,)
        s.log('new',a,'earlier',b)
        if b[0]>=a[0]: s.log('kept the earlier run'); return
    book.dump(dict(name=s.name,sc=s.sc,tag=s.tag,late=s.late,CM=s.CM,seeds=s.seeds,layers=s.layers,marks=s.marks,hist=s.hist,cs=s.cs,extra=s.extra,subs=s.subs,cons=s.cons,hand=getattr(s,'hand',0)),os.environ.get('NEW',SOLD)+f'{s.name}_{s.sc}.json')      # NEW=DIRECTORY/ writes the answer somewhere else
if __name__=='__main__':
    for a in sys.argv[1:]:
        n,sc=a.split(':'); s=Solver(n,sc).gsub(budget=int(os.environ.get('BUDGET','200'))); show(s); save(s)
