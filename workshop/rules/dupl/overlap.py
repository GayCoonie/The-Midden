"""overlap.py - Duployan, step 10: the overlap sign U+1BCA0. A small copy of the next letter sits on the middle of the letter before it, and the letter after that goes on from the big one. Which letters can carry one, which can be carried, and where"""
from known import *
OV='\U0001BCA0'; NEXT='\U0001BC05'
def ask(a,b,c=NEXT):
    x=raw(a+OV+b+c)[0]; y=raw(a+c)[0] if c else None
    if not x[0] or not x[2] or any('uni25CC' in z[0] for q in x for z in q): return None
    if c and (x[3][0][1]-x[0][0][1],x[3][0][2]-x[0][0][2])!=(y[1][0][1]-y[0][0][1],y[1][0][2]-y[0][0][2]): return None      # the next letter has to go on from the big one
    return form(x[2]),(x[2][0][1]-x[0][0][1],x[2][0][2]-x[0][0][2])
if __name__=='__main__':
    t0=time.time(); L=[chr(c) for c in Z['L']]; p0='\U0001BC02'; k0='\U0001BC02'; big={}; small={}; last={}
    for b in L:
        q=ask(p0,b)
        if q and '.sub' in q[0][0]: small[b]=q
    at0=small[k0][1]
    for a in L:
        q=ask(a,k0)
        if q and '.sub' in q[0][0]: big[a]=(q[1][0]-at0[0],q[1][1]-at0[1])      # the middle of this letter, seen from the middle of the first one
    for b in small:
        q=ask(p0,b,''); last[b]=q
    ok=n=0; R=random.Random(1); bad=Counter()
    for a in big:
        for b in R.sample(sorted(small),12):
            q=ask(a,b); f=q and abs(q[1][0]-big[a][0]-small[b][1][0])<=6 and abs(q[1][1]-big[a][1]-small[b][1][1])<=6 and q[0][0].split('.')[1]==small[b][0][0].split('.')[1]; n+=1; ok+=bool(f); bad['%X'%ord(a)]+=not f
    print('carry',len(big),'carried',len(small),['%X'%ord(c) for c in L if c not in small and c not in big][:60],'right',ok/n,n,bad.most_common(8),round(time.time()-t0,1)); pickle.dump(dict(big=big,small=small,last=last),open(WORK+'overlap.pkl','wb'))
