"""halves.py SOURCE:SCRIPT ... - one rule for a letter with a dot under it that loses its vowel in front of another letter, as in ज़्ब. The learner has separate rules for every such letter, and prune.py and putback.py can throw some of them out, because at the end of a word the same three signs stay apart.
This asks the source about every pair of letters. Then it writes one rule for each second letter, with all the first letters that agree on it, in a layer of its own at the front. The rule stays when it puts more texts right than it spoils and spoils no word"""
import sys,os,book; import unicodedata; from fontTools import unicodedata as U_; from place import *; from prune import opened; from fixup import Fix; from putback import texts; import learn
from collections import defaultdict
def halves(n,sc,say=print):
    s,p,d,hand=opened(n,sc); dots=[c for c in s.cm if unicodedata.combining(chr(c))==7 and U_.script(chr(c))==sc]; H=[h[0] for h in s.K['H']]; cons=sorted({c for c in s.cm if U_.script(chr(c))==sc and unicodedata.category(chr(c))=='Lo' and unicodedata.name(chr(c),'').find('LETTER')>0 and len(unicodedata.normalize('NFD',chr(c)))==1})
    if not dots or not H or not s.layers or type(s.layers[0]).__name__!='Rules': say(n,sc,'has no such letters',flush=True); return
    T,wt=texts(s,sc); t=Fix(s,T); q=t.q; T=t.T; bad=lambda: (sum(wt[x]>1 for x in T if x not in t.right),sum(wt[x]==1 for x in T if x not in t.right)); w0=bad(); g=s.cm; N=chr(dots[0]); h=H[0]; into=defaultdict(lambda: defaultdict(set)); own={b:s.S.k(chr(b)) for b in cons}
    for a in cons:
        mark=(g[a],g[dots[0]],g[ord(h)])
        for b in cons:
            x=chr(a)+N+h+chr(b)
            if q.E.g(x)!=mark+(g[b],): continue
            y=s.S.k(x)
            if len(y)>1 and y[-1:]==own[b] and y[:-1]!=mark: into[a][y[:-1]].add(g[b])
    first={}; F=None
    for a,m in into.items():
        z,B=max(m.items(),key=lambda m:len(m[1]))
        if len(B)>=.6*len(cons): first[g[a]]=z; F=B if F is None else F&B
    new=0
    if first and F:
        R=learn.Rules([learn.Rule({c:z+(b,) for c,z in first.items()},(g[dots[0]],g[ord(h)],b),{}) for b in sorted(F)])      # the second letter stands inside the rule, so that an invisible joiner in front of it keeps the two apart
        s.layers=[R]+list(s.layers); t2=Fix(s,list(T)); up=[x for x in t2.right if x not in t.right]; down=[x for x in t.right if x in t2.aim and x not in t2.right and x not in t2.odd]; b=sum(wt[x] for x in up)-sum(wt[x] for x in down)
        if b>0 and not any(wt[x]>1 for x in down): new=1; t=t2; d['layers']=s.layers+hand; book.dump(d,p)
        say(n,sc,len(first),'first letters,',len(F),'second ones, gain',b,'words lost',[x for x in down if wt[x]>1][:5],flush=True)
    say(n,sc,'wrong words and other texts',w0,'->',bad(),'; rule',['left out','taken'][new],flush=True)
if __name__=='__main__':
    with __import__('multiprocessing').Pool(int(os.environ.get('JOBS',4))) as P: P.starmap(halves,[tuple(a.split(':')) for a in sys.argv[1:]],1)
