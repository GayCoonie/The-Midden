# diffcp.py x : codepoints whose outline or width changed between 1.500 and the candidate, per file
import sys,collections,json,os; from fontTools.ttLib import TTFont; from fontTools import unicodedata as UD; import hashlib
x=sys.argv[1]; H,N={'g':('goth','Wodewose'),'i':('ins','Wuduwasa'),'r':('ringw','Ringmend')}[x]; res={}
def key(f,g,n):
    q=g[n]
    if not q.numberOfContours: return ()
    c,e,_=q.getCoordinates(g); return hashlib.md5(repr((tuple(c),tuple(e))).encode()).hexdigest()
for o in (sys.argv[2].split(',') if len(sys.argv)>2 else ['','Old','Signs','Duployan','HanA','HanB','HanC','Scholar']):
    a,b=(TTFont(f'/home/claude/{H}/{d}/{N}{o}-Regular.ttf',lazy=True) for d in('family150','family')); A,B=a.getBestCmap(),b.getBestCmap(); ga,gb=a['glyf'],b['glyf']; ha,hb=a['hmtx'].metrics,b['hmtx'].metrics
    ch=[];wd=[]
    for c in A:
        if c not in B: continue
        if key(a,ga,A[c])!=key(b,gb,B[c]): ch.append(c)
        if ha[A[c]][0]!=hb[B[c]][0]: wd.append(c)
    print(o or 'main','chars',len(A),len(B),'lost',[hex(c) for c in set(A)-set(B)][:5],'new',len(set(B)-set(A)),'outline',len(ch),'width',len(wd),flush=True); res[o]=[ch,wd]
    print('   ',collections.Counter(UD.script(chr(c)) if not(0xE000<=c<0xF900 or c>=0xF0000) else 'PUA' for c in ch).most_common(60))
json.dump(res,open(f'/tmp/pua/diff_{x}.json','w'))
