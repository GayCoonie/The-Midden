"""regtrace.py I N - traces part I of N of registry.py's characters once for all fonts -> /tmp/pua/rt_I.pkl"""
import sys,pickle,time; from registry import *; import parts
i,n=int(sys.argv[1]),int(sys.argv[2]); cs=[c for c in sorted(M) if BD[c]][i::n]; T={c:thick(c) for c in cs}; so=[c for c in cs if T[c]]; li=[c for c in cs if not T[c]]; t=time.time(); done=0
for a in range(0,len(li),150):
    x=li[a:a+150]; parts._tr.update({(c,False):v for c,v in trace(x,tag=f'rt{i}').items()}); print(a,round(time.time()-t),flush=True)
for a in range(0,len(so),50): parts._tr.update({(c,'sg'):v for c,v in parts._sj(so[a:a+50],f'rs{i}').items()})
for c in cs: specks(c)
pickle.dump((T,{k:v for k,v in parts._tr.items() if k[0] in T}),open(f'/tmp/pua/rt_{i}.pkl','wb')); print('done',len(li),len(so),round(time.time()-t))
