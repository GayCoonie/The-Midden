"""widthcheck.py STYLE VOLUME - letters whose cell came out far narrower or wider than their ink asks for, against what a text in the source looks like"""
import sys,os,pickle; from fontTools.ttLib import TTFont; from collections import Counter,defaultdict
st,v=sys.argv[1],int(sys.argv[2]); O='/home/claude/w/out/'; FAM={'W':'Wodewose','R':'Ringmend'}; VN={1:'',2:'Old',6:'Signs'}
f=TTFont(f'/home/claude/w/fonts/{FAM[st]}{VN[v]}-Regular.ttf',lazy=True); hm=f['hmtx'].metrics; A=pickle.load(open(O+f'asm_{st}{v}.pkl','rb')); NM=pickle.load(open(O+f'own_names_{st}{v}.pkl','rb')); order=A['order']; gn=f.getGlyphOrder(); n_=dict(zip(order,gn)); box=A['box']; tot=0; bad=defaultdict(list)
for src,(nm,dx,scs) in NM.items():
    sw=pickle.load(open(O+f'own_seen_{src}.pkl','rb'))
    for g,q in nm.items():
        if g not in sw or q not in n_ or not q.startswith('n'): continue
        w,a,b=sw[g][:3]; W=hm[n_[q]][0]; bx=box.get(q)
        if not bx: continue
        tot+=1; over=lambda w,a,b: max(0,-a)+max(0,b-w)      # ink outside its cell
        d=over(W,bx[0],bx[2] if len(bx)>3 else bx[1])-over(w,a,b)
        if abs(d)>120 or w>100 and abs(W-w)>.45*w: bad[src].append((g,'source',(w,a,b),'ours',(W,bx)))
print(st,v,'letters',tot,'far off',sum(map(len,bad.values())))
for s,l in bad.items():
    print(s,len(l))
    for q in l[:int(os.environ.get('SHOW',12))]: print('   ',*q)
