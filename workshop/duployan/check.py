"""check.py W|R FONT.ttf N [TESTS..] - holds a finished font against David Corbett's program as he drew it (plain.otf): every text must come out with the same forms, and every form in the same place.
Three things may differ, because our ink is thicker: the room around a word, the gap between signs that don't join, and accents, which sit up to 60 units further out.
N random texts of three kinds are set, and all texts in the files TESTS, which are the tests in his repository (https://github.com/dscorbett/duployan-font , folder tests). Texts with characters that our font lacks are left out"""
import sys,pickle,random,re,time; import uharfbuzz as hb; from fontTools.ttLib import TTFont; from collections import Counter
O='/home/claude/w/out/duployan/'; st,FONT=sys.argv[1:3]; N=int(sys.argv[3]); sh=pickle.load(open(O+st+'.shift','rb'))
class F:
    def __init__(s,p,o): s.f=hb.Font(hb.Face(open(p,'rb').read())); s.o=TTFont(o).getGlyphOrder(); s.e={}; s.cm=set(TTFont(o).getBestCmap())
    def __call__(s,t):
        b=hb.Buffer(); b.add_str(t); b.guess_segment_properties(); hb.shape(s.f,b); x=y=0; r=[]; lo,hi=1e9,-1e9
        for i,p in zip(b.glyph_infos,b.glyph_positions):
            g=i.codepoint
            if g not in s.e: e=s.f.get_glyph_extents(g); s.e[g]=(e.x_bearing,e.x_bearing+e.width) if e and e.width else None
            e=s.e[g]; n=s.o[g] if g<len(s.o) else str(g)
            if n[0]!='_' : r.append((n,x+p.x_offset,y+p.y_offset,x+p.x_offset+(e[0] if e else 0),x+p.x_offset+(e[1] if e else 0)))
            if e: lo=min(lo,x+p.x_offset+e[0]); hi=max(hi,x+p.x_offset+e[1])
            x+=p.x_advance; y+=p.y_advance
        return r,x,y,lo,x-hi
A=F(FONT,O+st+'.otf'); B=F(O+'plain.otf',O+'plain.otf'); C=Counter(); room=[]; bad=[]; t0=time.time()
def test(t,k):
    k_=k
    if not all(ord(c) in B.cm for c in t): C[k,'other characters']+=1; return
    a,b=A(t),B(t); C[k,'all']+=1
    if [z[0] for z in a[0]]!=[z[0] for z in b[0]]: C[k,'other forms']+=1; bad.append((t,'forms',[z[0] for z in a[0]],[z[0] for z in b[0]])); return
    # a drawing moved by dx inside its glyph, so its place has to move back by as much
    e=[(p[1]+sh.get(p[0],0)-q[1],p[2]-q[2],p[0]) for p,q in zip(a[0],b[0]) if p[0] in sh]; w=Counter()
    if any(abs(z[1])>(60 if re.match('u03',z[2]) else 1) for z in e): C[k,'other height']+=1; bad.append((t,'height',e)); return
    q=[z for z in b[0] if z[0] in sh]; cut=[k for k in range(1,len(e)) if abs(e[k][0]-e[k-1][0])>1]      # signs that don't join have their own room, and ours is thicker. So a jump is right where his font has a gap
    if any(min(z[3] for z in q[k:])-max(z[4] for z in q[:k])<100 and not any(re.search(r'u1BCA\d|dtls|dotted|\.Z$|zwnj|25CC',z[0]) for z in q[max(0,k-2):k+2]) for k in cut): C[k_,'other place']+=1; bad.append((t,'place',e)); return
    if a[3]<1e8: room.append((a[3],a[4],b[3],b[4],t))
for p in sys.argv[4:]:
    for l in open(p):
        if l[0] in '#\n': continue
        test(''.join(chr(int(c,16)) for c in l.split(':')[0].split()),'his tests')
R=random.Random(3); L=[chr(c) for c in range(0x1bc02,0x1bc7d) if not 0x1bc6a<c<0x1bc70]; S=[chr(c) for c in (0x1bc9d,0x1bc9e,0x1bca0,0x1bca1,0x1bca2,0x1bca3)]; M=[chr(c) for c in sorted(B.cm) if 0x300<=c<0x370]
for i in range(N): test(''.join(R.choice(L) for _ in range(R.randint(1,9))),'random words')
for i in range(N): test(' '.join(''.join(R.choice(L) for _ in range(R.randint(1,5))) for _ in range(R.randint(2,4))),'several words')
for i in range(N): test(''.join(R.choice(L)+(R.choice(S) if R.random()<.3 else '')+(R.choice(M) if R.random()<.1 else '') for _ in range(R.randint(1,6))),'random words with signs')
for k in ('his tests','random words','several words','random words with signs'): print(st,k,{b:v for (a,b),v in C.items() if a==k})
for i,w in ((0,'left'),(1,'right')): v=sorted(z[i] for z in room); u=sorted(z[i+2] for z in room); q=lambda v:(v[0],v[len(v)//50],v[len(v)//2],v[-len(v)//50],v[-1]); print(w,'free space',q(v),'his',q(u))
print('sideways, at most',Counter(10*round((max(z[0] for z in b[2])-min(z[0] for z in b[2]))/10) for b in bad if b[1]=='place'))
for b in [b for b in bad if len(b[0])>1][-14:]: print(' '.join('%X'%ord(c) for c in b[0]),*b[1:])
print(round(time.time()-t0,1))
