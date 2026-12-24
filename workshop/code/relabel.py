"""relabel.py [REPOSITORY] - rewrites docs/licence-by-range.csv for a release in which no file is bound to the OFL, and prints the two tables of LICENSING.md
Wuduwasa's rows are those of Wodewose, because its letters are drawn by hand for the same characters and everything else follows the same pen paths. Characters for private use are in docs/private-use-characters.csv.
A drawing that was under the OFL alone gets the whole choice, and the last column marks it, because its shape was read off a picture of an OFL font. The letters of Duployan are drawn after David Corbett's program, which is under the Apache License."""
import csv,sys,os
from collections import Counter,defaultdict
from itertools import groupby
from bisect import bisect_left,bisect_right
from fontTools.ttLib import TTFont
sys.path.insert(0,'/home/claude/w/code'); from ucd import GRAPHIC
D=(sys.argv[1] if len(sys.argv)>1 else '.')+'/'; FREE='OFL-1.1 OR CC-BY-4.0 OR MIT OR Apache-2.0'; HIS=(f'({FREE}) AND Apache-2.0',"David Corbett's Duployan program",''); DUPL=range(0x1BC00,0x1BCA0); FAMS=('Wodewose','Wuduwasa','Ringmend'); VOLS=('','Old','Signs','HanA','HanB','HanC','Duployan'); G=sorted(GRAPHIC)
cm=lambda n: set(TTFont(D+f'fonts/{n}-Regular.ttf',lazy=True).getBestCmap())
def main():
    p=D+'docs/licence-by-range.csv'; rows=list(csv.reader(open(p,encoding='utf8',newline=''))); rows=[rows[0]]+[r for F in FAMS for r in ([['Wuduwasa']+q[1:] for q in rows[1:] if q[0]=='Wodewose'] if F=='Wuduwasa' else [q for q in rows[1:] if q[0]==F])]; out=[]; tot=Counter(); note=Counter(); have={(F,v):cm(F+v) for F in FAMS for v in VOLS}
    for r in rows[1:]:
        F,a,b,n,l,s,y=r[:7]; cs=G[bisect_left(G,int(a[2:],16)):bisect_right(G,int(b[2:],16))]; assert len(cs)==int(n),(r,len(cs))
        for d,g in groupby(cs,key=lambda c:c in DUPL):
            g=list(g); k=not d and (l=='OFL-1.1' or y=='yes'); lic,s_,y_=HIS if d else (FREE if k else l,s,'yes' if k else y); out.append([F,'U+%04X'%g[0],'U+%04X'%g[-1],str(len(g)),lic,s_,y_]); tot[F,lic]+=len(g)
            if k:
                for c in g: note[F,next(v for v in VOLS if c in have[F,v]),s]+=1
    # neighbours that say the same become one row
    m=[]
    for r in out:
        if m and m[-1][0]==r[0] and m[-1][4:]==r[4:] and bisect_left(G,int(m[-1][2][2:],16))+1==bisect_left(G,int(r[1][2:],16)): m[-1][2]=r[2]; m[-1][3]=str(int(m[-1][3])+int(r[3]))
        else: m.append(r)
    with open(p,'w',encoding='utf8',newline='') as f: csv.writer(f,lineterminator='\n').writerows([rows[0]]+m)
    num=lambda x:f'{x:,}' if x else ''; mixed='drawn here, with a part from one of these fonts'
    kind={'hand-drawn with a part traced from another font':mixed,'composed or drawn for this font':mixed,'built from hand-drawn letters':mixed,'drawn by hand for this font':mixed,'traced from Noto in Wodewose':'Noto','traced from Noto in Ringmend':'Noto','assembled from seal parts':'seals pieced together from parts of Kaiyuan Small Seal','Unifont pixels':'GNU Unifont, its stored pixels','SIL fonts':'fonts by SIL'}
    N=Counter()
    for (F,v,s),k in note.items(): N[F,v,kind.get(s,s)]+=k
    cols=[(F,v) for v in VOLS for F in FAMS if v=='' and F!='Wuduwasa' or F=='Wodewose' and any(k[1]==v for k in N)]
    assert all(N['Wodewose',v,s]==N[F,v,s] for F,v,s in list(N) if v or F=='Wuduwasa')
    print('| Shapes from | '+' | '.join(f'`{F}`' if v=='' else f'`{v}`' for F,v in cols)+' |\n| --- |'+' ---: |'*len(cols))
    for s in sorted({k[2] for k in N},key=lambda s:(s==mixed,-sum(N[F,v,s] for F,v in cols))): print(f'| {s[0].upper()+s[1:]} | '+' | '.join(num(N[F,v,s]) for F,v in cols)+' |')
    print('| **Together** | '+' | '.join('**'+num(sum(k for q,k in N.items() if q[:2]==c))+'**' for c in cols)+' |')
    print('\n| Licence of the drawing | Wodewose and Wuduwasa | Ringmend |\n| --- | ---: | ---: |')
    for l in sorted({k[1] for k in tot},key=lambda l:-tot['Wodewose',l]): print(f"| `{l}` | {num(tot['Wodewose',l])} | {num(tot['Ringmend',l])} |")
    print(len(rows)-1,'->',len(m))
main()
