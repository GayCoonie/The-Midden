"""redrawn.py OLD_WORKSPACE - for which characters did the pen path change since an older build? OLD_WORKSPACE is an unpacked pair of archives (code and recipes, pen paths) of that build.
Unlike changed.py it ignores the brush's dice, so a stroke that only tears in another place does not count. Writes out/redrawn.json."""
import sys,json,subprocess,pickle,numpy as np,os
from collections import Counter
from ucd import *; from outl import read_skb; from where import table
def bones(d): return d[18:]          # everything after key, seed, size and advance
if __name__=='__main__':
    old=sys.argv[1].rstrip('/'); O='/home/claude/w/out/'
    if not os.path.exists(old+'/where.pkl'):
        for f in os.listdir(old+'/code'):
            if f.endswith('.py'): p=f'{old}/code/{f}'; s=open(p,encoding='utf8').read(); open(p,'w',encoding='utf8').write(s.replace('/home/claude/w/',old+'/'))
        subprocess.run([sys.executable,'-c',"import where,pickle; W,b=where.table(); print('old build: found',len(W),'missing',len(b)); pickle.dump(W,open('%s/where.pkl','wb'))"%old],cwd=old+'/code',check=True)
    A=pickle.load(open(old+'/where.pkl','rb')); B,_=table(); CA={}; CB={}; R={'path':[],'width':[]}; how=Counter(); shift=Counter()
    def rec(C,root,s,k):
        if s not in C: C[s]=read_skb(f'{root}/out/sk_{s}.skb')
        return C[s].get(k)
    core={}
    for f in 'WR': core[f]=(pickle.load(open(f'{old}/out/{f}_lgc.pkl','rb')),pickle.load(open(O+f'{f}_lgc.pkl','rb')),pickle.load(open(f'{old}/out/lgc_{f}.pkl','rb'))['UNI'],pickle.load(open(O+f'lgc_{f}.pkl','rb'))['UNI'])
    same=lambda a,b: a is not None and b is not None and all(np.array_equal(np.asarray(x),np.asarray(y)) for x,y in zip(a[1:5],b[1:5]))
    RC={'W':[],'R':[]}
    for c in GRAPHIC:
        a,b=A.get(c),B.get(c)
        if a is None or b is None:
            if a!=b: R['path'].append(c); how[f'{a} -> {b}']+=1
            continue
        if b[0]=='core' or a[0]=='core':
            for f in 'WR':
                oa,ob,ua,ub=core[f]
                if (c in ua)!=(c in ub) or c in ua and not same(oa.get(ua[c]),ob.get(ub[c])): RC[f].append(c)
            continue
        if a[0]=='proc' and b[0]=='proc': continue
        x=rec(CA,old,*a) if a[0]!='proc' else None; y=rec(CB,'/home/claude/w',*b) if b[0]!='proc' else None
        if x is None or y is None or bones(x)!=bones(y): R['path'].append(c); how[b[0]]+=1
    R['core W'],R['core R']=RC['W'],RC['R']; json.dump(R,open(O+'redrawn.json','w'))
    print('outside the hand-drawn core:',len(R['path']),how.most_common(40)); print('core: Wodewose',len(RC['W']),'Ringmend',len(RC['R'])); print('together: Wodewose',len(R['path'])+len(RC['W']),'Ringmend',len(R['path'])+len(RC['R']))
