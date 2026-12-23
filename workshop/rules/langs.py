"""langs.py - does a source font draw anything differently when it is told the language? Only what comes out of texts is looked at."""
from auto import *
LANG='ur sd ks ku fa ms jv ha wo pa ug uz ky az kk tr ota ps bal brh skr pnb mr ne sa hi kok mai bho new gu as bn mni mnw shn ksw kht phk aio kjp blk pi my lo th km kdt lis he yi jbo syr aii cld arc tru nqo ff rhg bg sr mk ro mo ru uk ce kv cv os ba tt sah tyv xal mn sxu sjo mnc cop am ti gez byn sgw har ta te kn ml si tcy kfa saz bo dz lad adx man dv bax ban su mad mak bug bbc btk rej lif lep mjx hnn bku tbw tl eo pl cs sk hu nl ca lv lt et de el grc vi zh ja ko hoc sat unr'.split()
import uharfbuzz as hb
def ask(S,t,lang,feat=None):
    b=hb.Buffer(); b.cluster_level=hb.BufferClusterLevel.MONOTONE_CHARACTERS; b.add_str(t); b.guess_segment_properties()
    if lang: b.language=lang
    hb.shape(S.f,b,feat or {}); return tuple((i.codepoint,p.x_offset,p.y_offset) for i,p in zip(b.glyph_infos,b.glyph_positions))
def one(a):
    n,sc=a; s=Solver(n,sc); R=random.Random(3); T=[chr(c) for c in s.cs]+['\u200d'*i+chr(c)+'\u200d'*j for c in s.cs for i in(0,1) for j in(0,1) if i+j] +[s.plain(R) for _ in range(500)]+[s.rnd(R) for _ in range(500)]; T=[t for t in T if t]; S,_=src(n); out=[]; base={t:ask(S,t,'und') for t in T}
    for l in LANG:
        d=[t for t in T if ask(S,t,l)!=base[t]]
        if d: out.append((l,len(d),[t for t in d[:3]]))
    fe=[]
    for f in 'aalt salt ss01 ss02 ss03 ss04 ss05 ss06 ss07 ss08 ss09 ss10 cv01 cv02 cv03 cv04 cv05 cv06 cv07 cv08 cv09 cv10 swsh hist hlig dlig cswh titl jalt zero frac onum lnum tnum pnum subs sups smcp c2sc case nalt ordn trad vert falt'.split():
        d=[t for t in T if ask(S,t,'und',{f:1})!=base[t]]
        if d: fe.append((f,len(d),d[:2]))
    return n,sc,out,fe
from multiprocessing import Pool as MP
P=json.load(open('/home/claude/w/rules/probe.json'))
if __name__=='__main__':
    with MP(3) as m:
        for r in m.imap_unordered(one,[(r[0],r[2]) for r in P if r[0]!='NotoSansSignWriting'],1):
            if r[2] or r[3]: print(r[0],r[1],[(l,n,[x.encode('unicode_escape').decode() for x in e][:2]) for l,n,e in r[2]],'FEAT',[(l,n) for l,n,e in r[3]],flush=True)
