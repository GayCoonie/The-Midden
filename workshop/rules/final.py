"""final.py STYLE VOLUME [SOURCE:SCRIPT ...] - gives the same texts to a finished volume and to the source fonts, and compares the shapes and the places of the marks"""
from place import *; import uharfbuzz as hb
FAM={'W':'Wodewose','R':'Ringmend'}; VN={1:'',2:'Old',6:'Signs'}
def shape(F,t):
    b=hb.Buffer(); b.cluster_level=hb.BufferClusterLevel.MONOTONE_CHARACTERS; b.flags=hb.BufferFlags.PRESERVE_DEFAULT_IGNORABLES; b.add_str(t); b.guess_segment_properties(); hb.shape(F,b,{}); x=0; r=[]
    for i,p in zip(b.glyph_infos,b.glyph_positions): r.append((i.codepoint,i.cluster,x+p.x_offset,p.y_offset,p.x_advance)); x+=p.x_advance
    return r[::-1] if b.direction=='rtl' else r
def main(st,v,only=(),n=3000):
    O='/home/claude/w/out/'; A=pickle.load(open(O+f'asm_{st}{v}.pkl','rb')); names=pickle.load(open(O+f'own_names_{st}{v}.pkl','rb')); order=A['order']; F=hb.Font(hb.Face(open(f'/home/claude/w/fonts/{FAM[st]}{VN[v]}-Regular.ttf','rb').read())); res=[]; FT=lambda t: shape(F,t)
    for src_,(nm,dx,scs) in names.items():
        back=defaultdict(list)
        for g,q in nm.items(): back[q].append(g)
        for sc in scs:
            if only and f'{src_}:{sc}' not in only: continue
            s=load(src_,sc); 
            if 'C' not in s.K or sc in('Sgnw',): continue
            R=random.Random(4321); T=[t for t in (s.plain(R) for _ in range(n)) if t]+[t for t in (s.rnd(R) for _ in range(n)) if t]; W=s.words()[:3000]; o=Counter(); bad=[]; badp=[]
            for i,t in enumerate(W+T):
                k='word' if i<len(W) else 'ordinary' if i<len(W)+n else 'wild'; a=[q for q in s.S.raw(t) if q[0] in s.ink]; b=[]
                for g,c,x,y,w in FT(t):
                    q=order[g]; z=back.get(q)
                    if z: b.append((z,c,x-dx.get(z[0],0) if 0 else x,y,w,q))
                    elif A['box'].get(q): b.append(([q],c,x,y,w,q))
                b=[q for q in b if any(x in s.ink for x in q[0]) or A['box'].get(q[5]) and q[5] not in nm.values()]
                o[k]+=1
                if len(a)!=len(b) or any(x[0] not in y[0] for x,y in zip(a,b)): bad.append((t,[x[0] for x in a],[y[0][0] for y in b])); continue
                o[k,'ok']+=1; fine=True; base=None
                for x,y in zip(a,b):
                    d0=dx.get(x[0],0)
                    if x[0] in s.marks and base and base[1][5]=='uni25CC': pass      # the dotted circle is drawn in another size
                    elif x[0] in s.marks and base:
                        if abs((x[2]-base[0][2])-(y[2]-base[1][2]+0-(base[2]-0)))>4 or abs((x[3]-base[0][3])-(y[3]-base[1][3]))>4: fine=False
                    else: base=(x,y,d0)
                if fine: o[k,'pl']+=1
                else: badp.append(t)
            r=[f"{k} {o[k,'ok']/o[k]:.4f} placed {o[k,'pl']/max(1,o[k,'ok']):.4f}" for k in('word','ordinary','wild') if o[k]]; print(src_,sc,'; '.join(r),flush=True); res.append((src_,sc,o))
            if only:
                for t,x,y in bad[:8]: print('  ',t.encode('unicode_escape').decode(),x,y)
                for t in badp[:8]:
                    print('  placed',t.encode('unicode_escape').decode(),[(q[0],q[2],q[3]) for q in s.S.raw(t) if q[0] in s.ink],[(order[g],x,y,dx.get((back.get(order[g]) or [0])[0])) for g,c,x,y,w in FT(t)])
    return res
if __name__=='__main__': main(sys.argv[1],int(sys.argv[2]),sys.argv[3:])
