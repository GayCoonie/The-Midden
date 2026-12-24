"""sch.py STYLE MAIN.ttf OUT.ttf VERSION - the Scholar file of a family: its Latin, Greek, Coptic and Cyrillic, all of MUFI and the scholars' Greek at their own codepoints.
Three ways to make a character: take the one the main file has (HERE, SAMEAS), set letter + marks with the font's own rules (texts()), or ink a new one from the family's own pen paths or from a page picture (NEW)."""
import sys,os,re,time,pickle; WAS=os.getcwd(); A_=[os.path.join(WAS,a) for a in sys.argv[2:4]]; st=sys.argv[1]; ver=sys.argv[4]
sys.path[:0]=['/home/claude/w/pua/scholar','/home/claude/w/pua/trace','/home/claude/w/pua']
from parts import *; from render import inked; import hands
from ttf import Builder
from spacing import SIDE
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables import _g_l_y_f
import uharfbuzz as hb
from plan_tab import CSVN,LET,WIKI,HERE,C as CAT_
import greek_list as GR
T0=time.time(); log=lambda *a: print('%6.1f'%(time.time()-T0),*a,flush=True)
HAND=os.environ.get('HAND',''); FA=F[st]; m_=SIDE[st]; XH,CAP=FA.xh,FA.cap
main=TTFont(A_[0],recalcBBoxes=False,recalcTimestamp=False); cm=main.getBestCmap(); gs=main['glyf']; hm=main['hmtx'].metrics; HF=hb.Font(hb.Face(hb.Blob.from_file_path(A_[0]))); GO=main.getGlyphOrder()
BO={}
def box(n):
    if n not in BO: q=gs[n]; BO[n]=(q.xMin,q.yMin,q.xMax,q.yMax) if q.numberOfContours else None
    return BO[n]
# ---------------------------------------------------------------- the texts: letter + marks
o_,ac,gr,ma,br,di,db,dbel,dot,cu,ri,ci,vl='̨','́','̀','̄','̆','̈','̋','̣','̇','̉','̊','̂','̍'
MARKW={'OGONEK':o_,'ACUTE':ac,'ACUTE ACCENT':ac,'DOUBLE ACUTE':db,'DOT ABOVE':dot,'DOT BELOW':dbel,'DIAERESIS':di,'CURL':cu,'MACRON':ma,'BREVE':br,'CURLY BAR ABOVE':'\uF1CC','VERTICAL LINE ABOVE':vl,'RING ABOVE':ri,'CIRCUMFLEX':ci}
SM={'A':'ͣ','E':'ͤ','I':'ͥ','O':'ͦ','U':'ͧ','V':'ͮ','W':'\uF03C'}
SCAP=dict(zip('BDFGHKLMNPRST','ʙᴅꜰɢʜᴋʟᴍɴᴘʀꜱᴛ'))
LIGS={'AA':'Ꜳꜳ','AO':'Ꜵꜵ','AU':'Ꜷꜷ','AV':'Ꜹꜹ','AY':'Ꜽꜽ','OO':'Ꝏꝏ','OE':'Œœ','YY':'Ꝡꝡ','PP':'\uEEDD\uEED6','UU':'\uE8C6\uE8C7','AE':'Ææ'}
BASEW={'D ROTUNDA':'Ꝺꝺ','INSULAR F':'Ꝼꝼ','INSULAR V (VEND)':'Ꝩꝩ','R ROTUNDA':'Ꝛꝛ','UNCIAL M':'\uF11A\uF225','LONG S':'ſſ','SEMI-CLOSED INSULAR F':'\uF21B\uF21B','CLOSED INSULAR F':'\uF207\uF207','M UNCIAL FORM':'\uF11A\uF23C','DOTLESS I':'ıı','THORN':'Þþ','EA':'EA','EU':'EU'}
def text(n):
    """name of a letter with marks -> letter + marks"""
    k=re.match(r'LATIN (SMALL|CAPITAL) (?:LETTER|LIGATURE) (.+?) WITH LATIN SMALL LETTER (.) ABOVE$',n)
    if k: return (k[2].lower())+SM[k[3]]
    k=re.match(r'LATIN LETTER SMALL CAPITAL (.) WITH (DOT ABOVE|DOT BELOW)$',n)
    if k: return SCAP[k[1]]+MARKW[k[2]]
    k=re.match(r'LATIN (SMALL|CAPITAL) (LETTER|LIGATURE) (.+?) WITH (.+)$',n)
    if not k: return None
    low=k[1]=='SMALL'; b=k[3]; w=k[4].split(' AND '); 
    if b in('EA','EU'): return b[0].lower()+'᷍'+b[1].lower()
    if w[0]=='STROKE' and b=='O': base='ø' if low else 'Ø'; w=w[1:]
    elif w[0]=='STROKE' and b=='AV': base='ꜻ' if low else 'Ꜻ'; w=w[1:]
    elif b in LIGS and (k[2]=='LIGATURE' or b=='AE'): base=LIGS[b][low]
    elif b in BASEW: base=BASEW[b][low]
    elif len(b)==1: base=b.lower() if low else b
    else: return None
    if not all(x in MARKW for x in w): return None
    return base+''.join(MARKW[x] for x in w)
TX=dict(LET); TX.update(GR.G); STROKE_=set()
for c,n in CSVN.items():
    if c in HERE: continue
    t=text(n)
    if t: TX[c]=t
TX.update({0xE8DD:'į'.replace('į','ı̨'),0xF23E:'\uF23C'+ac})
for c in(0xE8D5,0xE8D7): TX.pop(c,None)
# the bar through the stem and other strokes are drawn below
SPECIAL={c:t for c,t in TX.items() if any(x in t for x in '̶̵') or '-' in t}
for c in SPECIAL: TX.pop(c)
# ---------------------------------------------------------------- a character of the main file at one more place
SAMEAS={0xE8A3:0xE519,0xE8BB:0xE509,0xE8C1:0xE50E,0xE8C2:0xE50F,0xE8C3:0xE510,0xE8C5:0xE511,0xE8DE:0xE502,0xE8DF:0xE503,0xF10E:0xF10B,0xF130:0xEE2E,0xEEDC:0xA729,0xF142:0x2E52,0xF1BE:0x2C7D,0xF1D2:0x2E4B,0xF1DB:0x2E19,0xF1E0:0x2E4C,0xF1E1:0x2E4D,0xF232:0xAB57,0xF700:0x2013,0xF701:0x23D1,0xF702:0x23D3,0xF703:0x23D2,0xF70A:0xD7,0xF714:0x2227,0xF72E:0x23D4,0xF00B:0x304,0xF00D:0x305}
SAMEAS.update({c:u for c,u in GR.SAME.items()})
SAMEAS.update({0xEC3B:0x2980})
MISS=[('%X'%c,'%X'%u) for c,u in SAMEAS.items() if u not in cm]
if MISS: print('the main file has no',MISS)
# ---------------------------------------------------------------- new ink
PICS=pickle.load(open('/tmp/sch/pics.pkl','rb')); NEW={}; TR={}
def tr(c,**k):
    """from the page picture, with the habits of the hand"""
    r=sign(st,c,**k)
    if HAND and r['cls']=='LGX': r['ss']=hands.take(HAND,r['ss'],c)[0]
    return r
import parts
_pic=parts.pic; parts.pic=lambda c,clean=True: PICS[c] if c in PICS else _pic(c,clean)
def P(*p,w=1.0,s=1,e=1): return S([(float(a),float(b),w) for a,b in p],STROKE,s,e)
def onto(ch,*ss,hs=None): q=g(st,ch); return ink(list(q.s)+list(ss),hs=hs or q.hs,adv=q.adv)
def fuse(s,k=1.0):
    """letters that share a stem: the last stem of one is the first of the next"""
    q=[g(st,ch) for ch in s]; ss=list(q[0].s); r=FA.box(q[0])[2]; 
    for z in q[1:]: b=FA.box(z); d=r-b[0]-2*FA.nx*k; ss+=sh(z.s,lambda x,y:(x+d,y)); r=b[2]+d
    return ink(ss,hs=q[0].hs)
def bx(ch): return FA.box(g(st,ch))
E_=lambda c:'\uE000'
b=bx('i'); xm=(b[0]+b[2])/2; NEW[0xE8A1]=onto('i',P((xm-150,XH*.36),(xm+150,XH*.36),w=.6),P((xm-150,XH*.60),(xm+150,XH*.60),w=.6))
b=bx('ȷ'); xs=b[2]-FA.nx; NEW[0xE8A2]=onto('j',P((xs-150,XH*.36),(xs+150,XH*.36),w=.6),P((xs-150,XH*.60),(xs+150,XH*.60),w=.6))
b=bx('v'); NEW[0xE8BC]=onto('v',P((b[2]-200,XH*.66),(b[2]+85,XH*.70),w=.5),P((b[2]-150,XH*1.10),(b[2]+135,XH*1.14),w=.5)); NEW[0xE8BA]=onto('v',P((b[0]-20,XH*.42),(b[0]+120,XH*.72),(b[0]+215,XH*1.17),w=.7))
b=bx('x'); NEW[0xE8BD]=onto('x',P((b[0]-20,XH*.52),(b[0]+110,XH*.78),(b[0]+205,XH*1.22),w=.7)); NEW[0xE8BE]=onto('x',P((b[2]-190,-150),(b[2]-120,60),(b[2]+15,190),w=.7)); NEW[0xE8CE]=onto('x',P((b[2]-270,150),(b[2]-20,235),w=.75),P((b[2]-225,25),(b[2]+45,110),w=.75))
for c,s in {0xE8C6:'UU',0xE8C7:'uu',0xE8C8:'UE',0xE8C9:'ue',0xE8B3:'qꝛ',0xE8BF:'qꝫ'}.items(): NEW[c]=fuse(s)
b=bx('q'); NEW[0xE8B4]=onto('q',P((b[0]+70,-190),(b[0]+150,60),(b[0]+290,XH+150),w=.7)); b=bx('ſ'); NEW[0xE8B8]=onto('ſ',P((b[0]+20,-190),(b[0]+130,40),(b[0]+300,XH+20),w=.7))
b=bx('þ'); xs=b[0]+FA.nx; NEW[0xF149]=onto('þ',P((xs-150,XH+70),(xs+170,XH+235),w=.7)); NEW[0xE7A2]=onto('þ',P((xs-165,XH+165),(xs+235,XH+165),w=.7))
for c,ch in {0xE44D:'b',0xE491:'d',0xE517:'h',0xE7C3:'k',0xE5B1:'l'}.items():
    b=bx(ch); up=[p for q in g(st,ch).s for p in q.p if p[1]>XH+120]; xs=sum(p[0] for p in up)/max(1,len(up)) if up else b[0]+FA.nx; w=(190,150) if ch!='d' else (190,120); NEW[c]=onto(ch,P((xs-w[0],XH+165),(xs+w[1]+(60 if ch in 'bhk' else 0),XH+165),w=.7))
b=bx('f'); up=[p for q in g(st,'f').s for p in q.p if XH+20<p[1]<XH+150]; xs=min(p[0] for p in up) if up else b[0]+FA.nx; NEW[0xE79E]=onto('f',P((xs-150,XH+165),(xs+165,XH+165),w=.6))
b=bx('n'); NEW[0xE7B2]=onto('n',P((b[0]-70,XH*.48),(b[2]+70,XH*.48),w=.6)); b=bx('v'); NEW[0xE74E]=onto('v',P((b[0]-20,XH*.52),(b[2]+20,XH*.52),w=.6)); b=bx('y'); NEW[0xE77B]=onto('y',P((b[0]-20,XH*.42),(b[2]+20,XH*.42),w=.6))
NEW[0xE7E4]=tr(0xE7E4)
for c in(0xF160,0xF161,0xF1E7,0xF1F0): NEW[c]=tr(c,cls='LGX')
for c in(0xE734,0xE735,0xE8B7,0xF126,0xF128): NEW[c]=tr(c)
for c in range(0xF2E7,0xF2FC): 
    if c not in HERE: NEW[c]=tr(c,cls='LGX')
NEW[0xF2FD]=tr(0xF2FD,cls='LGX')
NEW[0xF1FA]=tr(0xF1FA,cls='LGX')
NEW[0xEF0C]=sc(st,'Q'); NEW[0xF1BF]=sup(st,'X')
for c,ch in {0xF012:'b',0xF017:'f',0xF025:'p',0xF03C:'w'}.items(): NEW[c]=comb(st,ch)
Y_=XH+58; NEW[0xF03B]=ink([P((-110,Y_+190),(-30,Y_+205),(110,Y_+195)),P((10,Y_+200),(-62,Y_+110),(-45,Y_+22),(20,Y_),(90,Y_+28))],hs=.56,adv=0,mark='top')
NEW[1]=ink([P((-165,0),(165,0),w=.7)],adv=0)
# Greek
from derive import Gl
def mir(ch):
    if FA.glyph(ord(ch)) is None: q=g(st,'ı') if ch=='ι' else Gl(420,[P((60,XH),(52,170),(110,30),(210,0),(320,50),(365,190),(350,XH))])
    else: q=g(st,ch)
    b=FA.box(q); return sh(q.s,lambda x,y:(b[0]+b[2]-x,y)),q
for c,ch,below in((0xE1A0,'Ι','breve'),(0xE1A1,'ι','tilde'),(0xE1A2,'Υ','breve'),(0xE1A3,'υ','tilde')):
    ss,q=mir(ch); b=FA.box(q); x=(b[0]+b[2])/2; y=-120
    NEW[c]=ink(ss+[P((x-125,y+35),(x-60,y-35),(x+60,y-35),(x+125,y+35),w=.7) if below=='breve' else P((x-140,y-25),(x-60,y+25),(x+50,y-20),(x+140,y+30),w=.7)],hs=q.hs,adv=q.adv)
rg=lambda cx,cy,r,w=.7:S([(cx+r*math.cos(2*math.pi*i/20),cy+r*math.sin(2*math.pi*i/20),w) for i in range(20)],STROKE,0,0,CLOSED)
NEW[0xEC3E]=ink([rg(130,250,100),rg(400,250,100)]); NEW[0xEC3C]=ink([P((0,200),(300,200),w=.9),S([(70,380,44)],DOT),S([(230,380,44)],DOT)]); NEW[0xEC3D]=ink([P((0,-120),(120,60),(240,-120),w=.7)])
NEW[0xEC60]=ink([P((0,160),(260,160),w=.8),P((130,30),(130,290),w=.8),P((0,500),(260,500),w=.8),P((130,370),(130,630),w=.8)]); NEW[0xEC70]=ink([S([(60,90,46)],DOT),S([(60,420,46)],DOT),S([(260,255,46)],DOT)])
co=lambda sx,sy:ink([P((0 if sx>0 else 230,CAP if sy>0 else 0),(230 if sx>0 else 0,CAP if sy>0 else 0),w=.7),P((0 if sx>0 else 230,CAP if sy>0 else 0),(0 if sx>0 else 230,CAP-260 if sy>0 else 260),w=.7)])
NEW.update({0xEC6C:co(1,1),0xEC6D:co(-1,1),0xEC6E:co(1,-1),0xEC6F:co(-1,-1)}); NEW[0xEC5E]=ink([P((0,430),(190,250),(0,70),w=.8)]); q=g(st,'n'); b=FA.box(q); NEW[0xEC72]=ink(mir('n')[0],hs=q.hs,adv=q.adv)
Y_=FA.asc-CAP*.62; NEW[0xEC5B]=ink([S([(150+88*math.cos(2*math.pi*i/20),Y_+90+88*math.sin(2*math.pi*i/20),.7) for i in range(20)],STROKE,0,0,CLOSED),P((60,Y_+300),(95,Y_+215),(150,Y_+178),(205,Y_+215),(240,Y_+300),w=.7)])
OPEN=[c for c in GR.EXTRA if c not in NEW and c not in SAMEAS and c!=0xEC4A]      # shapes that no picture was to be had for
GL=inked(st,NEW,'sch'); log('inked',len(GL)); bad=[c for c in GL if not len(GL[c].x)]; assert not bad,bad
# ---------------------------------------------------------------- set with the font's own rules
B=Builder(); ng=lambda c:'s.'+(c if isinstance(c,str) else '%04X'%c); NB={}; ADV={}
for c,q in GL.items():
    r=NEW[c]; x0,x1=int(q.x.min()),int(q.x.max())
    if r.get('mark') or c==1: B.add(ng(c),q,0,() if c==1 else (c,),-215 if c!=1 and st=='W' else -270 if c!=1 else 0); d=B.box[ng(c)]; NB[ng(c)]=d; continue
    a=m_; B.add(ng(c),q,x1-x0+2*a,(c,),a-x0)
for n,b in B.box.items(): BO[n]=b
def shape(s):
    b=hb.Buffer(); b.add_str(s); b.guess_segment_properties(); hb.shape(HF,b); x=0; r=[]
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        n=GO[i.codepoint]
        if n=='.notdef': raise KeyError(s)
        if box(n): r.append((n,x+p.x_offset,p.y_offset))
        x+=p.x_advance
    return r,x
SMALLW='\uF03C'
def compose(s):
    if s[0] in '\uE8C6\uE8C7':      # a new letter: the marks stand over its middle as over a wide letter of the font
        n=ng(ord(s[0])); like='Ꝏ' if s[0]=='\uE8C6' else 'ꝏ'; r,_=shape(like+s[1:]); b0=box(r[0][0]); b=box(n); d=(b[0]+b[2]-b0[0]-b0[2])/2; return [(n,0,0)]+[(k,x+d,y) for k,x,y in r[1:]],B.met[n][0]
    if s.endswith(SMALLW): r,w=shape(s[:-1]+'ͮ'); k,x,y=r[-1]; n=ng(0xF03C); u,v=box(k),box(n); return r[:-1]+[(n,x+(u[0]+u[2]-v[0]-v[2])/2,y+u[1]-v[1])],w
    for a in(dot,di):
        if a+ac in s:      # dots with the accent beside them, as MUFI has it
            i=s.index(a+ac); head=s[:i]; r,w=shape(head+'\u034F'+a); r2,_=shape(head+'\u034F'+ac); k,x,y=r[-1]; k2,x2,y2=r2[-1]
            if len(r)!=len(r2) or k==k2: break
            u,v=box(k),box(k2); wd=u[2]-u[0]; wa=v[2]-v[0]; gap=20 if a==dot else 6; tot=wd+gap+wa; cx=x+(u[0]+u[2])/2; return r[:-1]+[(k,x+cx-tot/2-(x+u[0]),y),(k2,cx+tot/2-wa-v[0],y2)],w
    return shape(s)
CO={}
for c,s in sorted(TX.items()):
    if c in GL: continue
    try: CO[c]=compose(s)
    except KeyError as e: print('no rule for','%X'%c,s,e)
def put(c,parts,w): CO[c]=(parts,w)
# diagonal dots
for c,ch in((0xE8D5,'a'),(0xE8D7,'o')): r,w=shape(ch+'\u034F'+dot); k,x,y=r[-1]; u=box(k); d=(u[2]-u[0])*.62; put(c,r[:-1]+[(k,x-d,y-10),(k,x+d,y+d*1.35)],w)
# bars on the ligatures of h, k with long s
for c,a in((0xE7C7,0xEBAD),(0xE7C8,0xEBAE)): n=cm[a]; b=box(n); put(c,[(n,0,0),(ng(1),b[0]+(b[2]-b[0])*.26,XH+165)],hm[n][0])
hi=round(FA.asc-XH-20); n=cm[0x304]; put(0xF00A,[(n,0,hi)],0); n=cm[0x305]; put(0xF00C,[(n,0,hi)],0); put(0xF1C5,[(cm[0x1DCE],0,hi)],0); put(0xF1CA,[(cm[0x307],0,hi)],0)
put(0xF00B,[(cm[0x304],0,0)],0); put(0xF00D,[(cm[0x305],0,0)],0); FIXED=(0xF00A,0xF00B,0xF00C,0xF00D,0xF1C5,0xF1CA)      # 'with fixed height' and 'in high position': at one height over every letter, low or tall
for c,l in zip(range(0xF7B2,0xF7B7),'VXLCD'): r,w=shape(l+'̅'); k,x,y=r[-1]; put(c,r[:-1]+[(k,x,y+55)],w)
n=cm[0x2CA9]; b=box(n); k=NB[ng(1)]; put(0xEC4A,[(n,0,0),(ng(1),(b[0]+b[2]-k[0]-k[2])/2,XH*.40)],hm[n][0])
# metre: the accent stands over the sign
def over(c,base,mark):
    n=cm[base]; b=box(n); k=cm[mark]; u=box(k); y=max(b[3]+70,330)-u[1]; put(c,[(n,0,0),(k,(b[0]+b[2])/2-(u[0]+u[2])/2,y)],hm[n][0])
AN={0xF704:(0x2013,0x301),0xF705:(0x2013,0x300),0xF706:(0x23D1,0x301),0xF707:(0x23D1,0x300),0xF708:(0x23D3,0x301),0xF709:(0x23D3,0x300),0xF70B:(0xD7,0x301),0xF70C:(0xD7,0x300),0xF715:(0x2013,0x30B),0xF716:(0x2013,0x30F),0xF717:(0x23D1,0x30B),0xF718:(0x23D1,0x30F),0xF719:(0xD7,0x30B),0xF71A:(0xD7,0x30F),0xF71B:(0x23D4,0x301),0xF71C:(0x23D4,0x30B)}
for c,(a,b) in AN.items(): over(c,a,b)
# capitals with a small iota beside them
for c,s in GR.REDUCED.items(): r,w=shape(s[:-1]); z,w2=shape('ι'); put(c,r+[(z[0][0],w+z[0][1]-m_*.5,0)],w+w2-m_*.5)
CO[0xE1B8]=shape('M\u0304'); [CO.pop(c,None) for c in(0xEAF0,0xEAF2,0xEAF3)]      # MUFI's letters stand on the four places that both sets have, ss20 gives the Greek ones (found by the Fieldhand thread)
TAKE={c:cm[c] for c in HERE if c in cm}; TAKE.update({c:cm[u] for c,u in SAMEAS.items() if u in cm and c not in FIXED})
have=set(TAKE)|set(CO)|{c for c in GL if c!=1}; want=WIKI|set(CSVN)|GR.ALL; print('wanted',len(want),'made',len(want&have),'missing',['%X'%c for c in sorted(want-have)],'extra',['%X'%c for c in sorted(have-want)]); print('no picture for',[GR.EXTRA[c] for c in OPEN])
MU=WIKI|set(CSVN); GRK={c for c in GR.ALL if c in MU}      # four Greek codepoints that MUFI has as well
# ---------------------------------------------------------------- the file
R_=[(0x20,0x24F),(0x250,0x2FF),(0x300,0x36F),(0x370,0x3FF),(0x400,0x52F),(0x1AB0,0x1AFF),(0x1C80,0x1C8F),(0x1D00,0x1DFF),(0x1E00,0x1FFF),(0x2000,0x209F),(0x20A0,0x20CF),(0x20D0,0x20FF),(0x2100,0x214F),(0x2150,0x218F),(0x2190,0x21FF),(0x2200,0x22FF),(0x2300,0x23FF),(0x25A0,0x25FF),(0x2609,0x2613),(0x2619,0x261F),(0x263D,0x2653),(0x2669,0x266F),(0x2720,0x2721),(0x2763,0x2767),(0x27E6,0x27EF),(0x2980,0x2998),(0x2C60,0x2C7F),(0x2C80,0x2CFF),(0x2DE0,0x2DFF),(0x2E00,0x2E7F),(0xA640,0xA69F),(0xA700,0xA7FF),(0xAB30,0xAB6F),(0xFB00,0xFB06),(0xFE00,0xFE0F),(0xFE20,0xFE2F),(0xFEFF,0xFEFF),(0xFFFC,0xFFFD),(0x10140,0x101CF),(0x10780,0x107BF),(0x1DF00,0x1DFFF)]
keep={c for c in cm if any(a<=c<=b for a,b in R_)}; use={n for n in TAKE.values()}|{k for p,_ in CO.values() for k,_,_ in p if not k.startswith('s.')}
o=subset.Options(); o.layout_features=['*']; o.glyph_names=False; o.name_IDs=['*']; o.name_languages=['*']; o.notdef_outline=True; o.recalc_bounds=False; o.recalc_timestamp=False; o.legacy_kern=True; o.ignore_missing_glyphs=True; o.drop_tables=[]; o.passthrough_tables=True
s=subset.Subsetter(o); s.populate(unicodes=keep,glyphs=sorted(use)); s.subset(main); log('subset',len(main.getGlyphOrder()))
gl=main['glyf']; mt=main['hmtx'].metrics; order=main.getGlyphOrder()[:]; new=[]
for n in B.order:
    if n=='.notdef': continue
    gl.glyphs[n]=_g_l_y_f.Glyph(B.raw[n]); mt[n]=B.met[n]; new.append(n)
def cglyph(parts,adv,n):
    q=_g_l_y_f.Glyph(); q.numberOfContours=-1; q.components=[]; u=None
    for k,(s_,x,y) in enumerate(parts):
        k_=_g_l_y_f.GlyphComponent(); k_.glyphName=s_; k_.x,k_.y=round(x),round(y); k_.flags=0x0404 if k==0 else 0x0004; q.components.append(k_); b=box(s_); b=(b[0]+k_.x,b[1]+k_.y,b[2]+k_.x,b[3]+k_.y); u=b if u is None else (min(u[0],b[0]),min(u[1],b[1]),max(u[2],b[2]),max(u[3],b[3]))
    q.xMin,q.yMin,q.xMax,q.yMax=u; gl.glyphs[n]=q; mt[n]=(round(adv),q.xMin); BO[n]=u; new.append(n)
gone=[c for c,(p,_) in CO.items() if any(k not in gl.glyphs for k,_,_ in p)]; assert not gone,[('%X'%c,CO[c]) for c in gone][:5]
for c,(p,w) in CO.items(): cglyph(p,w,'c.%04X'%c)
order+=new; main.setGlyphOrder(order); gl.glyphOrder=order
add={c:n for c,n in TAKE.items()}; add.update({c:ng(c) for c in GL if c!=1}); add.update({c:'c.%04X'%c for c in CO}); assert all(n in gl.glyphs for n in add.values())
GX={}
for c in GRK:      # the Greek ones of the four: a switch in the font gives them
    p,w=compose(GR.G[c]); cglyph(p,w,'g.%04X'%c); GX[c]='g.%04X'%c
order+=[n for n in new if n not in order]; main.setGlyphOrder(order); gl.glyphOrder=order
for t in main['cmap'].tables:
    if t.format in(4,12): 
        for c in [c for c in t.cmap if 0xE000<=c<=0xF8FF or c>=0xF0000]: t.cmap.pop(c)
        t.cmap.update({c:n for c,n in add.items() if t.format==12 or c<0x10000})
gd=main['GDEF'].table.GlyphClassDef.classDefs; ZERO={c for c in add if mt[add[c]][0]==0}
for n in new: gd[n]=3 if mt[n][0]==0 and n!='s.0001' else 1
from assemble import joinfeature,sortfeatures
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
t=TTFont(sfntVersion='\0\1\0\0'); t.setGlyphOrder(order); t['cmap']=main['cmap']
marks=[c for c in ZERO if add[c].startswith(('s.','c.'))]; fea=['languagesystem DFLT dflt;']
r,_=shape('x'+ac); y0=r[-1][2]+box(r[-1][0])[1]      # where a sign begins over x
for c in marks: b=box(add[c]); fea.append('markClass %s <anchor %d %d> @%s;'%(add[c],(b[0]+b[2])/2,*((0,'F') if c in FIXED else (XH+58,'S'))))
let=[n for c,n in cm.items() if n in gl.glyphs and mt[n][0]>0 and (0x41<=c<=0x5A or 0x61<=c<=0x7A or 0xC0<=c<=0x24F or 0x391<=c<=0x3C9 or 0x1E00<=c<=0x1EFF or 0xA720<=c<=0xA7BF) and box(n)]+[add[c] for c in add if mt[add[c]][0]>0 and 0xE000<=c<=0xF23F]
let=sorted(set(let)); fea.append('feature mark { lookup Smk {'); fea+=['pos base %s <anchor %d %d> mark @S;'%(n,(box(n)[0]+box(n)[2])/2,max(box(n)[3],XH)+58) for n in let]; fea.append('} Smk; lookup Fmk {'); fea+=['pos base %s <anchor %d 0> mark @F;'%(n,(box(n)[0]+box(n)[2])/2) for n in let]; fea.append('} Fmk; } mark;')
fea.append('feature ss20 { '+' '.join('sub %s by %s;'%(add[c],GX[c]) for c in sorted(GX))+' } ss20;')
addOpenTypeFeaturesFromString(t,'\n'.join(fea),tables=['GSUB','GPOS'])
for tag in('GSUB','GPOS'):
    a=main[tag].table; k={i:r.FeatureTag for r in t[tag].table.FeatureList.FeatureRecord for i in r.Feature.LookupListIndex}
    for i,l in enumerate(t[tag].table.LookupList.Lookup): joinfeature(main,k[i],l,tag)
    a.LookupList.LookupCount=len(a.LookupList.Lookup); sortfeatures(a)
fam=main['name'].getDebugName(1); full=fam+' Scholar'
for r in main['name'].names:
    s_=r.toUnicode(); ps=fam.replace(' ','')
    if r.nameID in(1,16): r.string=full
    elif r.nameID==4: r.string=s_.replace(fam,full,1)
    elif r.nameID==5: r.string='Version '+ver+' beta'
    elif r.nameID==6: r.string=s_.replace(ps,ps+'Scholar',1)
    elif r.nameID==3: r.string=ver+';COON;'+ps+'Scholar-Regular'
    elif r.nameID==10: r.string=f'{full}: the Latin, Greek, Coptic and Cyrillic of {fam} with the private-use characters of the Medieval Unicode Font Initiative (MUFI) and of scholars’ Greek (New Athena Unicode, Antioch, Alphabetum, Cardo), at their own codepoints.'
main['head'].fontRevision=float(ver); mx=main['maxp']; mx.numGlyphs=len(order); mx.maxComponentDepth=4; mx.maxComponentElements=8; mx.maxPoints=max(mx.maxPoints,B.mp); mx.maxContours=max(mx.maxContours,B.mc); mx.maxCompositePoints=4*mx.maxPoints if 4*mx.maxPoints<65535 else 65535; mx.maxCompositeContours=max(mx.maxCompositeContours,4*mx.maxContours)
O2=main['OS/2']; bb=[b for b in BO.values() if b]; hd=main['head']; hd.yMax=max(hd.yMax,*(box(n)[3] for n in new)); hd.yMin=min(hd.yMin,*(box(n)[1] for n in new)); O2.usWinAscent=max(O2.usWinAscent,hd.yMax); O2.usWinDescent=max(O2.usWinDescent,-hd.yMin); O2.recalcUnicodeRanges(main,pruneOnly=False)
main.save(A_[1]); log(A_[1],len(order),'glyphs',len(main.getBestCmap()),'characters',os.path.getsize(A_[1]))
pickle.dump({c:n for c,n in add.items()},open(f'/tmp/sch/made_{st}{HAND}.pkl','wb'))
