"""rehand.py SOURCE:SCRIPT ... - writes the last layer, the rule by hand for the short i, once more. MORE=FILE has words, and the groups of three and four letters in them show where the source makes an exception"""
import sys,os,book; from place import *; import hands
for a in sys.argv[1:]:
    n,sc=a.split(':'); s=load(n,sc); p=SOLD+f'{n}_{sc}.json'; d=book.load(p); W=s.words(); aim={w:s.S.v(w) for w in W}; count=lambda: sum(N.v(w)!=aim[w] for N in [s.build()] for w in W); w0=count(); old=s.layers[-1]; new=hands.Hand(s.S,n,sc).close(); s.layers=s.layers[:-1]+[new]; w1=count(); print(n,sc,'rules',len(old),'->',len(new),', words',len(W),'wrong',w0,'->',w1,flush=True)
    if w1<w0: d['layers']=s.layers; book.dump(d,p)
